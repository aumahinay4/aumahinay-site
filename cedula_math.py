"""Community tax (cedula) math for /tools/cedula-calculator/ (Butch 2026-11-30).

Every computation of the Cedula Calculator lives here. The build runs it in CPython to fill the page with a
worked example, and the browser runs this same file in MicroPython each time a number changes, so it keeps to
what MicroPython has: no imports, no f-strings, no decimal module. Money is kept in whole centavos (int), so
there is no floating-point rounding anywhere: the tax is whole pesos, and interest is a whole percent of it.

Republic Act No. 7160 (Local Government Code of 1991), Book II, Title One, Chapter 2, Article Six (Community Tax);
checked word for word against Butch's Drive copy "book 2 LGC" on 2026-11-30:
- Sec. 157 individuals: basic tax P5.00; additional tax P1.00 for every P1,000 of income "regardless of whether
  from business, exercise of profession or from property"; the additional tax may not exceed P5,000.
  Administrative Order No. 260 (January 16, 1992), Sec. 1A(2)(b), names "salaries or gross receipts or earnings
  derived from the exercise of profession or the pursuit of any occupation" (cited in the BLGF Local Treasury
  Operations Manual, 2nd ed.). IRR Art. 246(b): husband and wife EACH pay the P5.00 basic tax; the additional tax
  is on their combined property and earnings.
- IRR Art. 250: barangay treasurers may be deputized only for the community tax of INDIVIDUALS, so a
  corporation's tax is always collected by the city or municipal treasurer.
- BLGF MC No. 01-001-2017: interest stops at 36 months (72%); within one tax year it never gets there.
- Sec. 158 juridical persons: basic tax P500; additional tax P2.00 for every P5,000 of the assessed value of
  real property it owns in the Philippines, and P2.00 for every P5,000 of gross receipts or earnings from
  business in the Philippines, during the preceding year; dividends received from other corporations count as
  gross receipts; the additional tax may not exceed P10,000.
- Sec. 159 exemptions: diplomatic and consular representatives, and transient visitors staying in the
  Philippines not more than three months.
- Sec. 161 the tax accrues on January 1 and is paid by the last day of February; unpaid tax earns interest of
  24% a year "from the due date until it is paid". Butch's office practice (2026-11-30): late interest is counted from January, 2% a month, so a
  payment in March carries 6%, April 8%, and December 24%.
- Sec. 162 a person not required to pay may still get a certificate for P1.00.
- Sec. 164 a portion goes to the national government for the cost of printing the forms; what the city or municipal treasurer collects goes wholly to the city's or municipality's general
  fund; what deputized barangay treasurers collect is split 50% to the city or municipality and 50% to the
  barangay where it was collected.
"""

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]

IND_BASIC = 500           # P5.00, in centavos
IND_STEP = 1000           # P1.00 for every full P1,000
IND_CAP = 500000          # additional tax at most P5,000.00
CORP_BASIC = 50000        # P500.00
CORP_STEP = 5000          # P2.00 for every full P5,000
CORP_CAP = 1000000        # additional tax at most P10,000.00
VOLUNTARY = 100           # P1.00 certificate for a person not required to pay (Sec. 162)

# what the page opens with: every amount field empty (Butch 2026-12-04: no default amounts), paid in February
DEFAULTS = {"tab": "individual", "status": "liable", "salary": 0, "business": 0, "rp": 0,
            "av": 0, "gross": 0, "dividends": 0, "month": 2, "office": "mun"}


