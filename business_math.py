"""Local business tax math for /tools/business-tax-calculator/ (Butch 2026-12-07, from his blueprint).

Every computation of the Business Tax Calculator lives here. The build runs it in CPython to fill the page, and the
browser runs this same file in MicroPython each time a value changes (as transfer_math.py does), so it keeps to what
MicroPython has: no imports, no f-strings, no decimal or datetime module. Money is kept in whole centavos (int) and
rates in ten-thousandths of a percent (int), so there is no floating-point rounding anywhere.

Republic Act No. 7160 (Local Government Code of 1991), checked word for word against Butch's Drive copy "book 2 LGC"
on 2026-12-07 (that copy numbers some paragraphs oddly, e.g. "(9)" for (a); the letters below are the Code's):
- Sec. 143(a): manufacturers, assemblers, repackers, processors, brewers, distillers, rectifiers, compounders:
  19 amounts for gross sales of the preceding calendar year (P165 below P10,000 ... P24,375 for P5M to below P6.5M),
  then not more than 37.5% of 1% at P6.5M or more.
- Sec. 143(b): wholesalers, distributors, dealers: 23 amounts (P18 below P1,000 ... P10,000 for P1M to below P2M),
  then not more than 50% of 1% at P2M or more.
- Sec. 143(c): exporters, and manufacturers, millers, producers, wholesalers, distributors, dealers or retailers of
  essential commodities (rice and corn; wheat or cassava flour, meat, dairy products, locally manufactured,
  processed or preserved food, sugar, salt and other agricultural, marine and fresh water products; cooking oil and
  cooking gas; laundry soap, detergents and medicine; farm implements, equipment, post-harvest facilities,
  fertilizers, pesticides, insecticides, herbicides and other farm inputs; poultry and animal feeds; school
  supplies; cement): not more than one-half of the rates in (a), (b) and (d).
- Sec. 143(d): retailers: 2% for gross sales of P400,000 or less, 1% for more than P400,000. Read here as 2% of the
  first P400,000 plus 1% of the excess, so a store never owes less for selling more (the table alone would give a
  store at P400,001 half the tax of one at P400,000). Asked Butch to confirm (2026-12-07).
- Sec. 143(e): contractors: 18 amounts (P27.50 below P5,000 ... P11,500 for P1M to below P2M), then not more than
  50% of 1% at P2M or more. The Code's own figures drop at P2M (P11,500 just below, P10,000 at P2M); kept as written.
- Sec. 143(f): banks and other financial institutions: not more than 50% of 1% of the listed gross receipts.
- Sec. 143(g): peddlers: not more than P50 per peddler a year.
- Sec. 143(h): other businesses: not more than 2% of gross sales or receipts for a business subject to excise,
  value-added or percentage tax under the NIRC (the Code sets no figure for the rest).
- Sec. 144: municipalities in Metro Manila may exceed the Sec. 143 maximums by up to 50%.
- Sec. 150(b): manufacturers, assemblers, contractors, producers and exporters with factories, project offices,
  plants or plantations: 30% of sales recorded in the principal office is taxable where that office is, 70% where
  the factory, project office, plant or plantation is (60/40 between factory and plantation, Sec. 150(c)).
- Sec. 151: a city may exceed the municipal maximums by up to 50%.
- Sec. 152(a): barangays tax stores or retailers with fixed business establishments with gross sales of the
  preceding year of P50,000 or less (cities) or P30,000 or less (municipalities), at not more than 1%.
- Secs. 165-167: calendar year; may be paid in quarterly installments within the first 20 days of January and of
  each following quarter (Jan 20, Apr 20, Jul 20, Oct 20).
- Sec. 168: surcharge of not more than 25% of the amount not paid on time; interest of not more than 2% a month on
  the unpaid amount including the surcharge, for no more than 36 months.
- Sec. 143 has no rule for a newly started business (Secs. 136 and 137, printing and franchise taxes, have the
  1/20 of 1% of capital rule, not Sec. 143), so a new business uses the rate its own revenue code sets.
Republic Act No. 9178 (BMBE Act), Sec. 7: BMBEs are exempt from tax on income from their operations; local
governments are only "encouraged" to reduce or exempt local taxes, fees and charges, so the exemption from the local
business tax depends on the local ordinance. Sec. 3(a): total assets up to P3,000,000, excluding the land.
Counting the months of interest: every month or part of a month after the deadline counts as one month (Butch
2026-12-05, as for the Transfer Tax Calculator).
"""

