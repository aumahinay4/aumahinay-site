"""Business Tax Calculator: /tools/business-tax-calculator/ (Butch 2026-12-07, from his blueprint
"Local Business Tax Calculator — Complete Plan & Blueprint").

The municipal or city tax on business (Local Government Code, Secs. 143-152), worked out at the ceilings of the Code
(or at the rate the user types from the local revenue code), with the quarterly due dates of Secs. 165-167 and, when
paid late, the surcharge and interest of Sec. 168.

Built like the Transfer Tax Calculator: business_math.py does every computation; the build runs it to fill the page,
and the browser runs the same file in MicroPython (same pinned build as cedula.py) each time a value changes.
tests/test_business.py checks it, including every worked example on this page and the 5 test cases of the blueprint.

The help text (Butch 2026-12-05: 1,000+ words of real help so the page is not thin) avoids repeating Study Note 4
"Business tax and the mayor's permit" (the law in full) and ILT Part 2 "The January Rush and Your Business Permit"
(the story): this page covers the numbers, where to find them, and the questions at the window. No Sources line
(Butch 2026-12-04); sources were reported to Butch in the project thread.
"""

from pathlib import Path

import tags as t
from business_math import DEFAULTS, ESS_AS, KINDS, PAY, SITUS, view
from cedula import MICROPYTHON
from tags import Raw

BUSINESS_URL = "/tools/business-tax-calculator/"
NOTE_URL = "/study-notes/business-tax-and-mayors-permit/"
POST_URL = "/blog/january-rush-business-permit/"
RPT_URL = "/tools/rpt-calculator/"
CEDULA_URL = "/tools/cedula-calculator/"
TRANSFER_URL = "/tools/transfer-tax-calculator/"

BUSINESS_UI_PY = r"""
import js

doc = js.document


def el(i):
    return doc.getElementById(i)


def picked(name):
    c = doc.querySelector('input[name="' + name + '"]:checked')
    return c.value if c else ""


def read_form():
    d = {}
    for k in ("own_rate", "kind", "ess_as", "gross", "count", "capital", "new_rate", "situs", "pay", "year",
              "paydate", "surcharge", "interest"):
        d[k] = el(k).value
    for k in ("where", "basis", "status", "late_rule", "int_base"):
        d[k] = picked(k)
    d["bmbe_exempt"] = "yes" if el("bmbe_exempt").checked else ""
    return d


def calc(*args):
    v = view(read_form())
    for k in v["hidden"]:
        el(k).hidden = v["hidden"][k]
    for k in v["text"]:
        el(k).textContent = v["text"][k]
    el("r-badge").className = v["badge"]


def today():
    d = js.Date.new()
    return (int(d.getFullYear()), int(d.getMonth()) + 1, int(d.getDate()))


def iso(y, m, day):
    return str(y) + "-" + ("0" + str(m))[-2:] + "-" + ("0" + str(day))[-2:]


def fill_dates():
    y, m, day = today()
    el("paydate").value = iso(y, m, day)
    el("year").value = str(y + 1 if m == 12 else y)


def reset(*args):
    for k in ("own_rate", "kind", "ess_as", "gross", "count", "capital", "new_rate", "situs", "pay", "surcharge",
              "interest"):
        el(k).value = DEFAULTS[k]
    for k in ("where", "basis", "status", "late_rule", "int_base"):
        doc.querySelector('input[name="' + k + '"][value="' + DEFAULTS[k] + '"]').checked = True
    el("bmbe_exempt").checked = False
    fill_dates()
    calc()


form = el("lbt")
form.addEventListener("input", calc)
form.addEventListener("change", calc)
el("lbt-reset").addEventListener("click", reset)
if not el("paydate").value:
    fill_dates()
calc()
el("lbt-status").hidden = True
el("lbt-reset").hidden = False
"""


