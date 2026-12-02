"""Cash Book Practice: a six-part hands-on series on /tutorials/ (Butch, 2026-12-02 PH).

Butch: "The practice will start from the issuance of official receipt to the client. Then, preparation of
RCD by the Collector, then Preparation of the Liquidating Officer of RCD the Cash Book, Same as for
Disbursing start from the Voucher to cash book." Published Sundays 9 pm PH, January 3 to February 7, 2027.

Facts checked (December 2026) against the PDFs in Butch's Drive:
- BLGF Local Treasury Operations Manual (LTOM), 2nd Edition (2019, second printing 2020):
  Book II Sections 81, 84, 86, 88, 89, 90, 91; Annexes 12, 13, 14 and 18; LTOM Forms No. 1 and 2.
  Book III Sections 102, 103, 105, 106, 107, 108, 109; Annexes 22, 23, 24.
- COA Government Accounting Manual (GAM) for Local Government Units, Volume I: Sections 4(j), 61, 63, 64, 65,
  66, 70, 74, 75, 76, 77, 78, 79, 81, 82, 83, 96, 114, 122.
- RA 7160 (Local Government Code) Sections 305, 340 and 344 (text from Butch's Drive copy of Book II).
LTOM quotes the older Manual on the New Government Accounting System (MNGAS) for LGUs; where the GAM for LGUs
says something different, Part 6 lists it. Every amount below is computed by ledger() and checked by the
asserts at the bottom of this file, so a running balance can never be off.
Kept apart from Study Note 15 (what each book is, cash count rules, a one-day CRR) and Study Note 7 and 8
(the RCD and the RAAF as topics): this series is the worked month, from receipt to cashbook.
All names, numbers, offices and the Municipality of Maliwanag are made up.
"""

from decimal import Decimal as D

SERIES = {
    "title": "Cash Book Practice",
    "slug": "cash-book-practice",
    "intro": (
        "A hands-on practice that follows the papers of a local treasury from start to finish. Collections "
        "start at the official receipt and end in the cashbooks; payments start at the disbursement voucher "
        "and end in the cashbooks. Each part shows the filled-in forms, then gives you your own entries to "
        "make, with the answers behind Show answer. The steps follow the Local Treasury Operations Manual "
        "(LTOM), 2nd Edition, and the Government Accounting Manual for Local Government Units."
    ),
    "note": (
        "The Municipality of Maliwanag and every name, receipt number, check number and amount in this "
        "practice are made up. The cashbooks are drawn on the sample forms in the LTOM 2nd Edition; other forms are "
        "shortened to the columns being practiced. Written in a personal "
        "capacity for learning; always follow the forms and instructions of your own accountant and COA auditor."
    ),
    "checked": "December 2026",
}

LGU = "Municipality of Maliwanag"


def money(x):
    """₱-less money text: 18000 -> '18,000.00'; None -> ''."""
    return "" if x is None else f"{D(x):,.2f}"


def ledger(title, meta, opening, entries, head=("Date", "Reference", "Particulars", "Debit", "Credit", "Balance"),
           foot=False, kind=None):
    """A cashbook page as a ("form", ...) block, with the running balance computed here.
    opening = (date, text, amount); entries = [(date, ref, particulars, debit or None, credit or None)].
    Returns (block, closing balance, total debit, total credit)."""
    bal = D(opening[2])
    rows = [[opening[0], "", opening[1], None, None, bal]]
    dr_total = cr_total = D(0)
    for date, ref, part, dr, cr in entries:
        dr, cr = (D(dr) if dr is not None else None), (D(cr) if cr is not None else None)
        bal += (dr or 0) - (cr or 0)
        dr_total += dr or 0
        cr_total += cr or 0
        rows.append([date, ref, part, dr, cr, bal])
    total = ["", "", "Totals" if foot else None, dr_total, cr_total, bal] if foot else None
    if kind is None:  # which LTOM sample form the page is drawn on
        kind = next((k for w, k in (("Collector", "f1"), ("Liquidating", "f2"), ("Treasury", "a12"), ("Bank", "a13"),
                                    ("Advance", "a14")) if w in title), None)
    return ("form", title, meta, list(head), rows, total, kind), bal, dr_total, cr_total


def table(title, meta, head, rows, total=None):
    return ("form", title, meta, list(head), rows, total)


def rcd(fund, date, officer, report, a1=(), a2=(), b=(), c=(), begin=D(0), checks=(), cert=("", ""),
        ver=("", "", "Name and Signature"), ver_note=None):
    """A full Report of Collections and Deposits, laid out like the one in the ALTOS demo (LTOM Book II, Annex 18).
    a1: [(form, from, to, amount)] own receipts; a2: [(officer, report no., amount)]; b: [(officer or bank, ref, amount)];
    c: [(form, beginning, receipts, issued, ending)], each a (qty, from, to) or None; checks: [(check no., payor, amount)]."""
    collections = sum((D(x[3]) for x in a1), D(0)) + sum((D(x[2]) for x in a2), D(0))
    remitted = sum((D(x[2]) for x in b), D(0))
    chk = sum((D(x[2]) for x in checks), D(0))
    return ("rcd", {"lgu": LGU, "fund": fund, "date": date, "officer": officer, "report": report,
                    "a1": list(a1), "a2": list(a2), "b": list(b), "c": list(c), "begin": D(begin),
                    "cash": collections - chk, "checks_total": chk, "collections": collections,
                    "remitted": remitted, "balance": D(begin) + collections - remitted, "checks": list(checks),
                    "cert": cert, "ver": ver, "ver_note": ver_note})


def check_sum(rows, col):
    return sum((D(r[col]) for r in rows if r[col] is not None), D(0))


# ---------------------------------------------------------------- Part 1: the collector
P1_ORS = [  # OR No., payor, nature of collection, amount, paid in
    ["0012501", "Lito Garcia", "Market stall rental, March", D("1500"), "Cash"],
    ["0012502", "Rosa Medina", "Mayor's permit fee", D("800"), "Cash"],
    ["0012503", "Cancelled", "Amount written wrong; marked Cancelled", None, ""],
    ["0012504", "Nena Flores", "Business tax", D("2350"), "Cash"],
    ["0012505", "Gold Rice Trading", "Business tax", D("4200"), "Check, LBP No. 7745120"],
    ["0012506", "Tess Villar", "Certification fee", D("150"), "Cash"],
]
P1_TOTAL = check_sum(P1_ORS, 3)

P1_TRY_ORS = [
    ["0012507", "Mark Dizon", "Market stall rental, March", D("1500"), "Cash"],
    ["0012508", "Liza Ocampo", "Mayor's permit fee", D("650"), "Cash"],
    ["0012509", "Joel Pascual", "Sanitary inspection fee", D("200"), "Cash"],
    ["0012510", "Sunrise Bakery", "Business tax", D("3600"), "Cash"],
    ["0012511", "Ramil Tan", "Garbage fee", D("300"), "Cash"],
]
P1_TRY_TOTAL = check_sum(P1_TRY_ORS, 3)

P1_FORM1, P1_FORM1_BAL, _, _ = ledger(
    "Cashbook (Collector), LTOM Form No. 1",
    [("LGU", LGU), ("Collector", "Ana Reyes")],
    ("Mar 1", "Balance brought forward", 0),
    [("Mar 1", "01-045", "Collections, OR 0012501 to 0012506", P1_TOTAL, None),
     ("Mar 1", "01-045", "Remitted to Carla Santos, Liquidating Officer", None, P1_TOTAL)],
    head=("Date", "Report No.", "Particulars", "Collections (Debit)", "Remitted to LO (Credit)", "Balance on hand"),
)

P1_TRY_FORM1, P1_TRY_BAL, _, _ = ledger(
    "Answer: Cashbook (Collector), March 2",
    [("LGU", LGU), ("Collector", "Ana Reyes")],
    ("Mar 2", "Balance brought forward", P1_FORM1_BAL),
    [("Mar 2", "01-046", "Collections, OR 0012507 to 0012511", P1_TRY_TOTAL, None),
     ("Mar 2", "01-046", "Remitted to Carla Santos, Liquidating Officer", None, P1_TRY_TOTAL)],
    head=("Date", "Report No.", "Particulars", "Collections (Debit)", "Remitted to LO (Credit)", "Balance on hand"),
)


COL_VER = ("Carla Santos", "Liquidating Officer", "Name and Signature")
P1_RCD = rcd(
    "General Fund", "March 1, 2027", "Ana Reyes", "01-045",
    a1=[("AF No. 51", "0012501", "0012506", P1_TOTAL)],
    b=[("Carla Santos, Liquidating Officer", "RCD No. 01-045", P1_TOTAL)],
    c=[("AF No. 51 (Official Receipt)", (50, "0012501", "0012550"), None, (6, "0012501", "0012506"),
        (44, "0012507", "0012550"))],
    checks=[("LBP 7745120", "Gold Rice Trading", D("4200"))],
    cert=("Ana Reyes", "Collector"), ver=COL_VER)