KINDS = {
    "retail": "Retailer (Sec. 143(d))",
    "mfg": "Manufacturer, assembler, repacker or processor (Sec. 143(a))",
    "whole": "Wholesaler, distributor or dealer (Sec. 143(b))",
    "ess": "Essential commodities or exporter (Sec. 143(c))",
    "contr": "Contractor (Sec. 143(e))",
    "bank": "Bank or other financial institution (Sec. 143(f))",
    "peddler": "Peddler (Sec. 143(g))",
    "other": "Other business (Sec. 143(h))",
}
ESS_AS = {"d": "as a retailer", "b": "as a wholesaler, distributor or dealer",
          "a": "as a manufacturer, miller, producer or exporter"}
WHERE = {"muni": "Municipality", "city": "City", "mm": "Metro Manila municipality"}
STATUS = {"existing": "Existing business (renewal)", "new": "Newly started business", "bmbe": "Certified BMBE"}
PAY = {"year": "The whole year", "q1": "1st quarter only", "q2": "2nd quarter only", "q3": "3rd quarter only",
       "q4": "4th quarter only"}
SITUS_KINDS = ("mfg", "contr")   # Sec. 150(b); essential-goods makers and exporters too (ess_as "a")
SITUS = {"all": "All of it (no factory or project office elsewhere)", "principal": "Principal office share (30%)",
         "factory": "Factory, plant or project office share (70%)"}
BRGY_LIMIT = {"muni": 3000000, "mm": 3000000, "city": 5000000}   # centavos: P30,000 and P50,000
MAX_MONTHS = 36
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
QNAMES = ["1st quarter", "2nd quarter", "3rd quarter", "4th quarter"]

# Sec. 143 schedules: (gross sales below this, in pesos, tax in centavos)
SCHED_A = [(10000, 16500), (15000, 22000), (20000, 30200), (30000, 44000), (40000, 66000), (50000, 82500),
           (75000, 132000), (100000, 165000), (150000, 220000), (200000, 275000), (300000, 385000),
           (500000, 550000), (750000, 800000), (1000000, 1000000), (2000000, 1375000), (3000000, 1650000),
           (4000000, 1980000), (5000000, 2310000), (6500000, 2437500)]
SCHED_B = [(1000, 1800), (2000, 3300), (3000, 5000), (4000, 7200), (5000, 10000), (6000, 12100), (7000, 14300),
           (8000, 16500), (10000, 18700), (15000, 22000), (20000, 27500), (30000, 33000), (40000, 44000),
           (50000, 66000), (75000, 99000), (100000, 132000), (150000, 187000), (200000, 242000), (300000, 330000),
           (500000, 440000), (750000, 660000), (1000000, 880000), (2000000, 1000000)]
SCHED_E = [(5000, 2750), (10000, 6160), (15000, 10450), (20000, 16500), (30000, 27500), (40000, 38500),
           (50000, 55000), (75000, 88000), (100000, 132000), (150000, 198000), (200000, 264000), (250000, 363000),
           (300000, 462000), (400000, 616000), (500000, 825000), (750000, 925000), (1000000, 1025000),
           (2000000, 1150000)]
TOP_RATE = {"a": 3750, "b": 5000, "e": 5000}   # ten-thousandths of a percent above the last bracket
TOP_FROM = {"a": "₱6,500,000", "b": "₱2,000,000", "e": "₱2,000,000"}

# what the page opens with: amounts and dates empty, rates at the ceilings of the Code
DEFAULTS = {"where": "muni", "basis": "code", "own_rate": "", "kind": "retail", "ess_as": "d", "status": "existing",
            "gross": "", "count": "1", "capital": "", "new_rate": "", "bmbe_exempt": "", "situs": "all",
            "pay": "year", "year": "", "paydate": "", "late_rule": "quarter", "surcharge": "25", "interest": "2",
            "int_base": "both"}