def _loader():
    """Starts MicroPython in the browser, then runs business_math.py and BUSINESS_UI_PY. Until it starts, the page
    shows the figures the build filled in."""
    py = (Path(__file__).parent / "business_math.py").read_text(encoding="utf-8") + "\n" + BUSINESS_UI_PY
    assert "</script" not in py.lower(), "the Python source would end its <script> tag early"
    return [
        t.script(Raw(py), type="text/x-python", id="business-py"),
        t.script(Raw(
            "document.getElementById('lbt').addEventListener('submit', e => e.preventDefault());\n"
            "try {\n"
            "  const { loadMicroPython } = await import('%s');\n"
            "  const mp = await loadMicroPython({ url: '%s', stdout: () => {} });\n"
            "  mp.runPython(document.getElementById('business-py').textContent);\n"
            "} catch (e) {\n"
            "  const s = document.getElementById('lbt-status');\n"
            "  s.textContent = 'The calculator could not start. Please reload the page.';\n"
            "  console.error(e);\n"
            "}\n" % (MICROPYTHON + "micropython.mjs", MICROPYTHON + "micropython.wasm")), type="module"),
    ]


def _field(label, control, hint=None, row_id=None, hidden=False, label_id=None):
    return t.div(t.label(t.span(label, id=label_id) if label_id else label, control,
                         t.small(hint, class_="hint") if hint else None),
                 class_="field", id=row_id, hidden=hidden)


def _num(id_, value="", placeholder=None, step="any"):
    return t.input(type="number", id=id_, name=id_, value=value, step=step, min="0", inputmode="decimal",
                   placeholder=placeholder)


def _radio(name, value, label, checked=False):
    return t.label(t.input(type="radio", name=name, value=value, checked=checked), " ", label, class_="choice")


def _select(id_, options):
    return t.select([t.option(label, value=k, selected=(k == DEFAULTS[id_]) or None) for k, label in options.items()],
                    id=id_, name=id_)


def _example(title, setup, lines, result):
    return t.div(t.h3(title), t.p(t.b("What you type: "), setup), t.ul([t.li(x) for x in lines], class_="rpt-steps"),
                 t.p(t.b("Result: "), result), class_="card rpt-example")


FAQ = [
    ("Is the business tax the same as the Mayor's permit fee?",
     "No. The business tax is a tax on doing business, worked out from last year's gross sales under Section 143. "
     "The Mayor's permit fee, and the sanitary, inspection and similar fees that come with it, are regulatory fees "
     "that must match the cost of regulating the business (Section 147). Both may be paid at the same window, but "
     "this calculator works out the tax only."),
    ("My sari-sari store sold only ₱25,000 last year. Do I pay the municipality?",
     "Not the business tax. A store or retailer with a fixed place of business and gross sales of ₱30,000 or less in "
     "a municipality, or ₱50,000 or less in a city, is taxed by the barangay, at up to 1% (Section 152(a)). The "
     "barangay clearance and any permit fees are separate from this tax."),
    ("Is a registered BMBE free of the business tax?",
     "Not by itself. The Barangay Micro Business Enterprises Act (R.A. 9178, Section 7) exempts a BMBE from tax on "
     "the income of the business, and only encourages local governments to reduce or remove their own taxes, fees "
     "and charges. So the business tax stays unless your city or municipality has passed an ordinance exempting BMBEs. "
     "Pick Certified BMBE and tick the box only if it has."),
    ("Why is my bill lower than the calculator's figure?",
     "Because the calculator starts from the most the Code allows. A revenue code may set lower amounts or rates, but "
     "never higher ones (Section 143). If you know your revenue code's rate, pick \"My revenue code's own rate\" in "
     "step 1 and type it."),
    ("Our factory and our main office are in different local governments. Where do we pay?",
     "A branch or sales outlet records its own sales and pays where it is. For sales recorded in the principal office "
     "of a manufacturer, assembler, contractor, producer or exporter with a factory, plant, project office or "
     "plantation elsewhere, 30% of those sales is taxed where the principal office is and 70% where the factory, plant, "
     "project office or plantation is (Section 150). Pick the share in step 2 to see each side's tax."),
    ("I am opening a new business this year. How much is the tax?",
     "The schedules of Section 143 use last year's gross sales, which a new business does not have, and the Code sets "
     "no separate rule for it. Your city's or municipality's revenue code does, for example as a percentage of the "
     "capital invested. Pick \"Newly started business\" and type the capital and that rate. From the next year, the "
     "tax follows the gross sales of the year before."),
    ("Can I pay by quarter?",
     "Yes. The Code lets local taxes be paid in quarterly installments, each within the first 20 days of the quarter: "
     "January 20, April 20, July 20 and October 20 (Sections 165 and 167). Paying the whole year in January is also "
     "allowed. Pick the quarter you are paying in step 3."),
]


