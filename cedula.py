"""Community Tax (Cedula) Calculator: /tools/cedula-calculator/ (Butch 2026-11-30).

Built from Butch's Google Doc "Claude Prompt — Community Tax (Cedula) Calculator": two tabs (individual and
corporation), payment month, the collecting office, the late interest and the barangay share, with a reading
section under it. Changes from the plan: dividends from other corporations are counted as gross receipts, as
Sec. 158 says (the plan left them out); no server API or Tailwind, since the site is static; the ₱1.00
certificate for persons not required to pay (Sec. 162) is added.

Written in Python like the loan calculators (Butch 2026-11-26: "use python language, for consistency"):
cedula_math.py does every computation. The build runs it to fill the page with a worked example, and the browser
runs the same file in MicroPython (WebAssembly build, PyScript variant 1.29.0-6, from the jsDelivr CDN) each time
a number changes. tests/test_cedula.py checks it.
"""

from pathlib import Path

import tags as t
from cedula_math import DEFAULTS, MONTHS, interest_pct, view
from related_tools import tax_tools_bar
from tags import Raw

CEDULA_URL = "/tools/cedula-calculator/"
CEDULA_CHECKED = "November 2026"
LAW = "https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html"
# MicroPython for the web (MIT licence), PyScript build, pinned to one version on the jsDelivr CDN
MICROPYTHON = "https://cdn.jsdelivr.net/npm/@micropython/micropython-webassembly-pyscript@1.29.0-6/"
NOTE_URL = "/study-notes/community-tax-cedula/"
POST_URL = "/blog/the-cedula-explained/"

# The browser side, also in Python. It runs in MicroPython after cedula_math.py: it reads the form, asks
# cedula_math.view() what to show, and puts it on the page. `js` is MicroPython's door to the page.
CEDULA_UI_PY = r"""
import js

doc = js.document


def el(i):
    return doc.getElementById(i)


def picked(name):
    c = doc.querySelector('input[name="' + name + '"]:checked')
    return c.value if c else ""


state = {"tab": "individual"}


def read_form():
    return {"tab": state["tab"], "status": picked("status"), "salary": el("salary").value,
            "business": el("business").value, "rp": el("rp").value, "av": el("av").value,
            "gross": el("gross").value, "dividends": el("dividends").value, "month": el("month").value,
            "office": picked("office")}


def show(v):
    for k in v["hidden"]:
        el(k).hidden = v["hidden"][k]
    for k in v["text"]:
        el(k).textContent = v["text"][k]
    el("share-body").innerHTML = v["rows"]


def calc(*args):
    show(view(read_form()))


def set_tab(tab, push=True):
    state["tab"] = tab
    for name in ("individual", "corporate"):
        b = el("tab-" + name)
        b.setAttribute("aria-selected", "true" if name == tab else "false")
        b.className = "ced-tab" + (" active" if name == tab else "")
    if push:
        js.history.replaceState(None, "", "?tab=" + tab)
    calc()


def tab_click(e):
    set_tab(e.currentTarget.getAttribute("data-tab"))


def reset(*args):
    for k in ("salary", "business", "rp", "av", "gross", "dividends"):
        el(k).value = str(DEFAULTS[k]) if DEFAULTS[k] else ""
    el("month").value = str(DEFAULTS["month"])
    for name in ("status", "office"):
        doc.querySelector('input[name="' + name + '"][value="' + DEFAULTS[name] + '"]').checked = True
    calc()


form = el("cedula")
form.addEventListener("input", calc)
form.addEventListener("change", calc)
el("tab-individual").addEventListener("click", tab_click)
el("tab-corporate").addEventListener("click", tab_click)
el("ced-reset").addEventListener("click", reset)
start = "corporate" if "tab=corporate" in str(js.location.search) else "individual"
set_tab(start, False)
el("ced-status").hidden = True
el("ced-reset").hidden = False
"""