def scaled(v, places):
    """A number typed in, as an int scaled by 10**places ('0.75', 4 -> 7500). Commas are ignored; blanks, words
    and negatives count as zero; digits past `places` are dropped."""
    if v is None:
        return 0
    s = str(v).strip().replace(",", "").replace("₱", "")
    if not s or s.count(".") > 1:
        return 0
    bits = s.split(".")
    whole = bits[0] or "0"
    frac = bits[1] if len(bits) > 1 else ""
    if not whole.isdigit() or (frac and not frac.isdigit()) or len(whole) > 13:
        return 0
    frac = (frac + "0" * places)[:places]
    return int(whole) * (10 ** places) + (int(frac) if frac else 0)


def centavos(v):
    return scaled(v, 2)


def pct_units(v):
    """A percent as ten-thousandths of a percent: '0.5' -> 5000, '25' -> 250000."""
    return scaled(v, 4)


def ratio(num, den):
    """num / den rounded half up (both non-negative ints)."""
    return (2 * num + den) // (2 * den)


def part(amount, units):
    """amount (centavos) x percent (ten-thousandths of a percent), rounded half up to the centavo."""
    return ratio(amount * units, 1000000)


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


def month_days(y, m):
    if m == 2:
        return 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def parse_date(s):
    """'YYYY-MM-DD' as (y, m, d), or None."""
    bits = str(s or "").strip().split("-")
    if len(bits) != 3 or not all(b.isdigit() for b in bits):
        return None
    y, m, d = int(bits[0]), int(bits[1]), int(bits[2])
    if y < 1992 or y > 2200 or m < 1 or m > 12 or d < 1 or d > month_days(y, m):
        return None
    return (y, m, d)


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
    cents = ("0" + str(c % 100))[-2:]
    return "₱" + ",".join(parts) + "." + cents