def _faq():
    out = [t.h2("Questions people ask")]
    for q, a in FAQ:
        out += [t.h3(q, class_="rpt-q"), t.p(a)]
    return out


def _ceiling_table():
    rows = [
        ("(a) Manufacturers, assemblers, repackers, processors", "₱165 to ₱24,375 in 19 brackets; 0.375% of gross "
         "sales from ₱6,500,000", "₱247.50 to ₱36,562.50; 0.5625%"),
        ("(b) Wholesalers, distributors, dealers", "₱18 to ₱10,000 in 23 brackets; 0.5% from ₱2,000,000",
         "₱27 to ₱15,000; 0.75%"),
        ("(c) Essential commodities and exporters", "One-half of (a), (b) or (d)", "One-half of the city figures"),
        ("(d) Retailers", "2% of the first ₱400,000, 1% of the rest", "3% of the first ₱400,000, 1.5% of the rest"),
        ("(e) Contractors", "₱27.50 to ₱11,500 in 18 brackets; 0.5% from ₱2,000,000", "₱41.25 to ₱17,250; 0.75%"),
        ("(f) Banks and other financial institutions", "0.5% of the listed gross receipts", "0.75%"),
        ("(g) Peddlers", "₱50 a year per peddler", "₱75"),
        ("(h) Other businesses under VAT, percentage or excise tax", "2% of gross sales or receipts", "3%"),
        ("Barangay: small stores and retailers (Sec. 152(a))", "Up to 1%, for sales of ₱30,000 or less",
         "Up to 1%, for sales of ₱50,000 or less"),
    ]
    return t.div(t.table(
        t.thead(t.tr(t.th("Section 143", scope="col"), t.th("Municipality", scope="col"),
                     t.th("City or Metro Manila municipality (up to 50% more)", scope="col"))),
        t.tbody([t.tr(t.th(a, scope="row"), t.td(b, data_label="Municipality"), t.td(c, data_label="City or Metro Manila"))
                 for a, b, c in rows]),
        class_="rpt-table lbt-ceilings"), class_="table-scroll")


def _related():
    """Related Tax Tools bar (blueprint): the four calculators in the Free Tools menu order, this one marked."""
    tools = [(RPT_URL, "Real Property Tax"), (TRANSFER_URL, "Transfer Tax"), (BUSINESS_URL, "Business Tax"),
             (CEDULA_URL, "Community Tax (Cedula)")]   # same order as the Free Tools menu (Butch 2026-12-07)
    return t.nav(t.p("Related tax tools", class_="eyebrow"),
                 t.div([t.span(label, class_="here", aria_current="page") if href == BUSINESS_URL else
                        t.a(label, href=href) for href, label in tools], class_="lbt-tools"),
                 class_="lbt-related", aria_label="Related tax tools")


def _read_more():
    """Links to the site's longer pieces, shown only once each is live."""
    from pages import live_notes, post_is_live  # imported here: pages.py imports this module
    links = []
    if any(n["slug"] == "business-tax-and-mayors-permit" for n in live_notes()):
        links.append(t.li(t.a("Study Note 4: Business tax and the mayor's permit", href=NOTE_URL),
                          " explains the law behind every number here, with a short quiz."))
    if post_is_live(POST_URL):
        links.append(t.li(t.a("Inside the Local Treasury, Part 2: The January Rush and Your Business Permit", href=POST_URL),
                          " follows the January renewal line from the other side of the counter."))
    links.append(t.li(t.a("Community Tax (Cedula) Calculator", href=CEDULA_URL),
                      " works out the cedula, which the owner shows when renewing the permit."))
    return t.div(t.h2("Read more"), t.ul(links, class_="plain-list rpt-notes"))