P1_TRY_RCD = rcd(
    "General Fund", "March 2, 2027", "Ana Reyes", "01-046",
    a1=[("AF No. 51", "0012507", "0012511", P1_TRY_TOTAL)],
    b=[("Carla Santos, Liquidating Officer", "RCD No. 01-046", P1_TRY_TOTAL)],
    c=[("AF No. 51 (Official Receipt)", (44, "0012507", "0012550"), None, (5, "0012507", "0012511"),
        (39, "0012512", "0012550"))],
    cert=("Ana Reyes", "Collector"), ver=COL_VER)

# ---------------------------------------------------------------- Part 2: the liquidating officer
BEN_1 = D("5400")      # Ben Cruz, RCD 02-031, OR 0011201 to 0011208
CARLA_OWN_1 = [        # Carla Santos's own collections at the main window, March 1
    ["0013001", "Arnel Uy", "Business tax", D("1200"), "Cash"],
    ["0013002", "Mila Ortega", "Mayor's permit fee", D("950"), "Cash"],
    ["0013003", "Rey Navarro", "Business tax", D("1000"), "Cash"],
    ["0013004", "Joy Salazar", "Certification fee", D("450"), "Cash"],
]
CARLA_OWN_1_TOTAL = check_sum(CARLA_OWN_1, 3)
LO_1 = P1_TOTAL + BEN_1 + CARLA_OWN_1_TOTAL

BEN_2 = D("4850")      # March 2, RCD 02-032
CARLA_OWN_2 = D("10650")  # March 2, OR 0013005 to 0013010
LO_2 = P1_TRY_TOTAL + BEN_2 + CARLA_OWN_2

LO_VER = ("Municipal Treasurer", "Municipal Treasurer", "Name and Signature – Cashier/Treasurer")
P2_LO_RCD = rcd(
    "General Fund", "March 1, 2027", "Carla Santos", "112",
    a1=[("AF No. 51", "0013001", "0013004", CARLA_OWN_1_TOTAL)],
    a2=[("Ana Reyes", "01-045", P1_TOTAL), ("Ben Cruz", "02-031", BEN_1)],
    b=[("Municipal Treasurer", "RCD No. 112", LO_1)],
    c=[("AF No. 51 (Official Receipt)", (50, "0013001", "0013050"), None, (4, "0013001", "0013004"),
        (46, "0013005", "0013050"))],
    checks=[("LBP 7745120", "Gold Rice Trading", D("4200"))],
    cert=("Carla Santos", "Liquidating Officer"), ver=LO_VER)

P2_FORM2, P2_FORM2_BAL, _, _ = ledger(
    "Cashbook (Liquidating Officer), LTOM Form No. 2",
    [("LGU", LGU), ("Fund", "General Fund"), ("Liquidating Officer", "Carla Santos")],
    ("Mar 1", "Balance brought forward", 0),
    [("Mar 1", "112", "Collections of Ana Reyes, Ben Cruz and own", LO_1, None),
     ("Mar 1", "112", "Turned over to the Municipal Treasurer", None, LO_1)],
    head=("Date", "Report No.", "Particulars", "Debit", "Credit", "Balance on hand"),
)

P2_TRY_RCD = rcd(
    "General Fund", "March 2, 2027", "Carla Santos", "113",
    a1=[("AF No. 51", "0013005", "0013010", CARLA_OWN_2)],
    a2=[("Ana Reyes", "01-046", P1_TRY_TOTAL), ("Ben Cruz", "02-032", BEN_2)],
    b=[("Municipal Treasurer", "RCD No. 113", LO_2)],
    c=[("AF No. 51 (Official Receipt)", (46, "0013005", "0013050"), None, (6, "0013005", "0013010"),
        (40, "0013011", "0013050"))],
    cert=("Carla Santos", "Liquidating Officer"), ver=LO_VER)

P2_TRY_FORM2, P2_TRY_BAL, _, _ = ledger(
    "Answer: Cashbook (Liquidating Officer), March 2",
    [("Fund", "General Fund"), ("Liquidating Officer", "Carla Santos")],
    ("Mar 2", "Balance brought forward", P2_FORM2_BAL),
    [("Mar 2", "113", "Collections of Ana Reyes, Ben Cruz and own", LO_2, None),
     ("Mar 2", "113", "Turned over to the Municipal Treasurer", None, LO_2)],
    head=("Date", "Report No.", "Particulars", "Debit", "Credit", "Balance on hand"),
)

# ---------------------------------------------------------------- Part 3: the treasurer
LO_3 = D("12400")            # March 3, LO RCD 114
CIB_OPEN = D("2500000")      # Cash in Bank, General Fund, LBP current account, March 1

T_VER = ("", "", "Name and Signature")
T_NOTE = ("Not filled in: this is the Treasurer’s own RCD. The validated deposit slips are attached instead "
          "(LTOM Book II, Annex 18, instruction A.11).")
T_CERT = ("Municipal Treasurer", "Municipal Treasurer")
P3_T_RCD = [
    rcd("General Fund", "March 1, 2027", "Municipal Treasurer", "063",
        a2=[("Carla Santos, Liquidating Officer", "112", LO_1)],
        checks=[("LBP 7745120", "Gold Rice Trading", D("4200"))], cert=T_CERT, ver=T_VER, ver_note=T_NOTE),
    rcd("General Fund", "March 2, 2027", "Municipal Treasurer", "064", begin=LO_1,
        a2=[("Carla Santos, Liquidating Officer", "113", LO_2)],
        b=[("LBP, General Fund current account", "DS 0045871", LO_1),
           ("LBP, General Fund current account", "DS 0045872", LO_2)], cert=T_CERT, ver=T_VER, ver_note=T_NOTE),
]

P3_TRY_RCD = rcd("General Fund", "March 3, 2027", "Municipal Treasurer", "065",
                 a2=[("Carla Santos, Liquidating Officer", "114", LO_3)],
                 b=[("LBP, General Fund current account", "DS 0045873", LO_3)], cert=T_CERT, ver=T_VER, ver_note=T_NOTE)

P3_CIT, P3_CIT_BAL, P3_CIT_DR, P3_CIT_CR = ledger(
    "Cashbook – Cash in Treasury (LTOM Annex 12)",
    [("LGU", LGU), ("Fund", "General Fund")],
    ("Mar 1", "Balance brought forward", 0),
    [("Mar 1", "RCD 063", "Collections turned over by the Liquidating Officer", LO_1, None),
     ("Mar 2", "RCD 064", "Deposit of March 1 collections, DS 0045871", None, LO_1),
     ("Mar 2", "RCD 064", "Collections turned over by the Liquidating Officer", LO_2, None),
     ("Mar 2", "RCD 064", "Deposit of March 2 collections, DS 0045872", None, LO_2)],
)

P3_CIB, P3_CIB_BAL, _, _ = ledger(
    "Cashbook – Cash in Bank (LTOM Annex 13)",
    [("LGU", LGU), ("Fund", "General Fund"), ("Bank account", "LBP current account (made-up number 0000-0000-00)")],
    ("Mar 1", "Balance brought forward", CIB_OPEN),
    [("Mar 2", "DS 0045871", "Deposit of collections, RCD 063", LO_1, None),
     ("Mar 2", "DS 0045872", "Deposit of collections, RCD 064", LO_2, None)],
)

P3_TRY_CIT, P3_TRY_CIT_BAL, _, _ = ledger(
    "Answer: Cashbook – Cash in Treasury, March 3", [("Fund", "General Fund")],
    ("Mar 3", "Balance brought forward", P3_CIT_BAL),
    [("Mar 3", "RCD 065", "Collections turned over by the Liquidating Officer", LO_3, None),
     ("Mar 3", "RCD 065", "Deposit of March 3 collections, DS 0045873", None, LO_3)],
)

P3_TRY_CIB, P3_TRY_CIB_BAL, _, _ = ledger(
    "Answer: Cashbook – Cash in Bank, March 3", [("Fund", "General Fund")],
    ("Mar 3", "Balance brought forward", P3_CIB_BAL),
    [("Mar 3", "DS 0045873", "Deposit of collections, RCD 065", LO_3, None)],
)