def pesos(v):
    """Whole pesos of an amount typed in; blanks, words and negatives count as zero."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0
    if not (0 < v < 1e13):
        return 0
    return int(v)


def interest_pct(month):
    """Late interest in percent for a payment in this month (1-12): none in January or February, then 2% for
    every month counted from January (March 6% ... December 24%)."""
    month = int(month)
    if month <= 2:
        return 0
    return 2 * min(month, 12)


def peso(c):
    """Centavos as '₱1,234.50'."""
    neg = c < 0
    c = -c if neg else c
    whole = str(c // 100)
    parts = []
    while len(whole) > 3:
        parts.insert(0, whole[-3:])
        whole = whole[:-3]
    parts.insert(0, whole)
    cents = str(c % 100)
    if len(cents) < 2:
        cents = "0" + cents
    return ("−" if neg else "") + "₱" + ",".join(parts) + "." + cents


def compute(d):
    """The tax for one form. Returns amounts in centavos and the facts the page explains."""
    tab = d.get("tab") or "individual"
    month = int(d.get("month") or 2)
    if month < 1 or month > 12:
        month = 2
    r = {"tab": tab, "month": month, "basic": 0, "additional": 0, "uncapped": 0, "capped": False,
         "pct": 0, "interest": 0, "status": "liable", "lines": []}
    if tab == "corporate":
        av = pesos(d.get("av"))
        gross = pesos(d.get("gross")) + pesos(d.get("dividends"))
        a_av = (av // CORP_STEP) * 200
        a_gross = (gross // CORP_STEP) * 200
        r["lines"] = [["Real property, assessed value", av * 100, a_av], ["Gross receipts, with dividends", gross * 100, a_gross]]
        r["uncapped"] = a_av + a_gross
        r["basic"] = CORP_BASIC
        cap = CORP_CAP
    else:
        status = d.get("status") or "liable"
        r["status"] = status
        if status == "exempt":
            r["total"] = 0
            r["shares"] = _shares(0, d.get("office"))
            return r
        if status == "voluntary":
            r["basic"] = VOLUNTARY
            r["total"] = VOLUNTARY
            r["shares"] = _shares(VOLUNTARY, d.get("office"))
            return r
        sal, bus, rp = pesos(d.get("salary")), pesos(d.get("business")), pesos(d.get("rp"))
        base = sal + bus + rp
        r["lines"] = [["Salary or professional earnings", sal * 100, None], ["Business gross receipts", bus * 100, None],
                      ["Income from real property", rp * 100, None]]
        r["base"] = base * 100
        r["uncapped"] = (base // IND_STEP) * 100
        r["basic"] = IND_BASIC
        cap = IND_CAP
    r["additional"] = min(r["uncapped"], cap)
    r["capped"] = r["uncapped"] > cap
    tax = r["basic"] + r["additional"]
    r["pct"] = interest_pct(month)
    r["interest"] = tax * r["pct"] // 100  # whole pesos x whole percent: always exact centavos
    r["total"] = tax + r["interest"]
    r["shares"] = _shares(r["total"], "mun" if tab == "corporate" else d.get("office"))
    return r


def _shares(total, office):
    """Sec. 164 sharing, as [label, percent, centavos] rows; any odd centavo stays with the city or municipality."""
    if office == "brgy":
        brgy = total // 2
        return [["City or municipality general fund", 50, total - brgy], ["Barangay where it was collected", 50, brgy]]
    return [["City or municipality general fund", 100, total]]


def view(d):
    """What the page shows for one form: text for each output id, which rows are hidden, and the share rows."""
    r = compute(d)
    corp = r["tab"] == "corporate"
    text, hidden = {}, {}
    simple = (not corp) and r["status"] != "liable"
    hidden["ind-who"] = corp
    hidden["corp-who"] = not corp
    hidden["ind-income"] = corp or simple
    hidden["corp-fields"] = not corp
    hidden["income-set"] = simple
    hidden["office-field"] = corp
    hidden["corp-office"] = not corp
    hidden["month-field"] = simple
    hidden["r-additional-row"] = simple
    hidden["r-interest-row"] = simple
    month = r["month"]
    text["r-basic"] = peso(r["basic"])
    text["r-additional"] = peso(r["additional"])
    text["r-interest"] = peso(r["interest"])
    text["r-interest-label"] = "Interest (" + str(r["pct"]) + "%)" if r["pct"] else "Interest (paid on time)"
    text["r-total"] = peso(r["total"])
    text["r-due"] = peso(r["total"])
    if corp:
        text["r-basic-label"] = "Basic tax (corporation)"
        text["r-additional-label"] = "Additional tax (₱2 per full ₱5,000)"
        text["r-what"] = "Corporation · paid in " + MONTHS[month - 1]
    else:
        text["r-basic-label"] = "Basic tax" if r["status"] == "liable" else "Certificate"
        text["r-additional-label"] = "Additional tax (₱1 per full ₱1,000)"
        if r["status"] == "exempt":
            text["r-what"] = "Exempt (Sec. 159)"
        elif r["status"] == "voluntary":
            text["r-what"] = "Not required to pay · certificate only (Sec. 162)"
        else:
            text["r-what"] = "Individual · paid in " + MONTHS[month - 1]
    notes = []
    if corp:
        notes.append("Additional tax: " + peso(r["lines"][0][2]) + " on real property and " + peso(r["lines"][1][2])
                     + " on gross receipts.")
    elif r["status"] == "liable":
        if r["base"]:
            notes.append("Income counted: " + peso(r["base"]) + ", so " + peso(r["base"] // 1000)[1:-3] + " full ₱1,000s.")
        else:
            notes.append("Type last year's income above to add the additional tax.")
    if r["capped"]:
        notes.append("Cap reached: the additional tax would be " + peso(r["uncapped"]) + ", but the law caps it at "
                     + peso(CORP_CAP if corp else IND_CAP) + ".")
    if r["pct"] and not simple:
        notes.append("Paid after February: 2% for each month counted from January, so " + MONTHS[month - 1] + " adds "
                     + str(r["pct"]) + "%.")
    if (not corp) and r["status"] == "exempt":
        notes.append("Diplomatic and consular representatives, and visitors staying in the Philippines not more than "
                     "three months, do not pay the community tax.")
    if (not corp) and r["status"] == "voluntary":
        notes.append("A person not required to pay may still get a community tax certificate for ₱1.00.")
    if r["total"] and d.get("office") != "brgy" and not corp and (r["status"] != "liable" or r["base"]):
        half = r["total"] // 2
        notes.append("If a barangay treasurer collects it instead, " + peso(r["total"] - half)
                     + " goes to the city or municipality and " + peso(half) + " stays with the barangay.")
    text["r-note"] = " ".join(notes)
    rows = ""
    for s in r["shares"]:
        rows += ("<tr><th scope=\"row\">" + s[0] + "</th><td>" + str(s[1]) + "%</td><td>" + peso(s[2]) + "</td></tr>")
    return {"text": text, "hidden": hidden, "rows": rows, "total": r["total"]}
