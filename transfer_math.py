"""Transfer tax math for /tools/transfer-tax-calculator/ (Butch 2026-12-05).

Every computation of the Transfer Tax Calculator lives here. The build runs it in CPython to fill the page, and the
browser runs this same file in MicroPython each time a value changes, so it keeps to what MicroPython has: no
imports, no f-strings, no decimal or datetime module. Money is kept in whole centavos (int) and rates in
ten-thousandths of a percent (int), so there is no floating-point rounding anywhere.

Republic Act No. 7160 (Local Government Code of 1991), checked word for word against Butch's Drive copy
"book 2 LGC" on 2026-12-05:
- Sec. 135(a): the province may tax the sale, donation, barter or any other mode of transferring ownership or title
  of real property at not more than 50% of 1% of the total consideration, or of the fair market value when the
  monetary consideration is not substantial, whichever is higher. Transfers under R.A. No. 6657 (agrarian reform)
  are exempt.
- Sec. 135(b): the seller, donor, transferor, executor or administrator pays within 60 days from the execution of
  the deed or from the date of the decedent's death. The Register of Deeds and the assessor require proof of payment.
- Sec. 151: a city may levy the taxes of a province, at rates up to 50% higher (so up to 0.75%).
- Sec. 168: the sanggunian may impose a surcharge of up to 25% on a tax not paid on time, and interest of up to 2% a
  month on the unpaid tax including the surcharge, for no more than 36 months. The local revenue code sets the
  actual rates, so both are fields on the page, filled in with these ceilings.
Built-in provincial rates (the same provincial revenue code of 2022 the RPT Calculator's built-in rates use,
Drive PDF, Chapter V, Secs. 67-72; checked 2026-12-05; no province name on the site, as in PR #278):
- Sec. 67: 50% of 1% of the consideration or the fair market value, whichever is higher; the fair market value is
  the one in the prevailing schedule of fair market values enacted by the Sangguniang Panlalawigan.
- Sec. 68: exempt: R.A. 6657 transfers; socialized housing projects under R.A. 7279 by accredited private entities
  and individuals.
- Sec. 69: paid to the Provincial/Municipal Treasurer within 60 days from the deed; a Deed of Adjudication from the
  date of death.
- Sec. 70: surcharge 25% of the original amount of tax due. Sec. 71: interest 2% a month "upon the unpaid amount"
  from the due date, at most 72% (36 months). Read here as the unpaid TAX (Sec. 168 of the Code adds the surcharge
  to the base); Butch confirmed 2026-12-05.
Counting the months of interest: every month or part of a month after the deadline counts as one month (Butch
2026-12-05: confirmed, as at his office; the page says to ask the treasurer if a bill differs).
"""

KINDS = {
    "sale": "Sale",
    "donation": "Donation",
    "barter": "Exchange (barter)",
    "inheritance": "Inheritance (transfer after a death)",
    "carp": "Agrarian reform transfer (R.A. 6657)",
    "housing": "Socialized housing project (R.A. 7279)",
}
PAYER = {
    "sale": "the seller",
    "donation": "the donor",
    "barter": "the transferor",
    "inheritance": "the executor or administrator of the estate",
    "carp": "nobody: the transfer is exempt",
    "housing": "the seller or transferor",
}
PRICED = ("sale", "barter", "housing")   # transfers with a price or value received
CEILING = {"builtin": 5000, "province": 5000, "city": 7500}   # 0.50% and 0.75%, in ten-thousandths of a percent
WHERE = {"builtin": "Municipality, built-in provincial rates", "province": "Municipality, your province's rates",
         "city": "City"}
DAYS_TO_PAY = 60
MAX_MONTHS = 36
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]

# what the page opens with: amounts and dates empty, rates at the ceilings of the Code
DEFAULTS = {"where": "builtin", "rate": "0.5", "kind": "sale", "price": "", "land": "", "bldg": "",
            "start": "", "paydate": "", "surcharge": "25", "interest": "2"}


def scaled(v, places):
    """A number typed in, as an int scaled by 10**places ('0.75', 4 -> 7500). Commas are ignored; blanks, words
    and negatives count as zero; digits past `places` are dropped."""
    if v is None:
        return 0
    s = str(v).strip().replace(",", "").replace("₱", "")
    if not s:
        return 0
    if s.count(".") > 1:
        return 0
    bits = s.split(".")
    whole = bits[0]
    frac = bits[1] if len(bits) > 1 else ""
    if whole == "":
        whole = "0"
    if not whole.isdigit() or (frac and not frac.isdigit()) or len(whole) > 13:
        return 0
    frac = (frac + "0" * places)[:places]
    return int(whole) * (10 ** places) + (int(frac) if frac else 0)


