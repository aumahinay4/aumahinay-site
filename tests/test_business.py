"""Checks for business_math.py (run: python3 tests/test_business.py). The worked examples on the page and the 5 test
cases of Butch's blueprint are checked here too, so the page and the math cannot drift apart."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from business_math import (DEFAULTS, SCHED_A, SCHED_B, SCHED_E, compute, months_late, peso, rate_text,  # noqa: E402
                           view)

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


# the schedules as the Code prints them
check("Sec. 143(a): 19 brackets, P165 to P24,375", (len(SCHED_A), SCHED_A[0][1], SCHED_A[-1][1]), (19, 16500, 2437500))
check("Sec. 143(b): 23 brackets, P18 to P10,000", (len(SCHED_B), SCHED_B[0][1], SCHED_B[-1][1]), (23, 1800, 1000000))
check("Sec. 143(e): 18 brackets, P27.50 to P11,500", (len(SCHED_E), SCHED_E[0][1], SCHED_E[-1][1]), (18, 2750, 1150000))
check("brackets rise", all(a[0] < b[0] and a[1] < b[1] for s in (SCHED_A, SCHED_B, SCHED_E) for a, b in zip(s, s[1:])), True)
check("rate text", (rate_text(3750), rate_text(5000), rate_text(20000)), ("0.375%", "0.50%", "2%"))
# blueprint test cases
r = run(gross="600000", year="2027", paydate="2027-01-15")
check("TC1 municipal retailer 600k on time = 10,000 (2,500 a quarter)", (r["total"], r["quarters"], r["late"]),
      (1000000, [250000] * 4, False))
r = run(where="city", kind="whole", gross="2500000", year="2027", paydate="2027-01-18")
check("TC2 city wholesaler 2.5M = 18,750", r["total"], 1875000)
r = run(kind="ess", ess_as="d", gross="900000", year="2027", paydate="2027-01-15")
check("TC3 essential retailer 900k = 6,500", r["total"], 650000)
r = run(gross="600000", year="2027", paydate="2027-03-10")
check("TC4 (law: only Q1 late) 10,000 + 625 + 125 = 10,750", (r["surcharge"], r["interest"], r["total"]),
      (62500, 12500, 1075000))
r = run(gross="600000", year="2027", paydate="2027-03-10", late_rule="year")
check("TC4 (whole year due Jan 20) 10,000 + 2,500 + 500 = 13,000", (r["surcharge"], r["interest"], r["total"]),
      (250000, 50000, 1300000))
r = run(gross="25000")
check("TC5 sari-sari 25k in a municipality: barangay", (r["brgy"], r["annual"]), (True, 25000))
check("barangay limits: 30k municipality yes, 30,000.01 no; 50k city yes",
      (run(gross="30000")["brgy"], run(gross="30000.01")["brgy"], run(where="city", gross="50000")["brgy"],
       run(where="mm", gross="50000")["brgy"]), (True, False, True, False))
check("barangay rule is for retailers only", run(kind="whole", gross="25000")["brgy"], False)
# schedule edges
check("retail 400k = 8,000; 400,001 = 8,000.01", (run(gross="400000")["annual"], run(gross="400001")["annual"]),
      (800000, 800001))
check("manufacturer 9,999.99 = 165; 10,000 = 220", (run(kind="mfg", gross="9999.99")["annual"],
                                                    run(kind="mfg", gross="10000")["annual"]), (16500, 22000))
check("manufacturer 6.5M = 0.375% = 24,375", run(kind="mfg", gross="6500000")["annual"], 2437500)
check("wholesaler 750k to 1M = 8,800", run(kind="whole", gross="800000")["annual"], 880000)
check("contractor below 2M = 11,500; at 2M = 10,000 (as the Code prints it)",
      (run(kind="contr", gross="1999999")["annual"], run(kind="contr", gross="2000000")["annual"]), (1150000, 1000000))
check("contractor city first bracket = 41.25", run(kind="contr", where="city", gross="1000")["annual"], 4125)
check("bank 0.5%", run(kind="bank", gross="10000000")["annual"], 5000000)
check("peddlers: 3 in a city = 225", run(kind="peddler", where="city", count="3")["annual"], 22500)
check("other 2%", run(kind="other", gross="100000")["annual"], 200000)
check("essential manufacturer = half of (a)", run(kind="ess", ess_as="a", gross="100000")["annual"], 110000)
check("essential wholesaler in Metro Manila = half x 1.5", run(kind="ess", ess_as="b", where="mm", gross="2500000")["annual"],
      937500)
# own rate, situs, new, BMBE
r = run(basis="own", own_rate="1.5", gross="600000")
check("own rate 1.5% of 600k = 9,000", (r["annual"], r["over"]), (900000, False))
check("own rate above ceiling flagged", run(basis="own", own_rate="3", gross="600000")["over"], True)
r = run(kind="mfg", gross="10000000", situs="principal")
check("situs 30% of 10M taxed on the (a) schedule = 19,800", (r["taxable"], r["annual"]), (300000000, 1980000))
check("situs 70% = 7M at 0.375% = 26,250", run(kind="mfg", gross="10000000", situs="factory")["annual"], 2625000)
check("no situs for retailers", run(gross="600000", situs="principal")["taxable"], 60000000)
r = run(status="new", capital="500000", new_rate="0.05")
check("new business: 0.05% of 500k = 250", r["annual"], 25000)
check("new business with no rate = 0", run(status="new", capital="500000")["annual"], 0)
check("BMBE not exempt by default", run(status="bmbe", gross="600000")["annual"], 1000000)
check("BMBE exempt by ordinance", run(status="bmbe", gross="600000", bmbe_exempt="yes")["total"], 0)
# timing
check("months late (part of a month counts)", (months_late((2027, 1, 20), (2027, 1, 21)),
                                               months_late((2027, 1, 20), (2027, 2, 20)),
                                               months_late((2027, 1, 20), (2027, 3, 10))), (1, 1, 2))
r = run(gross="600000", pay="q2", year="2027", paydate="2027-04-20")
check("Q2 paid on April 20: on time", (r["late"], r["total"]), (False, 250000))
r = run(gross="600000", pay="q2", year="2027", paydate="2027-05-02", int_base="tax")
check("Q2 late, interest on tax only", (r["surcharge"], r["interest"]), (62500, 5000))
r = run(gross="600000", year="2027", paydate="2031-06-01")
check("interest stops at 36 months", (r["capped"], max(x["i_months"] for x in r["lines"])), (True, 36))
r = run(gross="600001", year="2027", paydate="2027-01-01")
check("odd centavo goes to Q1", r["quarters"], [250001, 250000, 250000, 250000])
# the view
v = view(DEFAULTS)
check("page opens at P0.00 with a prompt", (v["text"]["r-due"], "Type the gross sales" in v["text"]["r-note"]),
      ("₱0.00", True))
v = view(dict(DEFAULTS, gross="600000", year="2027", paydate="2027-03-10"))
check("late view", (v["badge"], v["text"]["r-deadline"]),
      ("lbt-badge late", "Late: 1st quarter (due January 20, 2027, 2 months)."))
v = view(dict(DEFAULTS, gross="600000", year="2027", paydate="2027-01-15"))
check("on-time view", (v["badge"], v["text"]["r-due"]), ("lbt-badge ok", "₱10,000.00"))
check("peso", peso(3656250), "₱36,562.50")
print("%d failed" % fails)
sys.exit(1 if fails else 0)