def _json_ld():
    url = "https://aumahinay.dev" + BUSINESS_URL
    return [
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Local Business Tax Calculator",
         "url": url, "applicationCategory": "FinanceApplication", "operatingSystem": "Any (web browser)",
         "inLanguage": "en-PH", "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "Works out the Philippine local business tax under Sections 143 to 168 of the Local "
                        "Government Code, with quarterly due dates, surcharge and interest."},
        {"@context": "https://schema.org", "@type": "FAQPage", "url": url,
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in FAQ]},
    ]


def business_page():
    v = view(DEFAULTS)
    txt, hid = v["text"], v["hidden"]
    out = lambda i, tag="span", **kw: getattr(t, tag)(txt[i], id=i, **kw)
    return {
        "title": "Business Tax Calculator", "active": BUSINESS_URL, "url": BUSINESS_URL, "og_type": "website",
        "seo_title": "Local Business Tax Calculator, Philippines · Butch Mahinay",
        "description": "Free calculator for the Philippine local business tax: retailers, manufacturers, wholesalers, "
                       "contractors and more, for a municipality or a city, with quarterly due dates, surcharge and "
                       "interest under the Local Government Code.",
        "json_ld": _json_ld(),
        "body": [
            t.p("Free tool", class_="eyebrow"),
            t.h1("Local Business Tax Calculator"),
            t.p("Work out the yearly tax a city or municipality charges on a business, from last year's gross sales "
                "or receipts. The calculator applies the most the Local Government Code of 1991 (RA 7160) allows for "
                "each kind of business, or the rate you type from your own revenue code, splits the year into "
                "quarters, and adds the surcharge and interest when a payment is late. It is made for the January "
                "renewal of business permits.", class_="lead"),
            t.form(
                t.fieldset(
                    t.legend("1. Where is the business?"),
                    t.div(_radio("where", "muni", "Municipality", True), _radio("where", "city", "City"),
                          _radio("where", "mm", "Metro Manila municipality"), class_="choices"),
                    t.p("Rate to use", class_="lbt-sub"),
                    t.div(_radio("basis", "code", "The most the Code allows", True),
                          _radio("basis", "own", "My revenue code's own rate"), class_="choices"),
                    _field(txt["own-label"], _num("own_rate", placeholder="e.g. 1.5"),
                           "A city or Metro Manila municipality may charge up to 50% more than a municipality "
                           "(Secs. 144 and 151). Revenue codes may charge less.",
                           row_id="own-field", hidden=hid["own-field"], label_id="own-label"),
                ),
                t.fieldset(
                    t.legend("2. What kind of business, and how much did it sell?"),
                    _field("Kind of business", _select("kind", KINDS)),
                    _field("Sells essential goods", _select("ess_as", ESS_AS),
                           "Rice, corn, flour, meat, dairy, processed food, sugar, salt, cooking oil and gas, laundry "
                           "soap, detergents, medicine, farm inputs, feeds, school supplies, cement: one-half of the "
                           "usual rates (Sec. 143(c)). The Code puts exporters under the same half rates; pick the line that fits the business.",
                           row_id="ess-field", hidden=hid["ess-field"]),
                    t.p("Status", class_="lbt-sub"),
                    t.div(_radio("status", "existing", "Existing business (renewal)", True),
                          _radio("status", "new", "Newly started business"),
                          _radio("status", "bmbe", "Certified BMBE (R.A. 9178)"), class_="choices"),
                    _field(txt["gross-label"], _num("gross", placeholder="e.g. 600000"),
                           "From last year's sales records or BIR returns, before expenses. VAT, excise tax, returns "
                           "and discounts given at the time of sale are left out (Sec. 131).",
                           row_id="gross-field", hidden=hid["gross-field"], label_id="gross-label"),
                    _field("Number of peddlers", _num("count", DEFAULTS["count"], step="1"),
                           row_id="count-field", hidden=hid["count-field"]),
                    t.div(
                        _field("Capital investment (₱)", _num("capital", placeholder="e.g. 500000"),
                               "The capital put into the business. Your revenue code says what counts as capital."),
                        _field("First-year rate in your revenue code (% of capital)", _num("new_rate", placeholder="from your revenue code"),
                               "The Code has no first-year rule for this tax, so type your revenue code's rate."),
                        id="new-fields", hidden=hid["new-fields"],
                    ),
                    t.div(t.label(t.input(type="checkbox", id="bmbe_exempt", name="bmbe_exempt", value="yes"), " ",
                                  "My city's or municipality's ordinance exempts BMBEs from the business tax",
                                  class_="choice"),
                          id="bmbe-field", class_="field", hidden=hid["bmbe-field"]),
                    _field("Sales recorded in the principal office: share taxed here", _select("situs", SITUS),
                           "For a factory, plant, project office or plantation in another city or municipality "
                           "(Sec. 150).", row_id="situs-field", hidden=hid["situs-field"]),
                ),
                t.fieldset(
                    t.legend("3. When will you pay?"),
                    _field("Paying for", _select("pay", PAY)),
                    _field("Tax year", _num("year", step="1", placeholder="e.g. 2027")),
                    _field("Date you will pay", t.input(type="date", id="paydate", name="paydate")),
                    t.div(
                        t.p("If the whole year is paid after January 20, the penalty is on", class_="lbt-sub"),
                        t.div(_radio("late_rule", "quarter", "The quarters already due (Secs. 165 and 167)", True),
                              _radio("late_rule", "year", "The whole year, if my revenue code says so"),
                              class_="choices"),
                        id="rule-year", hidden=hid["rule-year"],
                    ),
                    t.div(
                        _field("Surcharge (% of the late tax)", _num("surcharge", DEFAULTS["surcharge"])),
                        _field("Interest (% a month)", _num("interest", DEFAULTS["interest"])),
                        t.p("Interest is on", class_="lbt-sub"),
                        t.div(_radio("int_base", "both", "Tax and surcharge (Sec. 168)", True),
                              _radio("int_base", "tax", "The tax only"), class_="choices"),
                        t.p("These start at the most the law allows (Sec. 168): 25% and 2% a month, for no more than "
                            "36 months. Your revenue code may set lower rates.", class_="hint block-hint"),
                        id="late-fields", hidden=hid["late-fields"],
                    ),
                ),
                t.div(t.p("", id="lbt-status", class_="hint"),
                      t.button("Clear", type="button", id="lbt-reset", hidden=True),
                      class_="ced-actions"),
                id="lbt", class_="card rpt-form", novalidate=True, autocomplete="off",
            ),
            t.div(
                t.p(out("r-what", "b"), class_="rpt-av"),
                t.p(t.span(txt["r-badge"], id="r-badge", class_=v["badge"])),
                out("r-due-label", "p", class_="rpt-due-label"),
                out("r-due", "p", class_="rpt-due"),
                out("r-rule", "p", class_="lbt-rule"),
                out("r-deadline", "p", class_="rpt-av"),
                out("r-note", "p", class_="rpt-av", hidden=hid["r-note"]),
                t.div(
                    t.table(
                        t.tbody(
                            t.tr(t.th(txt["r-share-label"], scope="row", id="r-share-label"), t.td(txt["r-share"], id="r-share"),
                                 id="r-share-row", hidden=hid["r-share-row"]),
                            t.tr(t.th(txt["r-annual-label"], scope="row", id="r-annual-label"), t.td(txt["r-annual"], id="r-annual")),
                            t.tr(t.th(txt["r-principal-label"], scope="row", id="r-principal-label"),
                                 t.td(txt["r-principal"], id="r-principal")),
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
                out("r-quarters", "p", class_="rpt-av tt-payer"),
                class_="card rpt-result", aria_live="polite",
            ),
            t.div(
                t.h3("Educational & Estimation Disclaimer"),
                t.p("The Business Tax Calculator on aumahinay.dev is provided strictly for educational, informational, "
                    "and general estimation purposes only. The computation follows Sections 143 to 168 of the Local "
                    "Government Code of 1991 (Republic Act No. 7160), but the amount you pay depends on the revenue "
                    "code of your city or municipality and on the gross sales the treasurer's office accepts."),
                t.p("Output generated by this tool is not an official assessment, a tax order of payment, a receipt, or "
                    "legal advice. Always confirm the amount with your City or Municipal Treasurer's Office or Business "
                    "One-Stop Shop before paying."),
                class_="disclaimer rpt-disclaimer",
            ),
            _related(),
            t.h2("How the calculator works it out"),
            t.ol(
                t.li(t.b("The ceiling, not a national rate. "), "There is no single business tax rate for the whole "
                     "country. The Code sets the most a municipality may charge for each kind of business, and each "
                     "city or municipality passes its own revenue code within that limit. So the calculator starts "
                     "from the ceiling, and lets you type your own revenue code's rate instead."),
                t.li(t.b("The tax base. "), "The tax for this year is worked out from the gross sales or receipts of "
                     "last year, the whole calendar year from January to December. For manufacturers, wholesalers and "
                     "contractors, the Code gives a fixed amount for each bracket of sales, then a percentage for the "
                     "largest businesses. For retailers, the Code lists 2% for sales of ₱400,000 or less and 1% for more. "
                     "The calculator reads this as 2% of the first ₱400,000 plus 1% of the rest, so that a store never "
                     "owes less for selling more."),
                t.li(t.b("City or municipality. "), "A city, and a municipality in Metro Manila, may charge up to 50% "
                     "more than the municipal ceiling (Secs. 144 and 151), so the calculator multiplies the ceiling "
                     "by 1.5. Essential goods and exporters pay one-half of the usual rates (Sec. 143(c))."),
                t.li(t.b("Quarters. "), "The year's tax may be paid in four equal parts, due January 20, April 20, "
                     "July 20 and October 20 (Secs. 165 and 167). Any odd centavo goes to the first quarter."),
                t.li(t.b("Paying late. "), "For each installment paid after its due date, the calculator adds a "
                     "surcharge on that installment, then interest each month on the installment and its surcharge, "
                     "stopping at 36 months (Sec. 168). Each month or part of a month after the due date counts as "
                     "one month. If you pay the whole year after January 20, only the quarters already due are late, "
                     "unless your revenue code says the whole year is due in January; step 3 lets you pick that."),
                class_="rpt-steps",
            ),
            t.h2("The ceilings at a glance"),
            t.p("The most each kind of business may be charged in a year under Section 143, and the same figures for a "
                "city or a Metro Manila municipality, which may go up to 50% higher."),
            _ceiling_table(),
            t.h2("Where to find each number"),
            t.ul(
                t.li(t.b("Gross sales or receipts. "), "Last year's total sales, from your books of accounts, sales "
                     "invoices and BIR returns, or from the financial statements for a larger business. Use the sales "
                     "of the one place of business you are renewing: each branch or outlet pays on its own sales where "
                     "it is located (Secs. 146 and 150)."),
                t.li(t.b("Kind of business. "), "The line of business on your Mayor's permit. A business with two "
                     "lines taxed at different rates reports the sales of each line separately, and the tax is worked "
                     "out for each; run the calculator once for each line (Sec. 146)."),
                t.li(t.b("Rate. "), "In the revenue code of your city or municipality, in the article on the business "
                     "tax. The treasurer's office or the Business One-Stop Shop can tell you the current schedule."),
                t.li(t.b("Due date. "), "January 20 for the year or the first quarter, then April 20, July 20 and "
                     "October 20. The sanggunian may extend a deadline for a good reason, by no more than six months "
                     "(Sec. 167); check for such an ordinance before counting a payment late."),
                class_="plain-list rpt-notes",
            ),
            t.h2("Before you go to the treasury"),
            t.p("Every government office must publish a citizen's charter (R.A. 11032). The charter lists, service "
                "by service, the documents the office asks for, the steps, the fees and how long each step takes. Look for the "
                "renewal of a business permit and bring everything on that list. Bring last year's sales figures in "
                "the form the office asks for, so the gross sales on your declaration match your records."),
            t.p("Expect more than the tax on the bill. The Mayor's permit fee and other regulatory fees are separate "
                "from the business tax, and the barangay clearance comes first: the barangay must act on it within "
                "seven working days (Sec. 152(c)). If you are closing the business instead, the Code asks for a sworn "
                "statement of this year's gross sales, and any tax still owed on them is paid before the business is "
                "officially retired (Sec. 145)."),
            t.h2("Worked examples"),
            _example("1. A retail store in a municipality",
                     "Municipality, the most the Code allows. Retailer, existing business. Gross sales last year ₱600,000. "
                     "Whole year, paid January 15.",
                     ["2% of the first ₱400,000 = ₱8,000.", "1% of the other ₱200,000 = ₱2,000.",
                      "Paid before January 20: no surcharge or interest."],
                     "₱10,000.00 for the year, or ₱2,500.00 a quarter."),
            _example("2. A wholesaler in a city",
                     "City, the most the Code allows. Wholesaler, gross sales ₱2,500,000. Whole year, paid January 18.",
                     ["₱2,000,000 or more: 0.5% × ₱2,500,000 = ₱12,500 for a municipality.",
                      "A city may charge up to 50% more: ₱12,500 × 1.5 = ₱18,750."],
                     "₱18,750.00."),
            _example("3. A store selling essential goods",
                     "Municipality. Essential commodities, as a retailer. Gross sales ₱900,000. Paid January 15.",
                     ["The usual retailers' figure: ₱8,000 + 1% of ₱500,000 = ₱13,000.",
                      "Essential goods pay one-half: ₱13,000 × 50% = ₱6,500."],
                     "₱6,500.00."),
            _example("4. A renewal paid late",
                     "The store in example 1 pays the whole year on March 10 instead.",
                     ["Only the first quarter, ₱2,500, was due on January 20. March 10 is one month and 18 days after, "
                      "so 2 months of interest.",
                      "Surcharge: 25% × ₱2,500 = ₱625. Interest: 2% × 2 months × (₱2,500 + ₱625) = ₱125.",
                      "The other three quarters are not yet due, so they carry no penalty: ₱7,500.",
                      "If the revenue code makes the whole year due on January 20, the surcharge is ₱2,500, the "
                      "interest ₱500 (on ₱12,500), and the total ₱13,000."],
                     "₱10,000 + ₱625 + ₱125 = ₱10,750.00. Paid by January 20, it would have been ₱10,000."),
            t.h2("Common mistakes"),
            t.ul(
                t.li(t.b("Using this year's sales. "), "The tax is on last year's gross sales, for the whole calendar "
                     "year."),
                t.li(t.b("Using net income. "), "Gross sales come before expenses. Profit or net income is the "
                     "wrong number."),
                t.li(t.b("Adding all the branches. "), "Each branch or outlet pays on its own sales where it is."),
                t.li(t.b("Thinking a BMBE certificate removes the tax. "), "It removes the income tax. The local tax "
                     "goes only if the local ordinance says so."),
                t.li(t.b("Forgetting the deadline is the 20th. "), "January 20, April 20, July 20 and October 20, not "
                     "the end of the month."),
                class_="plain-list rpt-notes",
            ),
            _faq(),
            _read_more(),
            t.p("Figures are worked out in your browser and nothing you type is sent or saved.", class_="muted note"),
            _loader(),
        ],
    }