def _loader():
    """Starts MicroPython in the browser, then runs cedula_math.py and CEDULA_UI_PY. Until it starts, the page
    shows the worked example that the build filled in."""
    py = (Path(__file__).parent / "cedula_math.py").read_text(encoding="utf-8") + "\n" + CEDULA_UI_PY
    assert "</script" not in py.lower(), "the Python source would end its <script> tag early"
    return [
        t.script(Raw(py), type="text/x-python", id="cedula-py"),
        t.script(Raw(
            "document.getElementById('cedula').addEventListener('submit', e => e.preventDefault());\n"
            "try {\n"
            "  const { loadMicroPython } = await import('%s');\n"
            "  const mp = await loadMicroPython({ url: '%s', stdout: () => {} });\n"
            "  mp.runPython(document.getElementById('cedula-py').textContent);\n"
            "} catch (e) {\n"
            "  const s = document.getElementById('ced-status');\n"
            "  s.textContent = 'The calculator could not start. Please reload the page.';\n"
            "  console.error(e);\n"
            "}\n" % (MICROPYTHON + "micropython.mjs", MICROPYTHON + "micropython.wasm")), type="module"),
    ]


def _field(label, control, hint=None, row_id=None, hidden=False):
    return t.div(t.label(label, control, t.small(hint, class_="hint") if hint else None),
                 class_="field", id=row_id, hidden=hidden)


def _num(id_, value, placeholder=None):
    return t.input(type="number", id=id_, name=id_, value=str(value) if value else "", step="any", min="0",
                   inputmode="decimal", placeholder=placeholder)


def _radio(name, value, label, checked=False):
    return t.label(t.input(type="radio", name=name, value=value, checked=checked), " ", label, class_="choice")


def _month_select():
    opts = []
    for i, m in enumerate(MONTHS):
        pct = interest_pct(i + 1)
        label = m + (" (on time)" if not pct else " (+%d%% interest)" % pct)
        opts.append(t.option(label, value=str(i + 1), selected=(i + 1 == DEFAULTS["month"]) or None))
    return t.select(opts, id="month", name="month")


def _example(title, setup, lines, result):
    return t.div(t.h3(title), t.p(t.b("What you type: "), setup), t.ul([t.li(x) for x in lines], class_="rpt-steps"),
                 t.p(t.b("Result: "), result), class_="card rpt-example")


def _read_more():
    """Links to the site's longer pieces on the cedula, shown only once each is live."""
    from pages import live_notes, post_is_live  # imported here: pages.py imports this module
    links = []
    if any(n["slug"] == "community-tax-cedula" for n in live_notes()):
        links.append(t.li(t.a("Study Note: Community tax (cedula)", href=NOTE_URL),
                          " covers all the rules, including people who turn 18 during the year and new corporations."))
    if post_is_live(POST_URL):
        links.append(t.li(t.a("The Cedula, a Spanish-Era Tax That Never Left", href=POST_URL),
                          " tells where the cedula came from and why the clerk asks about your income."))
    if not links:
        return ""
    return t.div(t.h2("Read more"), t.ul(links, class_="plain-list rpt-notes"))