def centavos(v):
    return scaled(v, 2)


def pct_units(v):
    """A percent as ten-thousandths of a percent: '0.75' -> 7500, '25' -> 250000."""
    return scaled(v, 4)


def part(amount, units):
    """amount (centavos) x percent (ten-thousandths of a percent), rounded half up to the centavo."""
    return (amount * units + 500000) // 1000000


# ---- dates, without the datetime module ----
def days_from_civil(y, m, d):
    """Days since 1970-01-01 (Howard Hinnant's algorithm)."""
    if m <= 2:
        y -= 1
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def civil_from_days(z):
    z += 719468
    era = (z if z >= 0 else z - 146096) // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    y = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    d = doy - (153 * mp + 2) // 5 + 1
    m = mp + (3 if mp < 10 else -9)
    if m <= 2:
        y += 1
    return (y, m, d)


def parse_date(s):
    """'YYYY-MM-DD' as (y, m, d), or None."""
    s = str(s or "").strip()
    bits = s.split("-")
    if len(bits) != 3 or not all(b.isdigit() for b in bits):
        return None
    y, m, d = int(bits[0]), int(bits[1]), int(bits[2])
    if y < 1900 or y > 2200 or m < 1 or m > 12 or d < 1 or d > month_days(y, m):
        return None
    return (y, m, d)


def month_days(y, m):
    if m == 2:
        return 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def date_text(t):
    return MONTHS[t[1] - 1] + " " + str(t[2]) + ", " + str(t[0])


def months_late(deadline, paid):
    """Months of interest for a payment on `paid` after `deadline`: each month or part of a month counts as one."""
    if days_from_civil(*paid) <= days_from_civil(*deadline):
        return 0
    m = (paid[0] - deadline[0]) * 12 + (paid[1] - deadline[1])
    if paid[2] > min(deadline[2], month_days(paid[0], paid[1])):
        m += 1
    return max(m, 1)


