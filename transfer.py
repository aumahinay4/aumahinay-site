"""Transfer Tax Calculator: /tools/transfer-tax-calculator/ (Butch 2026-12-05: "Yes" to building it).

The local tax on the transfer of real property ownership (Local Government Code, Sec. 135): rate field filled in
with the ceiling for a province (0.50%) or a city (0.75%, Sec. 151), on the higher of the price and the fair market
value, with the 60-day deadline and, when paid late, the surcharge and interest of Sec. 168 (both fields, filled in
with the ceilings, since the revenue code sets the actual rates).

Built like the Cedula Calculator: transfer_math.py does every computation; the build runs it to fill the page, and
the browser runs the same file in MicroPython (same pinned build as cedula.py) each time a value changes.
tests/test_transfer.py checks it, including every worked example on this page.

The help text (Butch 2026-12-05: 1,000+ words of real help so the page is not thin) avoids repeating ILT Part 4
"Selling Land? Meet the Transfer Tax" (/blog/selling-land-transfer-tax/): that post tells the story and the law;
this page covers the numbers, where to find them, the mistakes and questions at the window. No Sources line
(Butch 2026-12-04); sources were reported to Butch in the project thread.
"""

from pathlib import Path

import tags as t
from cedula import MICROPYTHON
from counter import counter_box
from related_tools import tax_tools_bar
from tags import Raw
from transfer_math import DEFAULTS, KINDS, view

TRANSFER_URL = "/tools/transfer-tax-calculator/"
POST_URL = "/blog/selling-land-transfer-tax/"
RPT_URL = "/tools/rpt-calculator/"
CEDULA_URL = "/tools/cedula-calculator/"
# Butch's own note from the treasury window, in his words (asked 2026-12-05). The box shows only once it is filled.
COUNTER = []

TRANSFER_UI_PY = r"""
import js

doc = js.document


def el(i):
    return doc.getElementById(i)


def picked(name):
    c = doc.querySelector('input[name="' + name + '"]:checked')
    return c.value if c else ""


def read_form():
    return {"where": picked("where"), "rate": el("rate").value, "kind": el("kind").value, "price": el("price").value,
            "land": el("land").value, "bldg": el("bldg").value, "start": el("start").value,
            "paydate": el("paydate").value, "surcharge": el("surcharge").value, "interest": el("interest").value}


def calc(*args):
    v = view(read_form())
    for k in v["hidden"]:
        el(k).hidden = v["hidden"][k]
    for k in v["text"]:
        el(k).textContent = v["text"][k]
    el("base-body").innerHTML = v["rows"]


def where_changed(e):
    w = picked("where")
    el("rate").value = "0.75" if w == "city" else "0.5"
    el("surcharge").value = "25"
    el("interest").value = "2"
    for k in ("rate", "surcharge", "interest"):
        el(k).readOnly = w == "builtin"
    calc()


def today():
    d = js.Date.new()
    m = str(int(d.getMonth()) + 1)
    day = str(int(d.getDate()))
    return str(int(d.getFullYear())) + "-" + ("0" + m)[-2:] + "-" + ("0" + day)[-2:]


def reset(*args):
    for k in ("rate", "kind", "price", "land", "bldg", "start", "surcharge", "interest"):
        el(k).value = DEFAULTS[k]
    doc.querySelector('input[name="where"][value="' + DEFAULTS["where"] + '"]').checked = True
    el("paydate").value = today()
    where_changed(None)


form = el("transfer")
form.addEventListener("input", calc)
form.addEventListener("change", calc)
for r in doc.querySelectorAll('input[name="where"]'):
    r.addEventListener("change", where_changed)
el("tt-reset").addEventListener("click", reset)
if not el("paydate").value:
    el("paydate").value = today()
calc()
el("tt-status").hidden = True
el("tt-reset").hidden = False
"""


def _loader():
    """Starts MicroPython in the browser, then runs transfer_math.py and TRANSFER_UI_PY. Until it starts, the page
    shows the figures the build filled in."""
    py = (Path(__file__).parent / "transfer_math.py").read_text(encoding="utf-8") + "\n" + TRANSFER_UI_PY
    assert "</script" not in py.lower(), "the Python source would end its <script> tag early"
    return [
        t.script(Raw(py), type="text/x-python", id="transfer-py"),
        t.script(Raw(
            "document.getElementById('transfer').addEventListener('submit', e => e.preventDefault());\n"
            "try {\n"
            "  const { loadMicroPython } = await import('%s');\n"
            "  const mp = await loadMicroPython({ url: '%s', stdout: () => {} });\n"
            "  mp.runPython(document.getElementById('transfer-py').textContent);\n"
            "} catch (e) {\n"
            "  const s = document.getElementById('tt-status');\n"
            "  s.textContent = 'The calculator could not start. Please reload the page.';\n"
            "  console.error(e);\n"
            "}\n" % (MICROPYTHON + "micropython.mjs", MICROPYTHON + "micropython.wasm")), type="module"),
    ]