# ---------------------------------------------------------------- Part 4: payment by check
GROSS_BRIGHT = D("14000")    # VAT-inclusive price of bond paper and ink
BASE_BRIGHT = GROSS_BRIGHT / D("1.12")   # price before VAT
EWT_BRIGHT = BASE_BRIGHT * D("0.01")     # 1% expanded withholding tax on goods (Study Note 11)
VAT_BRIGHT = BASE_BRIGHT * D("0.05")     # 5% VAT withheld (Study Note 11)
NET_BRIGHT = GROSS_BRIGHT - EWT_BRIGHT - VAT_BRIGHT
NORTHLINE = D("28450")
FUEL, PRINT = D("9800"), D("5600")

P4_CHECKS = [  # check no., date, DV no., payee, nature, office, amount (None = cancelled)
    ["0098201", "Mar 4", "2027-03-021", "Bright Office Supplies", "Bond paper and printer ink", "General Services", NET_BRIGHT],
    ["0098202", "Mar 4", "—", "Cancelled (spoiled: amount in words did not match the figures)", "", "", None],
    ["0098203", "Mar 4", "2027-03-022", "Northline Hardware", "Repair materials, market roof", "Engineering", NORTHLINE],
]

P4_CIB, P4_CIB_BAL, _, _ = ledger(
    "Cashbook – Cash in Bank, March 4",
    [("Fund", "General Fund"), ("Bank account", "LBP current account")],
    ("Mar 4", "Balance brought forward", P3_TRY_CIB_BAL),
    [("Mar 4", "Check 0098201", "Bright Office Supplies, DV 2027-03-021", None, NET_BRIGHT),
     ("Mar 4", "Check 0098202", "Cancelled (spoiled), no amount", None, None),
     ("Mar 4", "Check 0098203", "Northline Hardware, DV 2027-03-022", None, NORTHLINE)],
)

P4_RCI = table(
    "Report of Checks Issued (RCI), March 4 (LTOM Book III Annex 23)",
    [("LGU", LGU), ("Bank", "LBP, General Fund current account"),
     ("Report No.", "01-27-03-0004 (fund code, year, month, series; the fund code is made up)")],
    ["Check No.", "Date", "DV No.", "Payee", "Nature of payment", "Amount"],
    [[c[0], c[1], c[2], c[3], c[4], c[6]] for c in P4_CHECKS],
    ["", "", "", "", "Total", NET_BRIGHT + NORTHLINE])

P4_REGISTER = table(
    "Check Register, March 4 (LTOM Book III Annex 22)",
    [("Fund", "General Fund"), ("Bank account", "LBP current account")],
    ["Date issued", "Check No.", "Date released", "Payee", "Amount", "Received by"],
    [["Mar 4", "0098201", "Mar 4", "Bright Office Supplies", NET_BRIGHT, "signature of the supplier's representative, Mar 4"],
     ["Mar 4", "0098202", "—", "Cancelled", None, "—"],
     ["Mar 4", "0098203", "Mar 5", "Northline Hardware", NORTHLINE, "signature of the payee, Mar 5"]])

P4_TRY_CIB, P4_TRY_BAL, _, _ = ledger(
    "Answer: Cashbook – Cash in Bank, March 5", [("Fund", "General Fund")],
    ("Mar 5", "Balance brought forward", P4_CIB_BAL),
    [("Mar 5", "Check 0098204", "Pacific Fuel Station, DV 2027-03-023", None, FUEL),
     ("Mar 5", "Check 0098205", "Riverside Printing Press, DV 2027-03-024", None, PRINT)],
)

# ---------------------------------------------------------------- Part 5: cash advance for payroll
CA_1 = D("186400")           # net payroll, March 1-15
UNCLAIMED_EACH = D("1175")
CA_1_REFUND = UNCLAIMED_EACH * 2
CA_1_PAID = CA_1 - CA_1_REFUND
CA_2 = D("186400")           # net payroll, March 16-31
CA_2_REFUND = UNCLAIMED_EACH
CA_2_PAID = CA_2 - CA_2_REFUND

P5_CIB, P5_CIB_BAL, _, _ = ledger(
    "Cashbook – Cash in Bank (Treasurer), March 12",
    [("Fund", "General Fund"), ("Bank account", "LBP current account")],
    ("Mar 12", "Balance brought forward (made-up figure after March 8 to 11)", D("2318650")),
    [("Mar 12", "Check 0098206", "Cash advance for payroll, Elena Ramos, DV 2027-03-030", None, CA_1)],
)

P5_CA, P5_CA_BAL, _, _ = ledger(
    "Cashbook – Cash Advances (LTOM Annex 14)",
    [("LGU", LGU), ("Disbursing Officer", "Elena Ramos"), ("Fund", "General Fund")],
    ("Mar 12", "Balance brought forward", 0),
    [("Mar 12", "DV 2027-03-030", "Cash advance for payroll, March 1-15 (Check 0098206)", CA_1, None),
     ("Mar 15", "Payroll 2027-03-A", "Salaries paid to 38 employees", None, CA_1_PAID),
     ("Mar 18", "OR 0014011", "Refund of unclaimed salaries of 2 employees", None, CA_1_REFUND)],
)

P5_RCDISB = table(
    "Report of Cash Disbursements, March 1-15 payroll (LTOM Book III Annex 24)",
    [("Accountable officer", "Elena Ramos, Disbursing Officer"), ("Report No.", "made-up 01-27-03-01-0003")],
    ["Date", "Payee", "Reference", "Amount"],
    [["Mar 15", "Payroll, General Services Office, March 1-15 (38 employees paid)", "Payroll 2027-03-A", CA_1_PAID]],
    ["", "", "Total", CA_1_PAID])

P5_TRY_CA, P5_TRY_BAL_MAR31, _, _ = ledger(
    "Answer: Cashbook – Cash Advances, March 29 to April 1",
    [("Disbursing Officer", "Elena Ramos"), ("Fund", "General Fund")],
    ("Mar 29", "Balance brought forward", P5_CA_BAL),
    [("Mar 29", "DV 2027-03-061", "Cash advance for payroll, March 16-31 (Check 0098231)", CA_2, None),
     ("Mar 31", "Payroll 2027-03-B", "Salaries paid to 39 employees", None, CA_2_PAID)],
)
P5_TRY_CA_APR, P5_TRY_BAL_APR1, _, _ = ledger(
    "Answer: the same cashbook on April 1", [("Disbursing Officer", "Elena Ramos"), ("Fund", "General Fund")],
    ("Apr 1", "Balance brought forward", P5_TRY_BAL_MAR31),
    [("Apr 1", "OR 0014093", "Refund of unclaimed salary of 1 employee", None, CA_2_REFUND)],
    kind="a14",
)

# ---------------------------------------------------------------- Part 6: month-end
CIT_MID_DR = D("398630")     # March 4 to 30, RCDs 066 to 081 (made-up total; includes OR 0014011, the refund)
CIT_31 = D("14200")          # March 31 collections, received after the bank's cut-off
P6_CIT, P6_CIT_BAL, P6_CIT_DR, P6_CIT_CR = ledger(
    "Cashbook – Cash in Treasury, March, ruled and footed", [("Fund", "General Fund")],
    ("Mar 1", "Balance brought forward", 0),
    [("Mar 1-3", "RCD 063-065", "Collections (shown in Part 3)", LO_1 + LO_2 + LO_3, None),
     ("Mar 1-3", "RCD 063-065", "Deposits (shown in Part 3)", None, LO_1 + LO_2 + LO_3),
     ("Mar 4-30", "RCD 066-081", "Collections (daily lines not shown here)", CIT_MID_DR, None),
     ("Mar 4-30", "RCD 066-081", "Deposits (daily lines not shown here)", None, CIT_MID_DR),
     ("Mar 31", "RCD 082", "Collections, received after the bank's cut-off", CIT_31, None)],
    foot=True,
)

INTEREST = D("1275.40")
OTHER_CHECKS = D("604870")   # checks of March 8 to 30 not shown in Parts 4 and 5 (made-up total)
P6_CIB, P6_CIB_BAL, P6_CIB_DR, P6_CIB_CR = ledger(
    "Cashbook – Cash in Bank, March, ruled and footed", [("Fund", "General Fund"), ("Bank account", "LBP current account")],
    ("Mar 1", "Balance brought forward", CIB_OPEN),
    [("Mar 2-30", "Deposit slips", "Deposits of collections, RCD 063-081", P6_CIT_CR, None),
     ("Mar 4-5", "Checks 0098201-0098205", "Checks issued (shown in Part 4)", None, NET_BRIGHT + NORTHLINE + FUEL + PRINT),
     ("Mar 12", "Check 0098206", "Cash advance for payroll, Elena Ramos", None, CA_1),
     ("Mar 8-30", "Checks 0098207-0098230", "Other checks issued (daily lines not shown here)", None, OTHER_CHECKS),
     ("Mar 29", "Check 0098231", "Cash advance for payroll, Elena Ramos", None, CA_2),
     ("Mar 31", "JEV 2027-03-118", "Interest earned, per bank credit memo", INTEREST, None)],
    foot=True,
)
P6_RCI_TOTAL = NET_BRIGHT + NORTHLINE + FUEL + PRINT + CA_1 + OTHER_CHECKS + CA_2