def cedula_page():
    v = view(DEFAULTS)  # the page opens with empty fields already worked out (basic tax only), even before Python starts
    txt, hid = v["text"], v["hidden"]
    out = lambda i, tag="span", **kw: getattr(t, tag)(txt[i], id=i, **kw)
    return {
        "title": "Cedula Calculator", "active": CEDULA_URL, "url": CEDULA_URL, "og_type": "website",
        "seo_title": "Community Tax (Cedula) Calculator, Philippines · Butch Mahinay",
        "description": "Free cedula (community tax certificate) calculator for the Philippines: basic and additional "
                       "tax for individuals and corporations, late interest by month, and the barangay share.",
        "body": [
            t.p("Free tool", class_="eyebrow"),
            t.h1("Community Tax (Cedula) Calculator"),
            t.p("Work out the community tax, better known as the cedula, for a person or a corporation: the basic tax, "
                "the additional tax on last year's income, any interest for paying late, and how the money is shared "
                "between the city or municipality and the barangay. Based on Sections 156 to 164 of the Local "
                "Government Code of 1991 (RA 7160).", class_="lead"),
            t.div(
                t.button("Individual", type="button", id="tab-individual", data_tab="individual", role="tab",
                         aria_selected="true", class_="ced-tab active"),
                t.button("Corporation", type="button", id="tab-corporate", data_tab="corporate", role="tab",
                         aria_selected="false", class_="ced-tab"),
                class_="ced-tabs", role="tablist", aria_label="Who pays",
            ),
            t.form(
                t.fieldset(
                    t.legend("1. Who is paying?"),
                    t.div(
                        t.div(_radio("status", "liable", "Required to pay", True),
                              _radio("status", "voluntary", "Not required, but wants a certificate"),
                              _radio("status", "exempt", "Exempt (diplomat or short-stay visitor)"), class_="choices"),
                        t.p("Required to pay: anyone 18 or older who has been regularly employed for a wage or salary for at "
                            "least 30 consecutive working days in the year, is in business or an occupation, owns real property with a total "
                            "assessed value of ₱1,000 or more, or must file an income tax return (Sec. 157).",
                            class_="hint block-hint"),
                        id="ind-who", hidden=hid["ind-who"],
                    ),
                    t.div(t.p("A corporation, domestic or resident foreign, doing business in the Philippines (Sec. 158).",
                              class_="hint block-hint"), id="corp-who", hidden=hid["corp-who"]),
                ),
                t.fieldset(
                    t.legend("2. Last year's income or property"),
                    t.div(
                        _field("Salary or professional earnings (₱)", _num("salary", DEFAULTS["salary"], "e.g. 300000"),
                               "Gross, for the whole of last year."),
                        _field("Business gross receipts (₱)", _num("business", DEFAULTS["business"], "optional")),
                        _field("Income from real property (₱)", _num("rp", DEFAULTS["rp"], "optional, e.g. rent received")),
                        t.p("For a married couple, use the combined earnings and property income of both. Each spouse pays the ₱5.00 basic tax.",
                            class_="hint block-hint"),
                        id="ind-income", hidden=hid["ind-income"],
                    ),
                    t.div(
                        _field("Assessed value of real property owned (₱)", _num("av", DEFAULTS["av"], "e.g. 2000000"),
                               "The value used for real property tax (as on the tax declarations), for all its property in the Philippines."),
                        _field("Gross receipts from business in the Philippines (₱)", _num("gross", DEFAULTS["gross"], "e.g. 3000000")),
                        _field("Dividends received from other corporations (₱)", _num("dividends", DEFAULTS["dividends"], "optional"),
                               "The law counts these as gross receipts."),
                        id="corp-fields", hidden=hid["corp-fields"],
                    ),
                    id="income-set", hidden=hid["income-set"],
                ),
                t.fieldset(
                    t.legend("3. When and where is it paid?"),
                    _field("Month of payment", _month_select(),
                           "Due by the last day of February. After that, 2% a month counted from January.",
                           row_id="month-field", hidden=hid["month-field"]),
                    t.div(t.p("Collected by", class_="field-title"),
                          t.div(_radio("office", "mun", "City or municipal treasurer", True),
                                _radio("office", "brgy", "Barangay treasurer"), class_="choices"),
                          id="office-field", hidden=hid["office-field"]),
                    t.p("A corporation pays at the city or municipal treasurer's office. Barangay treasurers collect "
                        "only from individuals.", id="corp-office", class_="hint block-hint", hidden=hid["corp-office"]),
                ),
                t.div(t.p("", id="ced-status", class_="hint"),
                      t.button("Clear", type="button", id="ced-reset", hidden=True),
                      class_="ced-actions"),
                id="cedula", class_="card rpt-form", novalidate=True, autocomplete="off",
            ),
            t.div(
                t.p(out("r-what", "b"), class_="rpt-av"),
                t.p("Community tax to pay", class_="rpt-due-label"),
                out("r-due", "p", class_="rpt-due"),
                out("r-note", "p", class_="rpt-av"),
                t.div(
                    t.table(
                        t.tbody(
                            t.tr(t.th(txt["r-basic-label"], scope="row", id="r-basic-label"), t.td(txt["r-basic"], id="r-basic")),
                            t.tr(t.th(txt["r-additional-label"], scope="row", id="r-additional-label"),
                                 t.td(txt["r-additional"], id="r-additional"), id="r-additional-row", hidden=hid["r-additional-row"]),
                            t.tr(t.th(txt["r-interest-label"], scope="row", id="r-interest-label"),
                                 t.td(txt["r-interest"], id="r-interest"), id="r-interest-row", hidden=hid["r-interest-row"]),
                            t.tr(t.th("Total", scope="row"), t.td(txt["r-total"], id="r-total"), class_="total"),
                        ),
                        class_="rpt-table",
                    ),
                    class_="table-scroll",
                ),
                t.h3("Who gets what"),
                t.div(
                    t.table(
                        t.thead(t.tr(t.th("Share"), t.th("Rate"), t.th("Amount"))),
                        t.tbody(Raw(v["rows"]), id="share-body"),
                        class_="rpt-table share",
                    ),
                    class_="table-scroll",
                ),
                class_="card rpt-result", aria_live="polite",
            ),
            t.div(
                t.h3("Educational & Estimation Disclaimer"),
                t.p("The Community Tax (Cedula) Calculator on aumahinay.dev is provided strictly for educational, "
                    "informational, and general estimation purposes only. The computation follows Sections 156 to 164 of "
                    "the Local Government Code of 1991 (Republic Act No. 7160), but the amount you pay depends on what you "
                    "declare and on how your city or municipality applies the law, including how it counts late interest."),
                t.p("Output generated by this tool is not an official assessment, a community tax certificate, or legal "
                    "advice. Always confirm the amount with your City or Municipal Treasurer's Office or your barangay "
                    "treasurer before paying."),
                class_="disclaimer rpt-disclaimer",
            ),
            tax_tools_bar(CEDULA_URL),
            t.h2("How the calculator works it out"),
            t.ol(
                t.li(t.b("Basic tax. "), "Every individual who must pay owes ₱5.00 (Sec. 157). Every corporation owes "
                     "₱500.00 (Sec. 158)."),
                t.li(t.b("Additional tax for an individual. "), "₱1.00 for every full ₱1,000 of last year's income from "
                     "salary or a profession, from business, and from real property, added together (Sec. 157; "
                     "salaries are named in Administrative Order No. 260 of 1992). Centavos and any "
                     "amount under ₱1,000 are left out: ₱455,800 counts as 455. The additional tax can never be more than "
                     "₱5,000, so an individual never pays more than ₱5,005 before interest."),
                t.li(t.b("Additional tax for a corporation. "), "₱2.00 for every full ₱5,000 of the assessed value of the "
                     "real property it owned last year, plus ₱2.00 for every full ₱5,000 of last year's gross receipts "
                     "from business in the Philippines. The two are worked out separately. Dividends received from other "
                     "corporations count as gross receipts. The additional tax can never be more than ₱10,000."),
                t.li(t.b("Interest for paying late. "), "The tax falls due on January 1 and can be paid without interest "
                     "until the last day of February. After that, the law adds interest of 24% a year \"from the due date "
                     "until it is paid\" (Sec. 161). This calculator counts it as a municipal treasurer's office does: "
                     "2% a month from January, so March adds 6%, April 8%, and December 24%. If your city or "
                     "municipality counts it another way, your receipt may differ, so ask the treasurer."),
                t.li(t.b("Who gets the money. "), "It depends on who collects it, as explained in \"How the cedula is "
                     "shared\" below. The result box shows both cases."),
                class_="rpt-steps",
            ),
            t.h2("Worked examples"),
            _example("1. An employee with a small business",
                     "Individual, required to pay. Salary ₱300,000, business gross receipts ₱150,000. Paid in February.",
                     ["Income counted: ₱450,000, or 450 full ₱1,000s, so the additional tax is ₱450.",
                      "Paid by the end of February, so no interest."],
                     "₱5 + ₱450 = ₱455."),
            _example("2. The same person, paying in April at the barangay",
                     "As in example 1, but paid in April to the barangay treasurer.",
                     ["April is the fourth month counted from January: 4 × 2% = 8%. Interest: ₱455 × 8% = ₱36.40.",
                      "Total: ₱491.40, shared ₱245.70 to the city or municipality and ₱245.70 to the barangay."],
                     "₱491.40. Paying in February would have saved ₱36.40."),
            _example("3. A high earner and the cap",
                     "Individual, required to pay. Salary ₱6,000,000. Paid in January.",
                     ["6,000 full ₱1,000s would make ₱6,000, but the additional tax is capped at ₱5,000."],
                     "₱5 + ₱5,000 = ₱5,005."),
            _example("4. A corporation",
                     "Corporation. Assessed value of real property ₱2,000,000, gross receipts ₱3,000,000. Paid in February.",
                     ["Real property: 400 full ₱5,000s × ₱2 = ₱800.",
                      "Gross receipts: 600 full ₱5,000s × ₱2 = ₱1,200. Additional tax: ₱2,000, under the ₱10,000 cap."],
                     "₱500 + ₱2,000 = ₱2,500."),
            t.h2("How the cedula is shared"),
            t.p("Where the money goes depends on who collects it (Sec. 164). The city or municipal treasurer "
                "deputizes the barangay treasurers to collect the community tax in their barangays, as long as each "
                "barangay treasurer is bonded. Barangay treasurers collect only from individuals; corporations pay "
                "at the city or municipal treasurer's office (Implementing Rules, Art. 250)."),
            t.ul(
                t.li(t.b("Paid at the city or municipal treasurer's office. "), "All of it goes to the general fund of "
                     "the city or municipality."),
                t.li(t.b("Paid to the barangay treasurer. "), "Only individuals can pay there. Half goes to the general fund of the city or "
                     "municipality, and half to the barangay where it was collected. A ₱491.40 cedula paid at the "
                     "barangay leaves ₱245.70 with the barangay."),
                t.li(t.b("Printing cost. "), "The Bureau of Internal Revenue prints the certificates. The law lets "
                     "the national government keep a portion of the proceeds to cover printing and distribution "
                     "(Sec. 164). In practice, the city or municipal treasury buys the blank certificates directly "
                     "from the BIR, so the full amount you pay is shared as shown above."),
                class_="plain-list rpt-notes",
            ),
            t.h2("When you need a cedula"),
            t.p("An individual who must pay the community tax must show the certificate when they acknowledge a "
                "document before a notary public, take an oath of office in the government, receive a license, "
                "certificate or permit from a public authority, pay a tax or fee, receive money from a public fund, "
                "transact other official business, or receive a salary or wage (Sec. 163). A corporation shows its "
                "certificate in the same kinds of dealings with public offices. From January 1 to April 15, last "
                "year's certificate is still accepted. No certificate is required to register as a voter."),
            t.h2("Good to know"),
            t.ul(
                t.li(t.b("Where to pay. "), "An individual pays in the city or municipality where they live; a corporation "
                     "pays where its principal office is (Sec. 160)."),
                t.li(t.b("Turning 18 or starting a business midyear. "), "A person who turns 18 or stops being exempt on or "
                     "before June 30 pays for that year, and has 20 days to pay if it happens on or before March 31. "
                     "From July 1 on, there is nothing to pay until next year. New corporations follow the same dates "
                     "(Sec. 161). This calculator does not count those 20 days, so ask the treasurer."),
                t.li(t.b("Interest has a limit. "), "Interest on unpaid community tax stops at 36 months, or 72% "
                     "(BLGF Memorandum Circular No. 01-001-2017). This calculator covers payments within the year, "
                     "so it never reaches that limit."),
                t.li(t.b("Exempt. "), "Only diplomatic and consular representatives, and transient visitors staying in the "
                     "Philippines not more than three months (Sec. 159)."),
                t.li(t.b("Not an ID. "), "The certificate shows that the year's tax was paid. It has no photo, so it does "
                     "not prove who you are."),
                class_="plain-list rpt-notes",
            ),
            _read_more(),
            t.p("Sources: ", t.a("Local Government Code of 1991 (RA 7160)", href=LAW, rel="noopener"),
                ", Secs. 156 to 164; its Implementing Rules, Arts. 246 and 250; Administrative Order No. 260 (1992); "
                "BLGF Local Treasury Operations Manual, 2nd edition; BLGF Memorandum Circular No. 01-001-2017; "
                "late interest counted from January as practised in a municipal treasurer's office. "
                "Last checked " + CEDULA_CHECKED + ".", class_="muted note sources-line"),
            t.p("Figures are worked out in your browser and nothing you type is sent or saved.", class_="muted note"),
            _loader(),
        ],
    }