def _field(label, control, hint=None, row_id=None, hidden=False, label_id=None):
    return t.div(t.label(t.span(label, id=label_id) if label_id else label, control,
                         t.small(hint, class_="hint") if hint else None),
                 class_="field", id=row_id, hidden=hidden)


def _num(id_, value="", placeholder=None, step="any", readonly=False):
    return t.input(type="number", id=id_, name=id_, value=value, step=step, min="0", inputmode="decimal",
                   placeholder=placeholder, readonly=readonly or None)


def _radio(name, value, label, checked=False):
    return t.label(t.input(type="radio", name=name, value=value, checked=checked), " ", label, class_="choice")


def _example(title, setup, lines, result):
    return t.div(t.h3(title), t.p(t.b("What you type: "), setup), t.ul([t.li(x) for x in lines], class_="rpt-steps"),
                 t.p(t.b("Result: "), result), class_="card rpt-example")


def _faq():
    qa = [
        ("Is this the same as the capital gains tax?",
         "No. The capital gains tax, the documentary stamp tax, the donor's tax and the estate tax are national taxes "
         "paid to the Bureau of Internal Revenue. The transfer tax on this page is a local tax, paid to the provincial "
         "or city treasurer. A sale usually needs both: the BIR side for its own clearance, and the local side so the "
         "Register of Deeds and the assessor can act."),
        ("We sold for less than the fair market value. Why is the tax on the higher amount?",
         "Because Section 135 says so: the tax is on the consideration or the fair market value, whichever is higher. "
         "Writing a low price in the deed does not lower the transfer tax below what the fair market value gives."),
        ("My father died years ago and we are only now settling the estate. Are we late?",
         "Under Section 135, the 60 days for a transfer by death run from the date of death, not from the date the heirs "
         "sign their settlement. So the surcharge and interest of your province's or city's revenue code may already "
         "apply. The interest has a limit: no more than 36 months (Sec. 168). Ask the treasurer's office how it "
         "applies its own revenue code to your case."),
        ("Can a province or city charge less than the rate the calculator fills in?",
         "Yes. The Code sets the most a province (0.50%) or a city (0.75%) may charge. The actual rate is whatever the "
         "revenue code passed by its sanggunian says, and it may be lower. Pick \"your province's own rates\" or "
         "\"City\" in step 1 and type that rate."),
        ("We will register the deed next year. Can we wait to pay until then?",
         "Waiting does not stop the 60-day clock, which runs from the signing of the deed. The Register of Deeds also "
         "asks for proof that this tax was paid before it registers the deed (Sec. 135), so paying early saves both "
         "the penalty and a second trip."),
        ("Is land given under agrarian reform taxed?",
         "No. A sale, transfer or other disposition of real property under the Comprehensive Agrarian Reform Law "
         "(R.A. No. 6657) is exempt from this tax (Sec. 135). Pick that type of transfer and the calculator shows zero."),
        ("Are socialized housing projects taxed?",
         "The Local Government Code does not exempt them, but the built-in provincial code does: socialized housing "
         "projects under R.A. No. 7279 by private developers and individuals accredited by the Department of Human "
         "Settlements and Urban Development or its key shelter agencies. With the built-in provincial rates, pick that "
         "type of transfer and the calculator shows zero. Elsewhere, check your own revenue code."),
        ("Why does my bill differ from the calculator?",
         "Usually because your province or city uses a lower rate, a different surcharge or interest rate, or a "
         "different way of counting the months late; or because the assessor's records show a different fair market "
         "value from the copy of the tax declaration you used. With the built-in provincial rates, the calculator "
         "charges interest on the tax alone, as that code's interest section reads, while the Local Government Code "
         "allows interest on the tax and the surcharge together. Ask the treasurer's office to show you how its figure was "
         "computed."),
    ]
    out = [t.h2("Questions people ask")]
    for q, a in qa:
        out += [t.h3(q, class_="rpt-q"), t.p(a)]
    return out


