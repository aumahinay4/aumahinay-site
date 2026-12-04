"""Checks for transfer_math.py (run: python3 tests/test_transfer.py). The worked examples on the page are checked
here too, so the page and the math cannot drift apart."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from transfer_math import (DEFAULTS, centavos, civil_from_days, compute, days_from_civil, months_late,  # noqa: E402
                           pct_units, peso, rate_text, view)

fails = 0


def check(name, got, want):
    global fails
    ok = got == want
    fails += not ok
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else ": got %r, want %r" % (got, want)))


def run(**kw):
    d = dict(DEFAULTS)
    d.update(kw)
    return compute(d)


# parsing
check("amount with commas and centavos", centavos("1,234,567.891"), 123456789)
check("blank, words, negative = 0", (centavos(""), centavos("abc"), centavos("-500"), centavos(None)), (0, 0, 0, 0))
check("rates", (pct_units("0.5"), pct_units("0.75"), pct_units(".6"), pct_units("25")), (5000, 7500, 6000, 250000))
check("rate text", (rate_text(5000), rate_text(7500), rate_text(6000), rate_text(250000), rate_text(12345)),
      ("0.50%", "0.75%", "0.60%", "25%", "1.2345%"))
check("peso format", (peso(0), peso(525000), peso(123456789)), ("₱0.00", "₱5,250.00", "₱1,234,567.89"))
# dates
check("date round trip", civil_from_days(days_from_civil(2026, 12, 5)), (2026, 12, 5))
check("60 days over a leap February", civil_from_days(days_from_civil(2028, 1, 15) + 60), (2028, 3, 15))
check("60 days, ordinary year", civil_from_days(days_from_civil(2027, 1, 15) + 60), (2027, 3, 16))
check("months late: on deadline = 0", months_late((2026, 5, 9), (2026, 5, 9)), 0)
check("months late: one day = 1", months_late((2026, 5, 9), (2026, 5, 10)), 1)
check("months late: exactly a month = 1", months_late((2026, 5, 9), (2026, 6, 9)), 1)
check("months late: month and a day = 2", months_late((2026, 5, 9), (2026, 6, 10)), 2)
check("months late: Jan 31 deadline, Feb 28 = 1", months_late((2027, 1, 31), (2027, 2, 28)), 1)
check("months late: Jan 31 deadline, Mar 1 = 2", months_late((2027, 1, 31), (2027, 3, 1)), 2)
# the base: higher of price and fair market value
r = run(price="1200000", land="1000000")
check("price higher: on price", (r["base"], r["on"], r["tax"]), (120000000, "price", 600000))
r = run(price="850000", land="600000", bldg="450000")
check("FMV higher (land + building): on FMV", (r["base"], r["on"], r["tax"]), (105000000, "fmv", 525000))
r = run(kind="donation", price="999999999", land="1000000")
check("donation ignores price", (r["price"], r["tax"]), (0, 500000))
r = run(kind="barter", price="2000000", land="1500000")
check("barter uses value received", r["tax"], 1000000)
r = run(kind="carp", land="1000000")
check("CARP exempt", (r["tax"], r["total"], r["exempt"]), (0, 0, True))
r = run(where="city", rate="0.75", price="2400000", land="1800000")
check("city ceiling 0.75%", r["tax"], 1800000)
r = run(where="city", rate="0.6", price="2400000", land="1800000")
check("city ordinance 0.6%", r["tax"], 1440000)
check("over the ceiling flagged", (run(rate="0.75")["over"], run(where="city", rate="0.75")["over"]), (True, False))
check("rounding half up to the centavo", run(price="333333.33", rate="0.5")["tax"], 166667)
# late payment
r = run(kind="inheritance", land="800000", start="2026-03-10", paydate="2026-08-20")
check("inheritance example: deadline", r["deadline"], (2026, 5, 9))
check("inheritance example: 4 months", r["months"], 4)
check("built-in: 4,000 + 1,000 + 320 (interest on the tax) = 5,320", (r["tax"], r["surcharge"], r["interest"], r["total"]),
      (400000, 100000, 32000, 532000))
r = run(where="province", kind="inheritance", land="800000", start="2026-03-10", paydate="2026-08-20")
check("Code Sec. 168: interest on tax + surcharge = 5,400", (r["interest"], r["total"]), (40000, 540000))
check("built-in is the default", DEFAULTS["where"], "builtin")
check("housing exempt only with built-in rates",
      (run(kind="housing", price="500000")["tax"], run(where="province", kind="housing", price="500000")["tax"]), (0, 250000))
r = run(price="900000", land="700000", start="2026-03-10", paydate="2026-05-09")
check("paid on day 60: no penalty", (r["late"], r["total"]), (False, 450000))
r = run(price="900000", land="700000", start="2026-03-10", paydate="2030-12-01")
check("interest stops at 36 months (72% of the tax)", (r["capped"], r["i_months"], r["interest"]), (True, 36, 324000))
r = run(where="province", price="900000", start="2026-03-10", paydate="2030-12-01")
check("36 months, Code rule (72% of tax + surcharge)", r["interest"], 405000)
r = run(where="province", price="900000", start="2026-03-10", paydate="2026-12-01", surcharge="10", interest="1")
check("lower local rates", (r["surcharge"], r["interest"]), (45000, 34650))
r = run(kind="carp", land="900000", start="2020-01-01", paydate="2026-01-01")
check("exempt: never late", (r["late"], r["total"]), (False, 0))
r = run(price="900000", start="2026-03-10", paydate="2026-03-01")
check("payment before deed flagged, no penalty", (r["early"], r["total"]), (True, 450000))
check("no dates: no deadline", run(price="900000")["deadline"], None)
# the view
v = view(DEFAULTS)
check("page opens at ₱0.00 with a prompt", (v["text"]["r-due"], "Type the price and the fair market value" in v["text"]["r-note"]),
      ("₱0.00", True))
check("page opens without late rows", (v["hidden"]["late-fields"], v["hidden"]["r-sur-row"]), (True, True))
v = view(dict(DEFAULTS, kind="donation"))
check("donation hides price", v["hidden"]["price-field"], True)
check("donation payer", v["text"]["r-payer"], "Who must pay under the law: the donor.")
v = view(dict(DEFAULTS, kind="inheritance", land="800000", start="2026-03-10", paydate="2026-08-20"))
check("inheritance view", (v["text"]["r-due"], v["hidden"]["late-fields"], v["text"]["start-label"]),
      ("₱5,320.00", False, "Date of the decedent's death"))
check("deadline text", v["text"]["r-deadline"], "Pay on or before May 9, 2026 (60 days from March 10, 2026).")
v = view(dict(DEFAULTS, price="850000", land="600000", bldg="450000"))
check("FMV row marked used", '<tr class="used"><th scope="row">Fair market value, total (used)' in v["rows"], True)
check("over-ceiling note", "at most 0.50%" in view(dict(DEFAULTS, rate="1", land="1"))["text"]["r-note"], True)
print("%d failed" % fails)
sys.exit(1 if fails else 0)