def rate_text(units):
    """Ten-thousandths of a percent as '0.375%'."""
    whole = str(units // 10000)
    frac = ("0000" + str(units % 10000))[-4:].rstrip("0")
    if len(frac) < 2 and whole == "0":
        frac = (frac + "00")[:2]
    return whole + ("." + frac if frac else "") + "%"


def schedule(gross, key):
    """Sec. 143 ceiling for one schedule ("a", "b", "d" or "e") as ((numerator, denominator), rule text). The tax is
    returned unrounded as (numerator, denominator) so later multipliers round only once."""
    if key == "d":
        first = 40000000
        if gross <= first:
            return (gross * 20000, 1000000), "2% of " + peso(gross)
        return (first * 20000 + (gross - first) * 10000, 1000000), "2% of the first ₱400,000 + 1% of " + peso(gross - first)
    table = {"a": SCHED_A, "b": SCHED_B, "e": SCHED_E}[key]
    lo = 0
    for below, tax in table:
        if gross < below * 100:
            span = ("less than ₱" + peso(below * 100)[1:-3]) if lo == 0 else (
                "₱" + peso(lo * 100)[1:-3] + " to less than ₱" + peso(below * 100)[1:-3])
            return (tax, 1), "fixed amount for gross sales of " + span
        lo = below
    rate = TOP_RATE[key]
    return (gross * rate, 1000000), rate_text(rate) + " of " + peso(gross) + " (" + TOP_FROM[key] + " or more)"


def compute(d):
    g = lambda k: d.get(k) if d.get(k) is not None else DEFAULTS[k]
    where = g("where") if g("where") in WHERE else "muni"
    kind = g("kind") if g("kind") in KINDS else "retail"
    ess_as = g("ess_as") if g("ess_as") in ESS_AS else "d"
    status = g("status") if g("status") in STATUS else "existing"
    basis = "own" if g("basis") == "own" else "code"
    pay = g("pay") if g("pay") in PAY else "year"
    r = {"where": where, "kind": kind, "ess_as": ess_as, "status": status, "basis": basis, "pay": pay}
    r["gross"] = centavos(g("gross"))
    r["count"] = max(1, scaled(g("count"), 0)) if kind == "peddler" else 1
    r["situs_ok"] = status != "new" and (kind in SITUS_KINDS or (kind == "ess" and ess_as == "a"))
    r["situs"] = g("situs") if (r["situs_ok"] and g("situs") in SITUS) else "all"
    share = {"all": 100, "principal": 30, "factory": 70}[r["situs"]]
    r["taxable"] = ratio(r["gross"] * share, 100)
    mult = (3, 2) if where in ("city", "mm") else (1, 1)
    is_retail = kind == "retail" or (kind == "ess" and ess_as == "d")
    r["brgy"] = status != "new" and is_retail and 0 < r["gross"] <= BRGY_LIMIT[where]
    r["own_units"] = pct_units(g("own_rate"))
    rule = ""
    ceiling = 0
    if status == "new":
        r["capital"] = centavos(g("capital"))
        r["new_units"] = pct_units(g("new_rate"))
        annual = part(r["capital"], r["new_units"])
        rule = (rate_text(r["new_units"]) + " of capital investment " + peso(r["capital"])) if r["new_units"] else \
            "type the rate your revenue code sets for a new business"
        ceiling = annual
    elif r["brgy"]:
        ceiling = part(r["gross"], 10000)
        annual = part(r["gross"], r["own_units"]) if basis == "own" else ceiling
        rule = "barangay tax, " + (rate_text(r["own_units"]) if basis == "own" else "up to 1%") + " of " + peso(r["gross"]) + " (Sec. 152(a))"
    else:
        if kind == "peddler":
            num, den, rule = 5000 * r["count"], 1, "₱50 a year × " + str(r["count"]) + " peddler" + ("" if r["count"] == 1 else "s")
        elif kind == "bank":
            num, den, rule = r["taxable"] * 5000, 1000000, "0.5% of " + peso(r["taxable"])
        elif kind == "other":
            num, den, rule = r["taxable"] * 20000, 1000000, "2% of " + peso(r["taxable"])
        else:
            key = {"retail": "d", "mfg": "a", "whole": "b", "contr": "e", "ess": ess_as}[kind]
            (num, den), rule = schedule(r["taxable"], key)
            if kind == "ess":
                den *= 2
                rule = "one-half of " + rule
        if mult[0] != mult[1]:
            rule += " × 1.5 (" + ("city, Sec. 151" if where == "city" else "Metro Manila, Sec. 144") + ")"
        ceiling = ratio(num * mult[0], den * mult[1])
        if kind != "peddler" and not r["taxable"]:
            ceiling = 0
        if basis == "own":
            if kind == "peddler":
                annual = centavos(g("own_rate")) * r["count"]
                rule = peso(centavos(g("own_rate"))) + " a year × " + str(r["count"]) + " peddler" + ("" if r["count"] == 1 else "s")
            else:
                annual = part(r["taxable"], r["own_units"])
                rule = rate_text(r["own_units"]) + " of " + peso(r["taxable"]) + " (your revenue code)"
        else:
            annual = ceiling
    r["ceiling"] = ceiling
    r["over"] = basis == "own" and status != "new" and annual > ceiling
    r["bmbe_free"] = status == "bmbe" and g("bmbe_exempt") == "yes"
    if r["bmbe_free"]:
        annual = 0
        rule = "exempt by your local ordinance (R.A. 9178, Sec. 7)"
    if status != "new" and not r["bmbe_free"] and kind != "peddler" and not r["gross"]:
        rule = "type last year's gross sales"
    r["annual"] = annual
    r["rule"] = rule
    q = annual // 4
    r["quarters"] = [annual - 3 * q, q, q, q]   # any odd centavo goes to the 1st quarter
    # when, and the penalties
    paid = parse_date(g("paydate"))
    year = scaled(g("year"), 0)
    if not (1992 <= year <= 2200):
        year = paid[0] if paid else 0
    r["year"], r["paid"] = year, paid
    picked = [0, 1, 2, 3] if pay == "year" else [int(pay[1]) - 1]
    whole_year = pay == "year" and g("late_rule") == "year"
    r["s_units"], r["i_units"] = pct_units(g("surcharge")), pct_units(g("interest"))
    r["int_base"] = "tax" if g("int_base") == "tax" else "both"
    lines = []
    for i in ([-1] if whole_year else picked):
        due = (year, 1 + 3 * max(i, 0), 20) if year else None
        amt = annual if i < 0 else r["quarters"][i]
        months = months_late(due, paid) if (due and paid) else 0
        m = min(months, MAX_MONTHS)
        late = months > 0 and amt > 0
        sur = part(amt, r["s_units"]) if late else 0
        base = amt if r["int_base"] == "tax" else amt + sur
        intr = part(base, r["i_units"] * m) if late else 0
        lines.append({"q": i, "label": "whole year" if i < 0 else QNAMES[i], "due": due, "amount": amt, "months": months, "i_months": m if late else 0,
                      "late": late, "surcharge": sur, "interest": intr})
    r["lines"] = lines
    r["principal"] = sum(x["amount"] for x in lines)
    r["surcharge"] = sum(x["surcharge"] for x in lines)
    r["interest"] = sum(x["interest"] for x in lines)
    r["total"] = r["principal"] + r["surcharge"] + r["interest"]
    r["late"] = any(x["late"] for x in lines)
    r["capped"] = any(x["months"] > MAX_MONTHS for x in lines if x["late"])
    r["deadline"] = lines[0]["due"] if lines else None
    return r


def view(d):
    """What the page shows for one form: text for each output id and which parts are hidden."""
    r = compute(d)
    kind, status = r["kind"], r["status"]
    text, hidden = {}, {}
    hidden["ess-field"] = kind != "ess"
    hidden["count-field"] = kind != "peddler"
    hidden["gross-field"] = status == "new" or kind == "peddler"
    hidden["new-fields"] = status != "new"
    hidden["bmbe-field"] = status != "bmbe"
    hidden["situs-field"] = not r["situs_ok"]
    hidden["own-field"] = r["basis"] != "own" or status == "new"
    hidden["late-fields"] = not r["late"]
    hidden["rule-year"] = r["pay"] != "year"
    hidden["r-sur-row"] = not r["late"]
    hidden["r-int-row"] = not r["late"]
    hidden["r-share-row"] = r["situs"] == "all"
    text["own-label"] = "Your revenue code's tax per peddler a year (₱)" if kind == "peddler" else \
        "Your revenue code's rate (% of gross sales)"
    text["gross-label"] = "Gross receipts of the preceding year from these activities (₱)" if kind == "bank" else \
        "Gross sales or receipts of the preceding year (₱)"
    who = WHERE[r["where"]] + " · " + ("own rate" if r["basis"] == "own" else "ceiling of the Code")
    text["r-what"] = KINDS[kind].split(" (")[0] + (" " + ESS_AS[r["ess_as"]] if kind == "ess" else "") + " · " + who
    text["r-rule"] = "Rule applied: " + r["rule"]
    if not r["year"] or not r["paid"]:
        text["r-badge"], badge = "Add the tax year and payment date", "wait"
    elif r["late"]:
        text["r-badge"], badge = "Overdue", "late"
    else:
        text["r-badge"], badge = "On time", "ok"
    text["r-due"] = peso(r["total"])
    text["r-due-label"] = ("Barangay tax to pay" if r["brgy"] else "Business tax to pay") + \
        (" for the whole year" if r["pay"] == "year" else " for the " + QNAMES[int(r["pay"][1]) - 1])
    text["r-annual-label"] = "Full-year tax" + (" (ceiling of the Code)" if r["basis"] == "code" and status != "new" else "")
    text["r-annual"] = peso(r["annual"])
    text["r-principal-label"] = "Tax in this payment" + ("" if r["pay"] == "year" else " (one quarter)")
    text["r-principal"] = peso(r["principal"])
    text["r-sur-label"] = "Surcharge (" + rate_text(r["s_units"]) + " of the late tax)"
    text["r-sur"] = peso(r["surcharge"])
    im = max([x["i_months"] for x in r["lines"]] + [0])
    text["r-int-label"] = ("Interest (" + rate_text(r["i_units"]) + " a month, up to " + str(im) + " month"
                           + ("" if im == 1 else "s") + (", on the tax)" if r["int_base"] == "tax" else ", on tax and surcharge)"))
    text["r-int"] = peso(r["interest"])
    text["r-total"] = peso(r["total"])
    share = {"principal": "30%", "factory": "70%"}.get(r["situs"], "")
    text["r-share-label"] = ("Sales taxable here (" + share + " of " + peso(r["gross"]) + ", Sec. 150)") if share else \
        "Sales taxable here (Sec. 150)"
    text["r-share"] = peso(r["taxable"])
    if r["pay"] == "year":
        text["r-quarters"] = "Quarterly: " + " · ".join(peso(x) for x in r["quarters"]) + \
            " (due January 20, April 20, July 20 and October 20)."
    else:
        text["r-quarters"] = "Full year in four installments of about " + peso(r["quarters"][1]) + " each."
    if r["deadline"] and r["paid"]:
        late_lines = [x for x in r["lines"] if x["late"]]
        if late_lines:
            text["r-deadline"] = "Late: " + "; ".join(
                x["label"] + " (due " + date_text(x["due"]) + ", " + str(x["months"]) + " month" + ("" if x["months"] == 1 else "s") + ")"
                for x in late_lines) + "."
        else:
            text["r-deadline"] = "Due " + date_text(r["deadline"]) + ". Paid on time: no surcharge or interest."
    elif r["deadline"]:
        text["r-deadline"] = "Due " + date_text(r["deadline"]) + ". Type the date you will pay to check for penalties."
    else:
        text["r-deadline"] = "Type the tax year and the date you will pay to see the deadline."
    notes = []
    if r["brgy"]:
        notes.append("A store or retailer with a fixed place of business and gross sales of " + peso(BRGY_LIMIT[r["where"]])
                     + " or less is taxed by the barangay, not by the " + ("city" if r["where"] == "city" else "municipality")
                     + " (Sec. 152(a)), at up to 1%. Ask the barangay treasurer for its rate.")
    if status == "new":
        notes.append("The Code's schedules use last year's gross sales, which a new business does not have. Your revenue "
                     "code sets the first-year tax, for example as a percentage of the capital invested. From the next year, the tax "
                     "follows the gross sales of the year before.")
    if status == "bmbe" and not r["bmbe_free"]:
        notes.append("R.A. 9178 exempts a BMBE from income tax. It only encourages local governments to lower or remove "
                     "local taxes, so the business tax stays unless your local ordinance exempts BMBEs. Tick the box if it does.")
    if r["bmbe_free"]:
        notes.append("Exempt from the business tax under your local ordinance. Regulatory fees, such as the Mayor's "
                     "permit fee, may still apply unless the ordinance covers them too.")
    if kind == "other":
        notes.append("The 2% ceiling of Sec. 143(h) is for businesses under value-added, percentage or excise tax. For "
                     "any other business, the revenue code sets the rate.")
    if kind == "contr" and r["basis"] == "code" and 200000000 <= r["taxable"] < 230000000:
        notes.append("The Code's own figures drop at ₱2,000,000: just below it the tax is ₱11,500; from ₱2,000,000 it is "
                     "0.5%, which reaches ₱11,500 only at ₱2,300,000.")
    if r["over"]:
        notes.append("Check the rate: it gives more than the most the Code allows here (" + peso(r["ceiling"]) + ").")
    if r["situs"] != "all":
        notes.append("Sec. 150(b): " + ("30% of the sales recorded in the principal office is taxed where that office is."
                                        if r["situs"] == "principal" else
                                        "70% of the sales recorded in the principal office is taxed where the factory, "
                                        "plant or project office is."))
    if r["capped"]:
        notes.append("Interest stops at 36 months (Sec. 168).")
    if not r["annual"] and not r["bmbe_free"] and status != "new" and not (kind == "peddler"):
        notes.append("Type the gross sales or receipts of last year to work out the tax.")
    text["r-note"] = " ".join(notes)
    hidden["r-note"] = not notes
    return {"text": text, "hidden": hidden, "badge": "lbt-badge " + badge, "total": r["total"]}