P6_WRONG, _, _, _ = ledger(
    "Find the errors: a Cashbook – Cash in Bank page written by a new clerk", [("Fund", "General Fund")],
    ("Mar 4", "Balance brought forward", P3_TRY_CIB_BAL),
    [("Mar 4", "Check 0098201", "Bright Office Supplies", None, NET_BRIGHT),
     ("Mar 4", "Check 0098203", "Northline Hardware", None, D("28540"))],
)

P6_CIT_WRONG = table(
    "Find the error: a Cash in Treasury page", [("Fund", "General Fund")],
    ["Date", "Reference", "Particulars", "Debit", "Credit", "Balance"],
    [["Mar 3", "", "Balance brought forward", None, None, P3_CIT_BAL],
     ["Mar 3", "RCD 065", "Collections turned over by the Liquidating Officer", LO_3, None, LO_3],
     ["Mar 3", "RCD 065", "Deposit, DS 0045873", LO_3, None, D(0)]],
    ["", "", "Totals", LO_3 * 2, D(0), D(0)]) + ("a12",)

DIFFERENCES = [
    ["Certifications on the disbursement voucher",
     "LTOM Book III Section 103 lists the steps as: Accountant signs Box A, Treasurer certifies funds in Box B, "
     "approval in Box C.",
     "GAM Section 74: head of office in Box A, Accountant in Box B, Treasurer in Box C, and the budget officer "
     "certifies the appropriation in the CAFOA. Follow the voucher form your accountant uses."],
    ["Name of the liquidation report for a payroll cash advance",
     "Report of Disbursements (LTOM Book III Section 109 and Annex 24).",
     "Report of Cash Disbursements, or RCDisb (GAM Section 83)."],
    ["Who keeps the Cashbook – Cash Advances",
     "Annex 14 says the Treasurer maintains it to monitor the cash advances.",
     "GAM Section 82 says the Disbursing Officer maintains it."],
    ["Where the cashbook goes when a disbursing officer leaves the post",
     "Submitted to the Treasurer (LTOM Book III Section 109, Handling, Custody and Disposition of the Cashbook).",
     "Submitted to the Accountant (GAM Section 96)."],
]