def _read_more():
    """Links to the site's longer pieces, shown only once each is live."""
    from pages import live_notes, post_is_live  # imported here: pages.py imports this module
    links = []
    if post_is_live(POST_URL):
        links.append(t.li(t.a("Inside the Local Treasury, Part 4: Selling Land? Meet the Transfer Tax", href=POST_URL),
                          " follows one land sale from the deed to the Register of Deeds, with the notary's part and "
                          "what treasury workers can do."))
    if any(n["slug"] == "sources-of-local-revenue" for n in live_notes()):
        links.append(t.li(t.a("Study Note: Sources of local revenue", href="/study-notes/sources-of-local-revenue/"),
                          " shows where this tax sits among the taxes a province, city and municipality may levy."))
    links.append(t.li(t.a("Real Property Tax Calculator", href=RPT_URL),
                      " works out the yearly amilyar the new owner will pay once the property is in their name."))
    links.append(t.li(t.a("Community Tax (Cedula) Calculator", href=CEDULA_URL),
                      " works out the cedula, which the parties show when the deed is notarized."))
    return t.div(t.h2("Read more"), t.ul(links, class_="plain-list rpt-notes"))


def transfer_page():
    v = view(DEFAULTS)
    txt, hid = v["text"], v["hidden"]
    out = lambda i, tag="span", **kw: getattr(t, tag)(txt[i], id=i, **kw)
    return {
        "title": "Transfer Tax Calculator", "active": TRANSFER_URL, "url": TRANSFER_URL, "og_type": "website",
        "seo_title": "Real Property Transfer Tax Calculator, Philippines · Butch Mahinay",
        "description": "Free calculator for the local tax on the transfer of real property in the Philippines: sale, "
                       "donation, exchange or inheritance, on the higher of price or fair market value, with the "
                       "60-day deadline, surcharge and interest.",
        "body": [
            t.p("Free tool", class_="eyebrow"),
            t.h1("Real Property Transfer Tax Calculator"),
            t.p("Work out the local tax on transferring ownership of land or a building in the Philippines, whether by "
                "sale, donation, exchange or inheritance. The calculator compares the price with the fair market value, "
                "applies the rate of your province or city, gives the 60-day deadline, and adds the surcharge and "
                "interest when the tax is paid late. Based on Sections 135, 151 and 168 of the Local Government Code "
                "of 1991 (RA 7160).", class_="lead"),
            t.form(
                t.fieldset(
                    t.legend("1. Where is the property?"),
                    t.div(_radio("where", "builtin", "Municipality, built-in provincial rates", True),
                          _radio("where", "province", "Municipality, your province's own rates"),
                          _radio("where", "city", "City"), class_="choices"),
                    _field("Transfer tax rate (% of the tax base)", _num("rate", DEFAULTS["rate"], step="0.01", readonly=True),
                           "Built-in provincial rates: 0.50%, a 25% surcharge and 2% a month interest on the tax, as in "
                           "the same provincial revenue code the RPT Calculator uses. With your own rates, the fields "
                           "start at the most the law allows (0.50% for a province, 0.75% for a city); type your "
                           "revenue code's rates if they are lower."),
                ),
                t.fieldset(
                    t.legend("2. How is ownership changing hands?"),
                    _field("Type of transfer", t.select([t.option(label, value=k, selected=(k == DEFAULTS["kind"]) or None)
                                                         for k, label in KINDS.items()], id="kind", name="kind")),
                    _field(txt["price-label"], _num("price", placeholder="e.g. 850000"),
                           "The total amount in the deed, not just the down payment.", row_id="price-field",
                           hidden=hid["price-field"], label_id="price-label"),
                    _field("Fair market value of the land (₱)", _num("land", placeholder="e.g. 600000"),
                           "The market value on the land's tax declaration, not the assessed value."),
                    _field("Fair market value of buildings and improvements (₱)", _num("bldg", placeholder="optional"),
                           "From the tax declaration of each house or building transferred with the land. Add them up."),
                ),
                t.fieldset(
                    t.legend("3. When?"),
                    _field(txt["start-label"], t.input(type="date", id="start", name="start"),
                           "The 60 days start on this date.", label_id="start-label"),
                    _field("Date you will pay", t.input(type="date", id="paydate", name="paydate")),
                    t.div(
                        _field("Surcharge (% of the tax)", _num("surcharge", DEFAULTS["surcharge"], readonly=True)),
                        _field("Interest (% a month)", _num("interest", DEFAULTS["interest"], readonly=True)),
                        t.p("Built-in provincial rates: fixed. With your own rates, these start at the most the law "
                            "allows (Sec. 168); your revenue code may set lower rates.", class_="hint block-hint"),
                        id="late-fields", hidden=hid["late-fields"],
                    ),
                ),
                t.div(t.p("", id="tt-status", class_="hint"),
                      t.button("Clear", type="button", id="tt-reset", hidden=True),
                      class_="ced-actions"),
                id="transfer", class_="card rpt-form", novalidate=True, autocomplete="off",
            ),
            t.div(
                t.p(out("r-what", "b"), class_="rpt-av"),
                t.p("Transfer tax to pay", class_="rpt-due-label"),
                out("r-due", "p", class_="rpt-due"),
                out("r-deadline", "p", class_="rpt-av"),
                out("r-note", "p", class_="rpt-av"),
                t.div(
                    t.table(
                        t.tbody(
                            t.tr(t.th(txt["r-tax-label"], scope="row", id="r-tax-label"), t.td(txt["r-tax"], id="r-tax")),
                            t.tr(t.th(txt["r-sur-label"], scope="row", id="r-sur-label"), t.td(txt["r-sur"], id="r-sur"),
                                 id="r-sur-row", hidden=hid["r-sur-row"]),
                            t.tr(t.th(txt["r-int-label"], scope="row", id="r-int-label"), t.td(txt["r-int"], id="r-int"),
                                 id="r-int-row", hidden=hid["r-int-row"]),
                            t.tr(t.th("Total", scope="row"), t.td(txt["r-total"], id="r-total"), class_="total"),
                        ),
                        class_="rpt-table",
                    ),
                    class_="table-scroll",
                ),
                t.h3("Price or fair market value"),
                t.div(
                    t.table(
                        t.tbody(Raw(v["rows"]), id="base-body"),
                        class_="rpt-table tt-base",
                    ),
                    class_="table-scroll",
                ),
                out("r-payer", "p", class_="rpt-av tt-payer"),
                class_="card rpt-result", aria_live="polite",
            ),
            t.div(
                t.h3("Educational & Estimation Disclaimer"),
                t.p("The Transfer Tax Calculator on aumahinay.dev is provided strictly for educational, informational, "
                    "and general estimation purposes only. The computation follows Sections 135, 151 and 168 of the "
                    "Local Government Code of 1991 (Republic Act No. 7160), but the amount you pay depends on the "
                    "revenue code of your province or city and on the values in the assessor's records."),
                t.p("Output generated by this tool is not an official assessment, a receipt, or legal advice. Always "
                    "confirm the amount with your Provincial or City Treasurer's Office before paying."),
                class_="disclaimer rpt-disclaimer",
            ),
            tax_tools_bar(TRANSFER_URL),
            t.h2("How the calculator works it out"),
            t.ol(
                t.li(t.b("The tax base. "), "For a sale, the calculator compares the price in the deed with the fair market "
                     "value of the land and buildings, and uses the higher one. For an exchange, it compares the value of "
                     "what was received with the fair market value. A donation or an inheritance has no price, so the "
                     "fair market value is used (Sec. 135)."),
                t.li(t.b("The rate. "), "The tax is the base times the rate. A province may charge up to 0.50% (50% of 1%); "
                     "a city may charge up to 50% more, or 0.75% (Sec. 151). The calculator fills in the ceiling, and "
                     "warns you if the rate you type is above it. The built-in provincial rates use 0.50%. Amounts are rounded "
                     "to the centavo."),
                t.li(t.b("The deadline. "), "The tax is due within 60 days from the date the deed was signed or, for a "
                     "transfer by death, from the date of death (Sec. 135). The calculator counts the 60 days for you."),
                t.li(t.b("Paying late. "), "If the date you will pay is after the deadline, the calculator adds a "
                     "surcharge on the tax, then interest each month. The law allows a surcharge of up to 25% and "
                     "interest of up to 2% a month on the tax and the surcharge together, and stops the interest at 36 "
                     "months (Sec. 168). The built-in provincial rates charge the full 25% and 2% a month, but the "
                     "interest is on the unpaid tax only, up to 72%. The calculator counts "
                     "each month or part of a month after the deadline as one month. Your revenue code says how your "
                     "office counts it, so ask the treasurer if your bill differs."),
                class_="rpt-steps",
            ),
            t.h2("Where to find each number"),
            t.ul(
                t.li(t.b("Fair market value. "), "On the tax declaration of the property, issued by the assessor. The "
                     "land has its own tax declaration, and so does each house or building on it. Use the market value, "
                     "not the assessed value: the assessed value is only a percentage of the market value, set by the "
                     "assessment level (Sec. 218), so using it would make the tax look much smaller than it is. The "
                     "built-in provincial code says the fair market value is the one in the schedule of fair market "
                     "values enacted by the provincial board, which is what the tax declaration shows."),
                t.li(t.b("Price. "), "The total consideration written in the deed of sale. If the buyer pays in "
                     "installments, it is still the full price that counts, not what has been paid so far."),
                t.li(t.b("Date. "), "The date the deed was signed, shown in the deed. For an inheritance, the date on the "
                     "death certificate."),
                t.li(t.b("Rate. "), "In the revenue code of the province (for land in a municipality) or of the city. The "
                     "treasurer's office can tell you the current rate, surcharge and interest. Under the built-in "
                     "provincial code, the tax may be paid to the provincial or the municipal treasurer."),
                class_="plain-list rpt-notes",
            ),
            t.h2("Before you go to the treasury"),
            t.p("Every treasurer's office publishes a citizen's charter that lists, service by service, the documents "
                "it asks for, the steps, the fees and how long each step takes. Look for the service for paying the "
                "transfer tax and bring everything on that list. The built-in provincial code says so too: taxpayers "
                "submit the documents the provincial treasurer's citizen's charter requires, and the office may ask "
                "for a copy of the BIR's Certificate Authorizing Registration (CAR) to check the transfer. If the "
                "BIR papers are not ready yet, ask the office before the 60 days run out rather than after."),
            t.h2("Worked examples"),
            _example("1. A house and lot sold below its market value",
                     "Municipality, built-in provincial rates (0.50%). Sale for ₱850,000. Fair market value: land ₱600,000, "
                     "house ₱450,000.",
                     ["Fair market value of land and house together: ₱1,050,000, higher than the ₱850,000 price.",
                      "Tax: 0.50% × ₱1,050,000 = ₱5,250. Leaving out the house would have shown only ₱4,250."],
                     "₱5,250.00, paid by the seller within 60 days of signing."),
            _example("2. A city with a lower rate",
                     "Property in a city whose revenue code sets 0.60%. Sale for ₱2,400,000. Fair market value of the "
                     "land ₱1,800,000.",
                     ["The price is higher, so it is the base.",
                      "Tax: 0.60% × ₱2,400,000 = ₱14,400. At the 0.75% ceiling it would be ₱18,000."],
                     "₱14,400.00."),
            _example("3. An inheritance paid late",
                     "Inheritance, municipality, built-in provincial rates. Fair market value ₱800,000. Date of death "
                     "March 10, 2026. Paid August 20, 2026.",
                     ["Deadline: May 9, 2026, 60 days after the death. August 20 is three months and 11 days later, "
                      "so 4 months of interest.",
                      "Tax: 0.50% × ₱800,000 = ₱4,000. Surcharge: 25% × ₱4,000 = ₱1,000.",
                      "Interest: 2% × 4 months × ₱4,000 = ₱320, on the tax alone.",
                      "Under a revenue code that charges interest on the tax and the surcharge, as the Local Government "
                      "Code allows, the interest would be ₱400 and the total ₱5,400."],
                     "₱4,000 + ₱1,000 + ₱320 = ₱5,320.00. Paid by May 9, it would have been ₱4,000."),
            t.h2("Common mistakes"),
            t.ul(
                t.li(t.b("Using the assessed value. "), "It is the smaller number on the tax declaration. The law uses "
                     "the fair market value."),
                t.li(t.b("Forgetting the building. "), "When a house goes with the lot, its fair market value counts "
                     "too, from its own tax declaration."),
                t.li(t.b("Counting from the wrong day. "), "The 60 days do not start when the title is ready, when the "
                     "BIR releases its papers, or when the heirs sign their settlement. They start on the signing of "
                     "the deed or on the date of death."),
                t.li(t.b("Thinking the BIR payment covers it. "), "The national taxes and this local tax are paid to "
                     "different offices. Paying one does not settle the other."),
                t.li(t.b("Using another place's rate. "), "Rates differ between provinces and cities, and a city's "
                     "ceiling is higher. Use the rate of the place where the property is."),
                class_="plain-list rpt-notes",
            ),
            counter_box(COUNTER) if COUNTER else "",
            _faq(),
            _read_more(),
            t.p("Figures are worked out in your browser and nothing you type is sent or saved.", class_="muted note"),
            _loader(),
        ],
    }
