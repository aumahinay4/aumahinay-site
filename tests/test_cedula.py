"""Checks for cedula_math.py (run: python3 tests/test_cedula.py). Cases 1-4 are from Butch's plan document;
the rest check the cap edges, interest by month (counted from January, Butch 2026-11-30), the ₱1 certificate,
the exemption, dividends and the barangay share."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cedula_math import DEFAULTS, compute, interest_pct, peso, view  # noqa: E402

EX = dict(DEFAULTS, salary=300000, business=150000)  # the plan's first example

fails = 0


def check(name, got, want):
    global fails
    ok = got == want
    fails += not ok
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else ": got %r, want %r" % (got, want)))


def ind(**kw):
    d = dict(DEFAULTS, salary=0, business=0, rp=0, month=2, office="mun")
    d.update(kw)
    return compute(d)


def corp(**kw):
    d = dict(DEFAULTS, tab="corporate", av=0, gross=0, dividends=0, month=2, office="mun")
    d.update(kw)
    return compute(d)


# Butch's plan, quick verification checklist
check("plan 1: salary 300k + business 150k, Feb", ind(salary=300000, business=150000)["total"], 45500)
check("plan 2: salary 6M, Jan = 5,005 (cap)", ind(salary=6000000, month=1)["total"], 500500)
check("plan 2: cap flagged", ind(salary=6000000, month=1)["capped"], True)
check("plan 3: corp AV 2M + GR 3M, Feb", corp(av=2000000, gross=3000000)["total"], 250000)
r = ind(salary=300000, business=150000, office="brgy")
check("plan 4: barangay 50/50", [(s[1], s[2]) for s in r["shares"]], [(50, 22750), (50, 22750)])
# rules
check("under 1,000 income = basic only", ind(salary=999)["total"], 500)
check("1,000 exactly = 6.00", ind(salary=1000)["total"], 600)
check("centavos and part-thousands dropped (455,800.75)", ind(salary=455800.75)["additional"], 45500)
check("individual sums three sources", ind(salary=100000, business=50500, rp=20600)["additional"], 17100)
check("cap edge 5,000,000 not capped", ind(salary=5000000)["capped"], False)
check("cap edge 5,001,000 capped", (ind(salary=5001000)["additional"], ind(salary=5001000)["capped"]), (500000, True))
check("corp per item floors (4,999 + 4,999 = 0)", corp(av=4999, gross=4999)["additional"], 0)
check("corp dividends count", corp(gross=3000000, dividends=2000000)["additional"], 200000)
check("corp cap 10,000", corp(gross=100000000)["total"], 1050000)
check("corp basic only", corp()["total"], 50000)
check("interest Jan/Feb 0", (interest_pct(1), interest_pct(2)), (0, 0))
check("interest Mar 6, Apr 8, Dec 24", (interest_pct(3), interest_pct(4), interest_pct(12)), (6, 8, 24))
check("April late example 491.40", ind(salary=300000, business=150000, month=4)["total"], 49140)
check("April interest 36.40", ind(salary=300000, business=150000, month=4)["interest"], 3640)
r = ind(salary=300000, business=150000, month=4, office="brgy")
check("April barangay split 245.70 each", [s[2] for s in r["shares"]], [24570, 24570])
check("December cap case 5,005 x 1.24", ind(salary=9000000, month=12)["total"], 620620)
check("corp December 2,500 + 24%", corp(av=2000000, gross=3000000, month=12)["total"], 310000)
check("voluntary certificate 1.00, no interest", ind(status="voluntary", salary=500000, month=12)["total"], 100)
check("exempt 0", ind(status="exempt", salary=500000)["total"], 0)
check("odd centavo stays with city/municipality", [s[2] for s in compute(dict(DEFAULTS, status="voluntary", office="brgy"))["shares"]], [50, 50])
check("blank and words count as zero", ind(salary="", business="abc", rp=None)["total"], 500)
check("negative counts as zero", ind(salary=-5000)["total"], 500)
check("peso format", (peso(45500), peso(620620), peso(5), peso(100000000)), ("₱455.00", "₱6,206.20", "₱0.05", "₱1,000,000.00"))
v = view(DEFAULTS)
check("page opens empty at ₱5.00 basic", (v["text"]["r-due"], "Type last year" in v["text"]["r-note"]), ("₱5.00", True))
check("all amount defaults empty", [DEFAULTS[k] for k in ("salary", "business", "rp", "av", "gross", "dividends")], [0] * 6)
v = view(EX)
check("example 1 = ₱455.00", v["text"]["r-due"], "₱455.00")
check("individual view hides corp fields", (v["hidden"]["corp-fields"], v["hidden"]["ind-income"]), (True, False))
v = view(dict(DEFAULTS, tab="corporate", av=2000000, gross=3000000))
check("corp view total 2,500", v["text"]["r-due"], "₱2,500.00")
check("corp view shows corp fields", (v["hidden"]["corp-fields"], v["hidden"]["ind-income"], v["hidden"]["ind-who"]), (False, True, True))
v = view(dict(DEFAULTS, status="exempt"))
check("exempt view hides income and interest", (v["hidden"]["income-set"], v["hidden"]["r-interest-row"], v["text"]["r-due"]), (True, True, "₱0.00"))
v = view(dict(DEFAULTS, salary=6000000, business=0, month=3))
check("cap note shown", "Cap reached" in v["text"]["r-note"], True)
check("March note says 6%", "adds 6%" in v["text"]["r-note"], True)
v = view(dict(EX, month=4))
check("city office note shows barangay half", "₱245.70 stays with the barangay" in v["text"]["r-note"], True)
v = view(dict(EX, office="brgy"))
check("barangay office: no extra note", "instead" in v["text"]["r-note"], False)
r = corp(av=2000000, gross=3000000, office="brgy")
check("corporation never split with barangay (IRR Art. 250)", [x[2] for x in r["shares"]], [250000])
v = view(dict(DEFAULTS, tab="corporate", office="brgy", av=2000000))
check("corp view hides office choice", (v["hidden"]["office-field"], v["hidden"]["corp-office"], "barangay" in v["text"]["r-note"]), (True, False, False))
print("%d failed" % fails)
sys.exit(1 if fails else 0)