# ---------------------------------------------------------------- the six parts
PARTS = [
    {
        "number": 1,
        "slug": "official-receipt-to-collector-cashbook",
        "title": "From the official receipt to the collector's cashbook",
        "summary": "Issue official receipts, prepare the collector's Report of Collections and Deposits, and post "
                   "it to the Collector's Cashbook (LTOM Form No. 1).",
        "publish_on": "2027-01-03 21:00",
        "body": [
            "Every peso that reaches a local treasury starts with one piece of paper: the official receipt. In this "
            "six-part practice you will follow the money of the made-up Municipality of Maliwanag from that receipt "
            "all the way to the cashbooks, then follow a payment from the voucher to the cashbook. Study Note 15 "
            "explains what each book is; here you will fill them in.",
            ("link", "Read first:", "Study Note 15: Cashbooks and daily records", "/study-notes/cashbooks-and-daily-records/"),
            ("promise", ["Issue official receipts the way the LTOM requires, including a cancelled one and a check "
                         "payment",
                         "Prepare a collector's Report of Collections and Deposits (RCD)",
                         "Post the RCD to the Collector's Cashbook, LTOM Form No. 1, and find its balance"]),
            ("h", "Meet the people in this practice"),
            ("list", ["Ana Reyes and Ben Cruz, collectors of the Municipality of Maliwanag",
                      "Carla Santos, a collector designated as Liquidating Officer (Part 2)",
                      "The Municipal Treasurer (Part 3)",
                      "Elena Ramos, Disbursing Officer (Part 5)"]),
            ("h", "Step 1: Issue the official receipt"),
            "On Monday, March 1, 2027, Ana collects at the treasury window. The LTOM sets the rules she follows for "
            "each receipt:",
            ("steps", [
                "Issue an official receipt at once for every payment, of any kind. A temporary receipt is never "
                "allowed (LTOM Book II, Section 81, items A and D).",
                "Use Accountable Form No. 51, the official receipt for taxes, licenses, fees and other dues for "
                "which no special form has been authorized. Real property tax has its own receipt, AF No. 56 "
                "(LTOM Book II, Section 86).",
                "Issue the pre-numbered receipts in strict numerical sequence. All copies must be exact carbon "
                "copies of the original (Section 81, item E).",
                "For a check payment, write the date, number and amount of the check and the purpose on the "
                "receipt, with the payor's address (Section 81, item E). The check must be payable to the "
                "treasurer's official title, never to a person's name or to \"Cash\" (Section 84).",
            ]),
            table("Official receipts issued by Ana Reyes, March 1, 2027 (AF No. 51)",
                  [("LGU", LGU), ("Fund", "General Fund")],
                  ["OR No.", "Payor", "Nature of collection", "Amount", "Paid in"],
                  P1_ORS, ["", "", "Total", P1_TOTAL, ""]),
            ("tip", "OR 0012503 was spoiled when Ana wrote the wrong amount. She marked it Cancelled and issued the "
                    "next receipt. The cancelled receipt still counts: the RCD lists it in its place in the number "
                    "sequence (LTOM Book II, Annex 18, item 6b)."),
            ("h", "Step 2: Prepare the collector's RCD"),
            "At the close of the day, Ana prepares her Report of Collections and Deposits (Section 90, item A). "
            "Because the treasurer has designated a Liquidating Officer, she prepares it in five copies: four go "
            "to the Liquidating Officer and she keeps the fifth (LTOM Book II, Section 89; GAM for LGUs, Section 65). "
            "Her report number follows one series per year; 01-045 here means collector number 01, report 045.",
            P1_RCD,
            ("cite", "Layout: the RCD as printed in the ALTOS demo, which follows LTOM Book II, Annex 18. Ana signs the "
                     "certification; the Liquidating Officer signs the verification and acknowledgment."),
            ("h", "Step 3: Post to the Collector's Cashbook"),
            "Ana's own cashbook is LTOM Form No. 1. Its instructions say: the Debit column takes the total "
            "collections per RCD, the Credit column takes the amount remitted to the Liquidating Officer, and the "
            "balance is the collection not yet remitted.",
            P1_FORM1,
            "Ana's balance on hand is ₱0.00 because she remitted everything she collected. If it were not zero, "
            "the balance would have to match the cash and checks still in her hands.",
            ("yourturn", [
                "On Tuesday, March 2, Ana issues these receipts. Prepare her RCD No. 01-046 (collections, "
                "remittance, accountable forms and summary) and post it to her cashbook. She remits everything to "
                "Carla Santos at the end of the day.",
                table("Official receipts issued, March 2 (AF No. 51)", [],
                      ["OR No.", "Payor", "Nature of collection", "Amount", "Paid in"], P1_TRY_ORS),
            ], [
                P1_TRY_RCD, P1_TRY_FORM1,
                f"Total collections: ₱{money(P1_TRY_TOTAL)}. Five receipts were issued, so 39 remain "
                "(0012512 to 0012550). The balance on hand is ₱0.00.",
            ]),
        ],
        "quiz": [
            ("When must a collector issue an official receipt?",
             ["immediately, for every payment received", "only when the payor asks for one",
              "at the end of the day", "only for payments above ₱500"], 0,
             "LTOM Book II, Section 81, item A: no payment shall be received without immediately issuing an "
             "official receipt."),
            ("A taxpayer asks for a temporary receipt because the official receipts ran out. What does the LTOM say?",
             ["a temporary receipt is never allowed", "it is allowed for one day", "it is allowed if signed by "
              "the treasurer", "it is allowed for small amounts"], 0,
             "Section 81, item D: at no instance shall temporary receipts be issued for public funds."),
            ("To whom should a taxpayer's check be made payable?",
             ["to the treasurer's official title", "to the treasurer's own name", "to \"Cash\"",
              "to the collector"], 0,
             "Section 84: only the official title of the official is stated as payee; checks to a person's name "
             "or to \"Cash\" are not accepted."),
            ("How does a cancelled official receipt appear in the RCD?",
             ["in its place in the number sequence", "it is left out", "at the end of the month",
              "only in the Treasurer's RCD"], 0,
             "Annex 18, item 6b: the receipt numbers are listed including the cancelled ones, in numerical "
             "sequence."),
            ("In the Collector's Cashbook (Form No. 1), what does the balance show?",
             ["collections not yet remitted to the Liquidating Officer", "the money in the bank",
              "the total of the month", "the cash advances"], 0,
             "LTOM Form No. 1, instruction 8."),
        ],
        "sources": [
            "BLGF, Local Treasury Operations Manual (LTOM), 2nd Edition, Book II, Sections 81, 84, 86, 89 and 90; "
            "Annex 18 (Report of Collections and Deposits); LTOM Form No. 1 (Cashbook, Collector)",
            "COA, Government Accounting Manual for Local Government Units, Volume I, Sections 63 and 65",
            "RA 7160 (Local Government Code), Section 305(c): collections shall at all times be acknowledged "
            "properly",
        ],
    },
    {
        "number": 2,
        "slug": "liquidating-officer-rcd-and-cashbook",
        "title": "The Liquidating Officer's RCD and cashbook",
        "summary": "Check the collectors' reports, prepare the Liquidating Officer's RCD, post it to LTOM Form No. 2, "
                   "and turn the collections over to the Treasurer.",
        "publish_on": "2027-01-10 21:00",
        "body": [
            "In Part 1, Ana Reyes ended the day with an RCD and ₱9,000.00 in cash and a check. She does not give "
            "these to the Treasurer directly. In Maliwanag, the Treasurer has designated Carla Santos, one of the "
            "collectors, as Liquidating Officer. The Treasurer may designate Liquidating Officers from among the "
            "collectors whenever necessary (LTOM Book II, Section 89).",
            ("promise", ["Receive and check a collector's RCD the way the rules describe",
                         "Prepare the Liquidating Officer's RCD, which joins the collectors' reports with her own "
                         "collections",
                         "Post it to the Liquidating Officer's Cashbook, LTOM Form No. 2"]),
            ("h", "Step 1: Receive and check each collector's RCD"),
            ("steps", [
                "Count the money turned over and compare it with the RCD total.",
                "Check the receipts listed in the RCD against the duplicate copies of the official receipts, in "
                "number order, including any cancelled receipt.",
                "Check the accountable forms part of the RCD: the beginning balance, receipts, issues and ending "
                "balance. The GAM adds a physical count of the forms left with the collector and a signature at the "
                "back of the triplicate copy of the last receipt issued (GAM for LGUs, Section 64).",
                "Sign the verification and acknowledgment portion of the collector's RCD (GAM Section 65).",
            ]),
            ("cite", "The LTOM says the Liquidating Officer performs the procedures for the receipt and verification "
                     "of collections (Book II, Section 89, item B). GAM Section 64 spells out those procedures."),
            ("h", "Step 2: Prepare the Liquidating Officer's RCD"),
            "On March 1, Carla receives Ana's RCD No. 01-045 and Ben Cruz's RCD No. 02-031. She also collected at "
            "the main window herself, OR 0013001 to 0013004. Her own RCD, in four copies, summarizes all three "
            "(Section 89, item B).",
            table("Carla's own receipts, March 1 (AF No. 51)", [], ["OR No.", "Payor", "Nature of collection",
                                                                   "Amount", "Paid in"],
                  CARLA_OWN_1, ["", "", "Total", CARLA_OWN_1_TOTAL, ""]),
            P2_LO_RCD,
            ("cite", "Carla's own receipts go in A.1 (For Collectors); the collectors' reports go in A.2 (For Liquidating "
                     "Officers/Treasurers), with the officer's name, report number and amount (LTOM Book II, Annex 18, "
                     "instruction 6)."),
            ("h", "Step 3: Post to the Liquidating Officer's Cashbook"),
            "LTOM Form No. 2 is kept per fund. The Debit column takes the collections turned over by the collectors "
            "together with the Liquidating Officer's own collections; the Credit column takes what she turns over to "
            "the Treasurer; the balance is what she has not yet turned over.",
            P2_FORM2,
            ("h", "Step 4: Turn over to the Treasurer"),
            "Carla turns over the cash intact to the Treasurer, with the original and two copies of each "
            "collector's RCD and the duplicates of the official receipts. The Treasurer counts it and signs all "
            "copies of Carla's RCD. Carla keeps the fourth copy of her RCD and the collectors' RCDs (LTOM Book II, "
            "Section 89, item C).",
            ("tip", "\"Intact\" means the same money that was collected, with nothing taken out for change, "
                    "loans or payments. Money in a collector's hands may never be used to cash private checks "
                    "(LTOM Book II, Section 87, item B)."),
            ("yourturn", [
                f"On March 2, Carla receives Ana's RCD No. 01-046 (₱{money(P1_TRY_TOTAL)}, from Part 1) and Ben's "
                f"RCD No. 02-032 for ₱{money(BEN_2)}. Her own collections, OR 0013005 to 0013010, total "
                f"₱{money(CARLA_OWN_2)}. Prepare her RCD No. 113 and post it to her cashbook. She turns over "
                "everything to the Treasurer that afternoon.",
            ], [
                P2_TRY_RCD, P2_TRY_FORM2,
                f"Total turned over: ₱{money(LO_2)}. The balance on hand is ₱0.00. You will see this ₱{money(LO_2)} "
                "again in the Treasurer's books in Part 3.",
            ]),
        ],
        "quiz": [
            ("From whom may the Treasurer designate a Liquidating Officer?",
             ["from among the collectors", "from the Accounting Office", "from the bank", "from the Sanggunian"], 0,
             "LTOM Book II, Section 89."),
            ("What goes in the Debit column of the Liquidating Officer's Cashbook?",
             ["the collectors' collections turned over plus the LO's own collections",
              "the deposits made in the bank", "the checks issued", "the cash advances"], 0,
             "LTOM Form No. 2, instruction 5."),
            ("How does the Treasurer acknowledge the collections turned over by the Liquidating Officer?",
             ["by signing all copies of the LO's RCD", "by issuing a temporary receipt",
              "by a text message", "by signing only the last copy"], 0,
             "LTOM Book II, Section 89, item C."),
            ("How many copies of the RCD does a collector prepare when a Liquidating Officer is designated?",
             ["five", "two", "three", "one"], 0,
             "LTOM Book II, Section 89, item A, and GAM Section 65: four copies to the LO, the fifth kept by the "
             "collector."),
            ("A field collector works more than one day's travel from the treasury. When must the collections be "
             "turned over?",
             ["at least once a week or as soon as they reach ₱5,000", "once a month", "only at year-end",
              "whenever the collector visits town"], 0,
             "LTOM Book II, Section 90, item B, and GAM Section 63."),
        ],
        "sources": [
            "LTOM 2nd Edition, Book II, Sections 87, 89 and 90; Annex 18; LTOM Form No. 2 (Cashbook, Liquidating "
            "Officer)",
            "GAM for LGUs, Volume I, Sections 63, 64 and 65",
        ],
    },
    {
        "number": 3,
        "slug": "treasurer-cash-in-treasury-and-cash-in-bank",
        "title": "The Treasurer's RCD, Cash in Treasury and Cash in Bank",
        "summary": "Prepare the Treasurer's RCD, record collections and deposits in the Cashbook – Cash in Treasury, "
                   "and record the deposits in the Cashbook – Cash in Bank.",
        "publish_on": "2027-01-17 21:00",
        "body": [
            "The collections of Ana, Ben and Carla have reached the Treasurer. Now the money has two more stops: "
            "the Treasurer's vault and the bank. Each stop has its own cashbook, and both are updated and balanced "
            "daily (LTOM Book II, Section 90, item C).",
            ("promise", ["Prepare the Treasurer's RCD, including a day when the money arrives after the bank's cut-off",
                         "Post collections and deposits to the Cashbook – Cash in Treasury",
                         "Post the same deposits to the Cashbook – Cash in Bank"]),
            ("h", "The rule on deposits"),
            "The Treasurer deposits intact all collections, including those turned over by collectors, with the "
            "authorized depository bank daily or not later than the next banking day, records the deposits in the "
            "cashbook and prepares the RCD (LTOM Book II, Section 88, item A; GAM Section 66). Collections not "
            "deposited during the day because of the bank's cut-off are deposited on the next working day (Annex "
            "18, item C).",
            ("h", "Step 1: The Treasurer's RCD"),
            "Carla's ₱18,000.00 reached the Treasurer on March 1 after the bank's cut-off, so it was deposited the "
            "next morning. The Treasurer's RCD includes the validated deposit slips (GAM Section 63).",
            *P3_T_RCD,
            ("h", "Step 2: Cashbook – Cash in Treasury"),
            "This cashbook is kept by fund. Collections per RCD go to the Debit column; deposits per the RCD's "
            "deposit slips go to the Credit column. The balance must equal the cash in the hands of the Treasurer "
            "(LTOM Book II, Annex 12). At the end of each day the columns are ruled and the balance is carried "
            "forward as the next day's opening balance.",
            P3_CIT,
            f"At the end of March 1 the balance is ₱{money(LO_1)}: the cash kept in the vault overnight. At the end "
            "of March 2 it is ₱0.00 because everything was deposited.",
            ("h", "Step 3: Cashbook – Cash in Bank"),
            "Each deposit is also recorded in the Debit column of the Cashbook – Cash in Bank (LTOM Book II, "
            "Section 90, item C.2.a). This cashbook is kept by bank account and by fund; its reference is the "
            "number of the source document, here the deposit slip (Annex 13).",
            P3_CIB,
            ("h", "Step 4: Send the RCD to Accounting"),
            "The Treasurer forwards the RCD to the Accounting Unit with the copies of the official receipts and the "
            "validated deposit slips. The Accountant then prepares the journal entry (LTOM Book II, Section 91).",
            ("tip", "Each fund has its own books. The Special Education Fund and the Trust Fund have separate "
                    "cashbooks (LTOM Book III, Sections 111 and 112; GAM Sections 114 and 122), so their "
                    "collections never mix with the General Fund."),
            ("yourturn", [
                f"On Wednesday, March 3, Carla turns over LO RCD No. 114 for ₱{money(LO_3)} before the bank's "
                "cut-off, and the Treasurer deposits it the same day with deposit slip 0045873. Prepare the "
                "Treasurer's RCD No. 065 and the entries in both cashbooks.",
            ], [
                P3_TRY_RCD, P3_TRY_CIT, P3_TRY_CIB,
                f"Cash in Treasury ends at ₱{money(P3_TRY_CIT_BAL)}. Cash in Bank ends at "
                f"₱{money(P3_TRY_CIB_BAL)}: ₱{money(CIB_OPEN)} + ₱{money(LO_1)} + ₱{money(LO_2)} + "
                f"₱{money(LO_3)}.",
            ]),
        ],
        "quiz": [
            ("By when must the Treasurer deposit the day's collections?",
             ["daily, or not later than the next banking day", "within a week", "at the end of the month",
              "when the vault is full"], 0,
             "LTOM Book II, Section 88, item A; GAM Section 66."),
            ("In the Cashbook – Cash in Treasury, what goes in the Credit column?",
             ["deposits to the bank, based on the RCD", "collections received", "checks issued",
              "cash advances"], 0,
             "LTOM Book II, Section 90, item C.2.a and Annex 12."),
            ("The balance of the Cashbook – Cash in Treasury should equal what?",
             ["the cash in the hands of the Treasurer", "the bank balance", "the month's collections",
              "zero, always"], 0,
             "Annex 12, instruction 8. It is zero only when everything has been deposited."),
            ("A deposit of ₱12,400 is recorded in the Cash in Treasury Credit column. Where else is it recorded?",
             ["in the Debit column of the Cashbook – Cash in Bank", "in the Credit column of the Cash in Bank",
              "in the Check Register", "nowhere else"], 0,
             "LTOM Book II, Section 90, item C.2.a: deposits are also recorded in the debit column of the "
             "Cashbook – Cash in Bank."),
            ("How is the Cashbook – Cash in Bank kept?",
             ["by bank account and by fund", "one book for all funds", "by collector", "by month only"], 0,
             "LTOM Book II, Section 90, item C.2.b; GAM Section 78."),
        ],
        "sources": [
            "LTOM 2nd Edition, Book II, Sections 88, 90 and 91; Annexes 12 (Cashbook, Cash in Treasury), 13 "
            "(Cashbook, Cash in Bank) and 18 (RCD); Book III, Sections 111 and 112",
            "GAM for LGUs, Volume I, Sections 63, 66, 78, 114 and 122",
        ],
    },
    {
        "number": 4,
        "slug": "disbursement-voucher-to-cash-in-bank",
        "title": "From the disbursement voucher to the Cash in Bank cashbook",
        "summary": "Follow a payment by check: the voucher and its certifications, the check, the Check Register, the "
                   "Cashbook – Cash in Bank and the Report of Checks Issued.",
        "publish_on": "2027-01-24 21:00",
        "body": [
            "Collections fill the bank account; payments by check draw it down. In this part, the Municipality of "
            "Maliwanag pays a supplier. The money leaves only after several people certify the voucher, which is "
            "what the Local Government Code requires: \"No money shall be disbursed unless\" the budget officer, "
            "the accountant and the treasurer have each done their part (RA 7160, Section 344).",
            ("promise", ["Follow a disbursement voucher through its certifications and approval",
                         "Record the check in the Check Register and the Cashbook – Cash in Bank, including a "
                         "cancelled check",
                         "Prepare the Report of Checks Issued"]),
            ("h", "Step 1: The disbursement voucher"),
            "Bright Office Supplies delivered bond paper and printer ink worth ₱14,000.00 including VAT. A "
            "disbursement voucher (DV) is the form used to claim payment of an obligation (GAM Section 71). "
            "Before payment, the DV is certified by (GAM Section 74; RA 7160, Section 344):",
            ("steps", [
                "the head of the office that controls the fund: the claim is necessary, valid, proper and legal;",
                "the budget officer: an appropriation exists for it (the CAFOA, part of the DV);",
                "the accountant: the allotment is obligated and the supporting documents are complete; the "
                "accountant also assigns the DV number;",
                "the treasurer: funds are available;",
                "then the local chief executive approves it (GAM Section 75).",
            ]),
            f"The government withholds taxes from the payment before it reaches the supplier. Here ₱{money(EWT_BRIGHT)} "
            f"(1% expanded withholding tax) and ₱{money(VAT_BRIGHT)} (5% VAT) are withheld from the price before VAT "
            f"of ₱{money(BASE_BRIGHT)}, so the check is for ₱{money(NET_BRIGHT)}. Study Note 11 explains these rates.",
            ("link", "Read:", "Study Note 11: Taxes the treasury withholds for the BIR", "/study-notes/taxes-withheld-for-the-bir/"),
            ("h", "Step 2: Prepare and countersign the check"),
            "Checks are drawn only on duly approved DVs. The Treasurer draws the check and the Local Administrator "
            "countersigns it; in a municipality with no Administrator, the Mayor countersigns (GAM Section 76; LTOM "
            "Book III, Section 103, item A). The Accountant sends the bank an Accountant's Advice of Local Check "
            "Disbursements so the bank pays only covered checks (LTOM Book III, Section 103, item F).",
            ("h", "Step 3: The Check Register and release"),
            "The Treasurer releases the check only to the payee or an authorized representative, records it in the "
            "Check Register, and has the claimant sign for it (GAM Section 77). The claimant also signs the receipt "
            "portion of the DV.",
            P4_REGISTER,
            ("h", "Step 4: Cashbook – Cash in Bank"),
            "All checks issued, released or not, including cancelled checks, are recorded in the Cashbook – Cash in "
            "Bank in the order they were issued, in the Credit column (GAM Section 78; LTOM Book III, Section 103, "
            "item B).",
            P4_CIB,
            ("tip", "Check 0098202 was spoiled while being written. It keeps its line, marked Cancelled, so the check "
                    "numbers run without a gap. No amount is entered because no money left the bank. The spoiled "
                    "check is attached to the RCI and reported with the word Cancelled (LTOM Book III, Section 105, "
                    "item A)."),
            ("h", "Step 5: The Report of Checks Issued"),
            "The Treasurer prepares the RCI daily for each fund, listing every check including the cancelled ones, "
            "and submits it to the Accountant for recording (GAM Section 79; LTOM Book III, Section 103, item D). "
            "Paid vouchers and their supporting documents are perforated and stamped PAID (Section 103, item E).",
            P4_RCI,
            "The RCI total matches the two checks in the Credit column of the cashbook for March 4. That match is "
            "one of the month-end checks in Part 6.",
            ("yourturn", [
                f"On Friday, March 5, the Treasurer issues check 0098204 to Pacific Fuel Station for ₱{money(FUEL)} "
                f"(DV 2027-03-023) and check 0098205 to Riverside Printing Press for ₱{money(PRINT)} "
                "(DV 2027-03-024). Post both to the Cashbook – Cash in Bank and give the RCI total for the day.",
            ], [
                P4_TRY_CIB,
                f"RCI total for March 5: ₱{money(FUEL + PRINT)}. The bank balance in the cashbook falls to "
                f"₱{money(P4_TRY_BAL)}.",
            ]),
        ],
        "quiz": [
            ("Who certifies on the voucher that funds are available?",
             ["the treasurer", "the accountant", "the mayor", "the payee"], 0,
             "RA 7160, Section 344; GAM Section 74."),
            ("In a municipality with no Administrator, who countersigns the check?",
             ["the Mayor", "the Accountant", "the Budget Officer", "the payee"], 0,
             "GAM Section 76; LTOM Book III, Section 103, item A."),
            ("Is a cancelled check recorded in the Cashbook – Cash in Bank?",
             ["yes, in its place in the order of issue", "no, it is thrown away", "only at year-end",
              "only if it was released"], 0,
             "GAM Section 78: all checks issued, including cancelled checks, are recorded chronologically."),
            ("How often is the Report of Checks Issued prepared?",
             ["daily, for each fund", "monthly", "quarterly", "only when asked by COA"], 0,
             "GAM Section 79; LTOM Book III, Section 103, item D."),
            ("To whom may the Treasurer release a check?",
             ["only to the payee or an authorized representative", "to any employee of the supplier",
              "to the mayor's staff", "to anyone holding the DV"], 0,
             "GAM Section 77; LTOM Book III, Section 103, item C."),
        ],
        "sources": [
            "RA 7160 (Local Government Code), Section 344",
            "LTOM 2nd Edition, Book III, Sections 102, 103 and 105; Annexes 22 (Check Register) and 23 (Report of "
            "Checks Issued)",
            "GAM for LGUs, Volume I, Sections 70, 71, 74, 75, 76, 77, 78 and 79",
        ],
    },
    {
        "number": 5,
        "slug": "payroll-cash-advance-cashbook",
        "title": "The payroll cash advance, from voucher to liquidation",
        "summary": "Grant a cash advance for payroll, record it in the Cashbook – Cash Advances, pay the salaries, "
                   "refund the unclaimed pay with an official receipt, and liquidate.",
        "publish_on": "2027-01-31 21:00",
        "body": [
            "Some payments are hard to make by check, such as salaries paid in cash to many employees. For these, "
            "a disbursing officer receives a cash advance, pays the claimants, and then accounts for every peso "
            "(GAM Section 80; LTOM Book III, Section 106). Elena Ramos is Maliwanag's Disbursing Officer.",
            ("promise", ["Follow the voucher for a payroll cash advance",
                         "Keep the Cashbook – Cash Advances from the grant to the refund",
                         "Prepare the liquidation report and see where the refund lands in the Treasurer's books"]),
            ("h", "Before any cash advance"),
            ("list", [
                "The disbursing officer must be a permanently appointed official (LTOM Book III, Section 108, "
                "item A.4) and properly bonded (RA 7160, Section 305(f)).",
                "No new cash advance is given until the previous one is settled or properly accounted for "
                "(Section 108, item A.2). The accountant certifies this on the voucher (GAM Section 74).",
                "A cash advance is used only for its purpose, never to cash checks or to liquidate an earlier "
                "advance (Section 108, item A.8).",
            ]),
            ("h", "Step 1: The voucher and the check"),
            f"The payroll of the General Services Office for March 1 to 15 nets ₱{money(CA_1)}. The cash advance "
            "equals the net amount of the payroll (GAM Section 81). The Treasurer's office prepares the DV for the "
            "cash advance; it is certified and approved like any DV (Part 4); then the Treasurer issues check "
            "0098206 to Elena on March 12. The check is recorded in the Treasurer's Cashbook – Cash in Bank:",
            P5_CIB,
            ("h", "Step 2: The Cashbook – Cash Advances"),
            "Elena encashes the check and pays the claimants, recording the payment in the Cashbook – Cash Advances "
            "(LTOM Book III, Section 106, step L). The advance received goes to the Debit column; payments, refunds "
            "and adjustments go to the Credit column; the balance must equal the cash in her hands (LTOM Book II, "
            "Annex 14).",
            P5_CA,
            ("h", "Step 3: Refund the unclaimed pay"),
            f"Two employees did not claim their pay of ₱{money(UNCLAIMED_EACH)} each. Elena returns the "
            f"₱{money(CA_1_REFUND)} to the Treasurer, who issues official receipt 0014011 with the number of the "
            "cash advance check written on its face. Elena records the refund as a credit and attaches the receipt "
            "to her cashbook (LTOM Book III, Section 106, step M; GAM Section 82).",
            ("tip", "The refund is a collection too. OR 0014011 goes into the Treasurer's RCD for March 18, is "
                    "debited to the Cashbook – Cash in Treasury, and is deposited like any other collection "
                    "(Part 3). Money that leaves the bank as an advance comes back to the bank through the same "
                    "receipt, RCD and deposit path."),
            ("h", "Step 4: Liquidate"),
            "A payroll cash advance is liquidated within five days after the end of the pay period (GAM Section "
            "83; LTOM Book III, Section 109, item A.1.a). Elena prepares the report, attaches the paid payroll and "
            "a copy of the refund receipt, signs \"Certified Correct\", and submits it to the Accounting Office "
            "(Section 106, step N).",
            P5_RCDISB,
            f"Check: paid ₱{money(CA_1_PAID)} + refunded ₱{money(CA_1_REFUND)} = advance ₱{money(CA_1)}. Her "
            "cashbook balance is ₱0.00.",
            ("yourturn", [
                f"On March 29 Elena receives check 0098231 for ₱{money(CA_2)}, the net payroll for March 16 to 31 "
                f"(DV 2027-03-061). On March 31 she pays 39 employees ₱{money(CA_2_PAID)}; one employee does not "
                f"claim ₱{money(CA_2_REFUND)}. On April 1 she refunds it and receives OR 0014093. Post her "
                "cashbook. What is her balance at the end of March 31, and what must she have in hand?",
            ], [
                P5_TRY_CA, P5_TRY_CA_APR,
                f"At the end of March 31 the balance is ₱{money(P5_TRY_BAL_MAR31)}, and she must have exactly that "
                "much cash in hand: the book balance is reconciled daily with the cash on hand (GAM Section 96). "
                f"After the April 1 refund the balance is ₱{money(P5_TRY_BAL_APR1)}. Her liquidation is due "
                "within five days after March 31.",
            ]),
        ],
        "quiz": [
            ("How much is a cash advance for payroll?",
             ["the net amount of the payroll for the pay period", "the gross payroll plus 10%",
              "one month of salaries", "whatever the disbursing officer asks"], 0,
             "GAM Section 81; LTOM Book III, Section 108, item C."),
            ("When is a payroll cash advance liquidated?",
             ["within five days after the end of the pay period", "within 30 days", "at year-end",
              "when COA asks"], 0,
             "GAM Section 83; LTOM Book III, Section 109, item A.1.a."),
            ("How is unclaimed salary returned?",
             ["refunded to the Treasurer, who issues an official receipt", "kept for the next payroll",
              "given to the employee's supervisor", "deposited by the disbursing officer in a personal account"], 0,
             "LTOM Book III, Section 106, step M; GAM Section 82."),
            ("Can a disbursing officer with an unliquidated cash advance get a new one?",
             ["no, not until the previous one is settled or properly accounted for", "yes, always",
              "yes, if the amount is small", "yes, with the mayor's text"], 0,
             "LTOM Book III, Section 108, item A.2."),
            ("The Cashbook – Cash Advances shows a balance of ₱1,175. What should the disbursing officer have?",
             ["₱1,175 in cash", "₱0 in cash", "₱1,175 in the bank", "a check for ₱1,175"], 0,
             "LTOM Book II, Annex 14, instruction 9; GAM Section 96."),
        ],
        "sources": [
            "RA 7160 (Local Government Code), Section 305(f)",
            "LTOM 2nd Edition, Book II, Annex 14 (Cashbook, Cash Advance); Book III, Sections 106, 107, 108 and "
            "109; Annex 24 (Report of Disbursements)",
            "GAM for LGUs, Volume I, Sections 61, 74, 80, 81, 82, 83 and 96",
        ],
    },
    {
        "number": 6,
        "slug": "month-end-rule-foot-and-check",
        "title": "Month-end: rule, foot, certify and check the books",
        "summary": "Close the month: rule and foot each cashbook, sign the certification, check the books against "
                   "one another, and find the errors in two practice pages.",
        "publish_on": "2027-02-07 21:00",
        "body": [
            "March is over in Maliwanag. Every cashbook in this practice now has a month of entries. Before April "
            "starts, each one is closed in the same way, and the books are checked against one another. A mistake "
            "that slipped past the daily balancing usually shows up here.",
            ("promise", ["Rule and foot a cashbook and write the certification",
                         "Check the cashbooks, RCDs and RCIs against one another",
                         "Find errors on a cashbook page, the way a reviewer would"]),
            ("h", "Step 1: Rule and foot"),
            "At the end of the month, or when a competent authority requires it, the accountable officer rules and "
            "foots each cashbook: draws a line, adds the Debit and Credit columns, and checks that the difference "
            "of the totals ties up with the running balance (LTOM Book II, Section 90, item C; Annexes 12 to 14, "
            "instruction D; GAM Section 96).",
            P6_CIT,
            f"Check: ₱{money(P6_CIT_DR)} − ₱{money(P6_CIT_CR)} = ₱{money(P6_CIT_BAL)}, the same as the running "
            "balance. That ₱" + money(P6_CIT_BAL) + " is the March 31 collection that came after the bank's cut-off: "
            "it must be in the vault, and it is deposited on April 1.",
            P6_CIB,
            f"Check: ₱{money(CIB_OPEN)} + ₱{money(P6_CIB_DR)} − ₱{money(P6_CIB_CR)} = ₱{money(P6_CIB_BAL)}. The "
            "interest was recorded from the journal entry voucher, as Annex 13 provides for interest and other "
            "bank transactions.",
            ("h", "Step 2: Write the certification"),
            "Below the totals, the Treasurer writes and signs the certification that LTOM Book II, Section 90, "
            "item C prescribes for the Cash in Treasury and Cash in Bank cashbooks:",
            ("quote", "I HEREBY CERTIFY that the foregoing is a correct and complete record of the cash transactions "
                      "had by me in my capacity as Treasurer/Cashier of __________ during the period from "
                      "__________, 20___ to __________, 20___, inclusive, as indicated in the corresponding columns."),
            "The Disbursing Officer's Cashbook – Cash Advances carries the same certification, with \"Disbursing "
            "Officer\" in place of \"Treasurer/Cashier\".",
            ("h", "Step 3: Check the books against one another"),
            table("Month-end checks for March", [],
                  ["Compare", "With", "Should be"],
                  [["Collector's Cashbook (Form 1), Debit total", "Total of the collector's RCDs", "Equal"],
                   ["Liquidating Officer's Cashbook (Form 2), Debit total",
                    "Collectors' RCDs turned over plus the LO's own collections", "Equal"],
                   ["Cash in Treasury, Debit total", "Total collections in the Treasurer's RCDs", "Equal"],
                   [f"Cash in Treasury, Credit total (₱{money(P6_CIT_CR)})",
                    "Deposits in the Cash in Bank Debit column, not counting interest", "Equal"],
                   [f"Cash in Bank, checks in the Credit column (₱{money(P6_RCI_TOTAL)})",
                    "Total of the March RCIs and the Check Register", "Equal"],
                   ["Cash in Treasury balance", "Cash counted in the vault", "Equal"],
                   ["Cash Advances balance", "Cash in the disbursing officer's hands", "Equal"]]),
            ("cite", "Each row follows from the instructions of the forms in LTOM Book II (Annexes 12 to 14 and "
                     "18, Forms 1 and 2) and Book III (Annexes 22 and 23). GAM Section 96 adds that the "
                     "disbursing officer and the accountant reconcile their records at least quarterly."),
            ("h", "Where the LTOM and the GAM say different things"),
            "The LTOM 2nd Edition quotes the older Manual on the New Government Accounting System (MNGAS) for "
            "LGUs in many places. The Government Accounting Manual for LGUs says some things differently. These "
            "are the differences met in this practice:",
            ("diffs", DIFFERENCES),
            ("yourturn", [
                "A new clerk wrote this Cash in Bank page for March 4. Compare it with the RCI in Part 4 (check "
                f"0098201 for ₱{money(NET_BRIGHT)} and check 0098203 for ₱{money(NORTHLINE)}). What is wrong?",
                P6_WRONG,
            ], [
                "Two things. First, check 0098202, the cancelled check, is missing: every check, cancelled ones "
                "included, must be recorded in order (GAM Section 78). Second, check 0098203 was posted as "
                f"₱28,540.00 instead of ₱{money(NORTHLINE)}, so the balance is ₱90.00 too low.",
                "A tip for finding such errors: when the difference between two totals can be divided evenly by 9 "
                "(here ₱90 ÷ 9 = ₱10), look first for two digits written in the wrong order, like 45 written as 54.",
            ]),
            ("yourturn", [
                "This Cash in Treasury page for March 3 shows a balance of ₱0.00, which looks right. Footing it "
                "shows the error. What is it?",
                P6_CIT_WRONG,
            ], [
                f"The deposit of ₱{money(LO_3)} was written in the Debit column instead of the Credit column. The "
                f"Debit total is ₱{money(LO_3 * 2)} and the Credit total ₱0.00, so the difference "
                f"(₱{money(LO_3 * 2)}) does not tie up with the ₱0.00 balance (Annex 12, instruction D). Move the "
                f"deposit to the Credit column: Debit ₱{money(LO_3)}, Credit ₱{money(LO_3)}, balance ₱0.00.",
            ]),
            "This ends the practice. Every collection in it began with an official receipt, and every payment with "
            "a voucher. If you can follow one peso through all six parts, you can trace any entry back to the paper "
            "it came from, which is what an auditor will do.",
        ],
        "quiz": [
            ("When does the accountable officer rule and foot the cashbook?",
             ["at the end of the month, or when a competent authority requires it", "only at year-end",
              "only during a cash count", "never; the accountant does it"], 0,
             "LTOM Book II, Section 90, item C."),
            ("After footing, the difference of the Debit and Credit totals should equal what?",
             ["the running balance", "zero", "the opening balance", "the bank statement"], 0,
             "Annexes 12 to 14, instruction D. (In the Cash in Bank book, add the opening balance first.)"),
            ("The month's Cash in Treasury credits should equal which entries in the Cash in Bank book?",
             ["the deposits in its Debit column", "the checks in its Credit column", "the interest",
              "the opening balance"], 0,
             "Every deposit leaves Cash in Treasury and enters Cash in Bank (LTOM Book II, Section 90, item C.2.a)."),
            ("A difference of ₱90 between two totals hints at what kind of error?",
             ["two digits written in the wrong order", "a missing page", "a cancelled check",
              "interest not recorded"], 0,
             "90 can be divided evenly by 9, the sign of a transposition such as 45 written as 54."),
            ("Under the GAM for LGUs, who maintains the Cashbook – Cash Advances?",
             ["the Disbursing Officer", "the Mayor", "the bank", "the Budget Officer"], 0,
             "GAM Section 82. The LTOM's Annex 14 names the Treasurer; Part 6 lists this difference."),
        ],
        "sources": [
            "LTOM 2nd Edition, Book II, Section 90; Annexes 12, 13, 14 and 18; LTOM Forms No. 1 and 2; Book III, "
            "Sections 103 and 109; Annexes 22, 23 and 24",
            "GAM for LGUs, Volume I, Sections 74, 78, 79, 82, 83 and 96",
        ],
    },
]