def peso(c):
    """Centavos as '₱1,234.50'."""
    whole = str(c // 100)
    parts = []
    while len(whole) > 3:
        parts.insert(0, whole[-3:])
        whole = whole[:-3]
    parts.insert(0, whole)
    cents = str(c % 100)
    if len(cents) < 2:
        cents = "0" + cents
    return "₱" + ",".join(parts) + "." + cents


def rate_text(units):
    """Ten-thousandths of a percent as '0.75%'."""
    whole = str(units // 10000)
    frac = str(units % 10000)
    frac = ("0000" + frac)[-4:].rstrip("0")
    if len(frac) < 2 and whole == "0":
        frac = (frac + "00")[:2]
    return whole + ("." + frac if frac else "") + "%"


def compute(d):
    where = d.get("where") if d.get("where") in CEILING else "builtin"
    kind = d.get("kind") if d.get("kind") in KINDS else "sale"
    r = {"where": where, "kind": kind, "ceiling": CEILING[where]}
    r["price"] = centavos(d.get("price")) if kind in PRICED else 0
    r["land"] = centavos(d.get("land"))
    r["bldg"] = centavos(d.get("bldg"))
    r["fmv"] = r["land"] + r["bldg"]
    r["base"] = max(r["price"], r["fmv"])
    r["on"] = "price" if r["price"] and r["price"] >= r["fmv"] else ("fmv" if r["fmv"] else "")
    r["rate"] = pct_units(d.get("rate"))
    r["over"] = r["rate"] > r["ceiling"]
    r["exempt"] = kind == "carp" or (kind == "housing" and where == "builtin")
    r["on_tax"] = where == "builtin"  # built-in code Sec. 71: interest on the unpaid tax; RA 7160 Sec. 168: tax + surcharge
    r["tax"] = 0 if r["exempt"] else part(r["base"], r["rate"])
    start, paid = parse_date(d.get("start")), parse_date(d.get("paydate"))
    r["start"], r["paid"] = start, paid
    r["deadline"] = civil_from_days(days_from_civil(*start) + DAYS_TO_PAY) if start else None
    r["early"] = bool(start and paid and days_from_civil(*paid) < days_from_civil(*start))
    r["months"] = months_late(r["deadline"], paid) if (start and paid and not r["early"]) else 0
    r["late"] = r["months"] > 0 and r["tax"] > 0
    r["capped"] = r["months"] > MAX_MONTHS
    months = min(r["months"], MAX_MONTHS)
    r["s_rate"] = pct_units(d.get("surcharge"))
    r["i_rate"] = pct_units(d.get("interest"))
    r["surcharge"] = part(r["tax"], r["s_rate"]) if r["late"] else 0
    i_base = r["tax"] if r["on_tax"] else r["tax"] + r["surcharge"]
    r["interest"] = part(i_base, r["i_rate"] * months) if r["late"] else 0
    r["i_months"] = months if r["late"] else 0
    r["total"] = r["tax"] + r["surcharge"] + r["interest"]
    return r


def view(d):
    """What the page shows for one form: text for each output id, which parts are hidden, and the base rows."""
    r = compute(d)
    kind = r["kind"]
    text, hidden = {}, {}
    hidden["price-field"] = kind not in PRICED
    hidden["late-fields"] = not r["late"]
    hidden["r-sur-row"] = not r["late"]
    hidden["r-int-row"] = not r["late"]
    text["price-label"] = "Price in the deed (₱)" if kind != "barter" else "Value of what was received in exchange (₱)"
    text["start-label"] = "Date of the decedent's death" if kind == "inheritance" else "Date the deed was signed"
    text["r-what"] = KINDS[kind] + " · " + WHERE[r["where"]] + " · rate " + rate_text(r["rate"])
    text["r-tax"] = peso(r["tax"])
    text["r-tax-label"] = "Transfer tax (" + rate_text(r["rate"]) + " of " + peso(r["base"]) + ")"
    text["r-sur-label"] = "Surcharge (" + rate_text(r["s_rate"]) + " of the tax)"
    text["r-sur"] = peso(r["surcharge"])
    text["r-int-label"] = ("Interest (" + rate_text(r["i_rate"]) + " a month × " + str(r["i_months"]) + " month"
                           + ("" if r["i_months"] == 1 else "s") + (", on the tax)" if r["on_tax"] else ", on tax and surcharge)"))
    text["r-int"] = peso(r["interest"])
    text["r-total"] = peso(r["total"])
    text["r-due"] = peso(r["total"])
    if r["deadline"]:
        text["r-deadline"] = "Pay on or before " + date_text(r["deadline"]) + " (60 days from " + date_text(r["start"]) + ")."
    else:
        text["r-deadline"] = "Type the date " + ("of death" if kind == "inheritance" else "the deed was signed") + " to see the deadline."
    text["r-payer"] = "Who must pay under the law: " + PAYER[kind] + "."
    notes = []
    if r["exempt"] and kind == "carp":
        notes.append("Transfers under the Comprehensive Agrarian Reform Law (R.A. 6657) are exempt from this tax (Sec. 135).")
    elif r["exempt"]:
        notes.append("The built-in provincial code exempts socialized housing projects under R.A. 7279 by accredited "
                     "private developers and individuals.")
    if kind == "housing" and not r["exempt"]:
        notes.append("The built-in provincial code exempts socialized housing projects, but the Local Government Code "
                     "does not. Check whether your province's or city's revenue code does.")
    if r["exempt"]:
        pass
    elif not r["base"]:
        notes.append("Type " + ("" if hidden["price-field"] else "the price and ") + "the fair market value from the tax "
                     "declaration to work out the tax.")
    elif r["on"] == "price":
        notes.append("The price is the higher amount, so the tax is computed on the price.")
    elif r["price"]:
        notes.append("The fair market value is higher than the price, so the tax is computed on the fair market value.")
    else:
        notes.append("No money changes hands, so the tax is computed on the fair market value.")
    if r["over"]:
        notes.append("Check the rate: the Local Government Code allows at most " + rate_text(r["ceiling"]) + " for a "
                     + ("city" if r["where"] == "city" else "province") + ".")
    if r["early"]:
        notes.append("The payment date is before the " + ("date of death" if kind == "inheritance" else "deed") + ". Check the dates.")
    elif r["late"]:
        notes.append("Paid " + str(r["months"]) + " month" + ("" if r["months"] == 1 else "s") + " after the deadline"
                     + (", but interest stops at 36 months" if r["capped"] else "") + ". Each month or part of a month counts as one.")
    elif r["deadline"] and r["paid"] and r["tax"]:
        notes.append("Paid within the 60 days: no surcharge or interest.")
    text["r-note"] = " ".join(notes)
    rows = ""
    if not hidden["price-field"]:
        rows += _row("Price in the deed" if kind != "barter" else "Value received in exchange", r["price"], r["on"] == "price")
    rows += _row("Fair market value, land", r["land"], False)
    rows += _row("Fair market value, buildings and improvements", r["bldg"], False)
    rows += _row("Fair market value, total", r["fmv"], r["on"] == "fmv")
    return {"text": text, "hidden": hidden, "rows": rows, "total": r["total"]}


def _row(label, amount, used):
    return ("<tr" + (" class=\"used\"" if used else "") + "><th scope=\"row\">" + label + (" (used)" if used else "")
            + "</th><td>" + peso(amount) + "</td></tr>")