def part_url(p):
    return f"/tutorials/{SERIES['slug']}/{p['slug']}/"


# ---- the numbers must add up (run on import, so a build fails on any slip)
assert P1_TOTAL == D("9000") and P1_TRY_TOTAL == D("6250")
assert LO_1 == D("18000") and LO_2 == D("21750")
assert P3_CIT_BAL == 0 and P3_CIB_BAL == D("2539750") and P3_TRY_CIB_BAL == D("2552150")
assert BASE_BRIGHT == D("12500") and NET_BRIGHT == D("13250")
assert P4_CIB_BAL == D("2510450") and P4_TRY_BAL == D("2495050")
assert P5_CA_BAL == 0 and P5_TRY_BAL_MAR31 == D("1175") and P5_TRY_BAL_APR1 == 0
assert P6_CIT_DR - P6_CIT_CR == P6_CIT_BAL == CIT_31
assert CIB_OPEN + P6_CIB_DR - P6_CIB_CR == P6_CIB_BAL
assert [p["publish_on"][:10] for p in PARTS] == ["2027-01-03", "2027-01-10", "2027-01-17", "2027-01-24",
                                                  "2027-01-31", "2027-02-07"]

from notes_2_10 import _spread  # noqa: E402  (moves the right answer around A to D, like the Study Notes)

for _p in PARTS:
    _p["quiz"] = _spread(_p["quiz"])

# the full RCDs (Parts 1-3) must agree with the cashbooks
assert P1_RCD[1]["collections"] == P1_TOTAL and P1_RCD[1]["balance"] == 0 and P1_RCD[1]["cash"] == D("4800")
assert P2_LO_RCD[1]["collections"] == LO_1 and P2_TRY_RCD[1]["collections"] == LO_2
assert P3_T_RCD[0][1]["balance"] == LO_1
assert P3_T_RCD[1][1]["balance"] == 0 and P3_TRY_RCD[1]["balance"] == 0
