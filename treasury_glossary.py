"""Treasury Glossary (Butch 2026-12-02): plain-word meanings of Philippine local treasury terms, A to Z, at /glossary/.

Each term has:
  term     the word as a heading
  abbr     its short form, if people use one (shown beside the term)
  also     other names readers search for (shown as "Also called"); also linked in posts and notes
  means    what it is, in plain words (two or three sentences)
  law      where the rule comes from (the law, section or COA rule)
  more     pages that explain it in full, best first; the page shows the first one that is live today,
           so no link ever points to a scheduled post or note
  see      related terms on this page (their "term" text)

Every fact here is taken from a Study Note or post that was already fact-checked, or from the section of
law it cites; nothing here may contradict them. Sections without a law name are from the Local Government
Code (RA 7160). Posts and notes link a term the first time it appears on the page (link_terms in pages.py).
"""

GLOSSARY_URL = "/glossary/"
GLOSSARY_CHECKED = "December 2026"

TREASURY_INTRO = (
    "Treasury work comes with its own language: RCD, SEF, RAAF, assessed value, cedula. This page explains "
    "the words that come up again and again on this site, in plain words, with the law each one comes from. "
    "When a post or study note uses one of these words, its first mention links here."
)

TREASURY_NOTE = (
    "These meanings are simplified for learning. They are not legal advice or an official issuance. For the "
    "exact rule, read the law or circular cited, and your local revenue code."
)

NOTE = "/study-notes/"

TERMS = [
    {
        "term": "Accountable form", "abbr": "AF",
        "means": "A printed form that carries a serial number, such as an official receipt or a community tax "
                 "certificate. Even a blank one can be used to collect money, so the officer who holds it answers "
                 "for every piece, by serial number, until it is used, cancelled or returned.",
        "law": "COA rules on accountable forms; PD 1445, Section 73 on lost forms",
        "more": [NOTE + "accountable-forms-and-raaf/", "/blog/accountable-forms-blank-receipts/"],
        "see": ["Official receipt", "Report of Accountability for Accountable Forms"],
    },
    {
        "term": "Accountable officer",
        "means": "Any officer whose work lets or requires them to hold or keep public money, such as a treasurer, "
                 "cashier, collector or disbursing officer. They answer for that money and must be bonded. An "
                 "officer who signs or approves a payment can also be held accountable for it.",
        "law": "Sections 340 and 305; PD 1445, Section 101",
        "more": [NOTE + "accountability-bonds-cash-counts-shortages/", "/blog/cash-counts-and-shortages/"],
        "see": ["Fidelity bond", "Cash examination"],
    },
    {
        "term": "Ad valorem tax",
        "means": "A tax based on the value of the thing taxed. The real property tax is one: the higher the "
                 "assessed value of the property, the higher the tax.",
        "law": "Section 199",
        "more": [NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax", "Assessed value"],
    },
    {
        "term": "Amilyar",
        "means": "The everyday Filipino word for the real property tax on land and buildings.",
        "law": "Real property tax: Sections 197 to 283",
        "more": ["/blog/how-to-use-the-rpt-calculator/", NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax"],
        "link": False,  # linked through "real property tax" instead, so a post does not link both
    },
    {
        "term": "Appropriation",
        "means": "Permission, given by ordinance, to spend local funds for a stated purpose and amount. No money "
                 "may leave the treasury without one, and appropriated funds may be used only for their purpose. "
                 "The yearly budget is passed as the appropriation ordinance.",
        "law": "Sections 305, 306 and 336",
        "more": ["/blog/from-budget-to-check/", NOTE + "disbursements-vouchers-checks-cash-advances/"],
        "see": ["Disbursement voucher", "Ordinance"],
    },
    {
        "term": "Assessed value", "abbr": "AV", "also": ["taxable value"],
        "means": "The value the tax is computed on. It is the market value of the property multiplied by the "
                 "assessment level for its class. The real property tax and the SEF are each a percentage of the "
                 "assessed value.",
        "law": "Section 199",
        "more": [NOTE + "real-property-tax-basics/", "/blog/how-to-use-the-rpt-calculator/"],
        "see": ["Market value", "Assessment level", "Real property tax"],
    },
    {
        "term": "Assessment level",
        "means": "The percentage of the market value that is taxed, set by ordinance for each class of property. "
                 "The Code sets the highest levels; for example, residential land may be assessed at no more than "
                 "20% and commercial land at no more than 50%.",
        "law": "Section 218",
        "more": [NOTE + "real-property-tax-basics/"],
        "see": ["Assessed value", "Market value"],
    },
    {
        "term": "Assessor",
        "means": "The local official who values real property, classifies it by its actual use, and keeps the "
                 "list of taxable property. The assessor sets the value; the treasurer collects the tax.",
        "law": "Sections 201 to 204; RA 12001",
        "more": [NOTE + "schedule-of-market-values/", NOTE + "real-property-tax-basics/"],
        "see": ["Tax declaration", "Schedule of market values"],
    },
    {
        "term": "Basic real property tax", "also": ["basic tax"],
        "means": "The main yearly tax on land, buildings and machinery: up to 1% of assessed value in a province, "
                 "or up to 2% in a city or a Metro Manila municipality. The SEF is a separate 1% on top of it.",
        "law": "Section 233",
        "more": [NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax", "Special Education Fund"],
        "link": False,
    },
    {
        "term": "Bureau of Local Government Finance", "abbr": "BLGF",
        "means": "The office under the Department of Finance that guides and supervises local treasury and "
                 "assessment work. Among other things, it reviews each schedule of market values before the "
                 "Secretary of Finance certifies it.",
        "law": "RA 12001; Section 470 on the appointment of treasurers by the Secretary of Finance",
        "more": [NOTE + "schedule-of-market-values/"],
        "see": ["Local treasurer", "Schedule of market values"],
    },
    {
        "term": "Business tax",
        "means": "A yearly tax on doing business, levied by a municipality or city and based on the business's "
                 "gross sales or receipts in the year before. It is paid apart from the regulatory fees for the "
                 "mayor's permit.",
        "law": "Sections 143 and 151",
        "more": [NOTE + "business-tax-and-mayors-permit/", "/blog/january-rush-business-permit/"],
        "see": ["Mayor's permit", "Fee"],
    },
    {
        "term": "Cash advance", "abbr": "CA",
        "means": "Money given ahead of time to an officer for a specific, legal purpose, such as a payroll or "
                 "official travel. It must be liquidated, meaning accounted for with receipts, by a set deadline, "
                 "and no new advance is given until the last one is settled.",
        "law": "Section 339; PD 1445, Section 89; COA Circular No. 97-002",
        "more": [NOTE + "disbursements-vouchers-checks-cash-advances/", "/blog/cash-advances-explained/"],
        "see": ["Disbursing officer", "Petty cash fund"],
    },
    {
        "term": "Cash examination", "also": ["cash count"],
        "means": "A count of an accountable officer's cash and checks by a COA auditor, often without warning. "
                 "The count is compared with what the records say the officer should hold. A treasurer found "
                 "short is automatically suspended.",
        "law": "Section 348; COA Memorandum No. 2013-004",
        "more": [NOTE + "accountability-bonds-cash-counts-shortages/", "/blog/cash-counts-and-shortages/"],
        "see": ["Accountable officer", "Cashbook"],
    },
    {
        "term": "Cashbook",
        "means": "A book where every peso coming in and going out of an officer's care is written down, with a "
                 "running balance. There are separate cashbooks for cash in the treasury, cash in bank and cash "
                 "advances. It is updated and balanced every day.",
        "law": "Government Accounting Manual for LGUs, Volume II; COA Memorandum No. 2013-004",
        "more": [NOTE + "cashbooks-and-daily-records/"],
        "see": ["Cash Receipts Record", "Cash examination"],
    },
    {
        "term": "Cash Receipts Record", "abbr": "CRR",
        "means": "A collecting officer's daily record of collections and deposits. Each official receipt is "
                 "entered in it, and each deposit is taken out of the balance. Its total for the day matches the "
                 "Report of Collections and Deposits.",
        "law": "COA Memorandum No. 2013-004 (Revised Cash Examination Manual)",
        "more": [NOTE + "cashbooks-and-daily-records/"],
        "see": ["Cashbook", "Report of Collections and Deposits"],
    },
    {
        "term": "Check Disbursements Record", "abbr": "CkDR",
        "means": "The record of payments made by check. Each check issued is entered in it, and the same checks "
                 "appear in the Report of Checks Issued.",
        "law": "COA Memorandum No. 2013-004 (Revised Cash Examination Manual)",
        "more": [NOTE + "cashbooks-and-daily-records/"],
        "see": ["Cashbook", "Disbursement voucher"],
    },
    {
        "term": "Collecting officer",
        "means": "A treasury employee or deputy who receives payments and issues official receipts for them. "
                 "Every collecting officer must remit or deposit the full amount collected, intact.",
        "law": "Section 170; PD 1445, Sections 68 and 69",
        "more": [NOTE + "collection-and-deposit/"],
        "see": ["Official receipt", "Deposit intact"],
    },
    {
        "term": "Commission on Audit", "abbr": "COA",
        "means": "The independent constitutional body that audits the accounts of every government office, "
                 "including local governments. Its auditors may examine a treasurer's books and cash at any time, "
                 "and COA sets the forms and procedures for government accounting.",
        "law": "1987 Constitution, Article IX-D; PD 1445; Section 348",
        "more": ["/blog/when-coa-writes/", NOTE + "collection-and-deposit/"],
        "see": ["Audit observation memorandum", "Notice of disallowance"],
    },
    {
        "term": "Audit observation memorandum", "abbr": "AOM",
        "means": "A letter in which a COA auditor tells an office what they noticed during the audit and asks "
                 "for its side. It is the early warning: a full answer with documents can settle the matter "
                 "before it becomes a suspension or a disallowance.",
        "law": "COA Circular No. 2009-006 (Rules and Regulations on Settlement of Accounts)",
        "more": ["/blog/when-coa-writes/"],
        "see": ["Notice of disallowance", "Commission on Audit"],
    },
    {
        "term": "Notice of disallowance", "abbr": "ND",
        "means": "COA's decision that a payment, or part of it, was not allowed, so the persons held liable "
                 "must return the amount. A notice of suspension, which holds a payment until missing papers are "
                 "given, becomes a disallowance if it is not explained within 90 days. An appeal may be filed "
                 "within six months of receiving the decision.",
        "law": "PD 1445, Sections 48 and 82; COA 2009 Revised Rules of Procedure",
        "more": ["/blog/when-coa-writes/"],
        "see": ["Audit observation memorandum", "Commission on Audit"],
    },
    {
        "term": "Community tax", "abbr": "CTC", "also": ["cedula", "community tax certificate"],
        "means": "A small yearly tax levied by cities and municipalities, better known as the cedula. An "
                 "individual pays a basic ₱5 plus ₱1 for every ₱1,000 of income, up to ₱5,000 more. The paper you "
                 "get is the community tax certificate, or CTC.",
        "law": "Sections 156 to 164",
        "more": [NOTE + "community-tax-cedula/", "/blog/the-cedula-explained/"],
        "see": ["Accountable form"],
    },
    {
        "term": "Consolidated RAAF", "abbr": "CRAAF",
        "means": "One report that combines the RAAFs of all collectors, so the office can see every accountable "
                 "form in one place. It is submitted on or before the 5th day of the following month.",
        "law": "COA rules on accountable forms (Government Accounting Manual for LGUs)",
        "more": [NOTE + "accountable-forms-and-raaf/"],
        "see": ["Report of Accountability for Accountable Forms", "Accountable form"],
    },
    {
        "term": "Deposit intact",
        "means": "Remitting or depositing exactly what was collected, with nothing taken out: no expenses paid, "
                 "no loans, no cashing of personal checks. Collections go to the bank not later than the next "
                 "banking day.",
        "law": "PD 1445, Section 69; Sections 305 and 307",
        "more": [NOTE + "collection-and-deposit/", "/blog/deposits-cash-box-to-bank/"],
        "see": ["Collecting officer", "Report of Collections and Deposits"],
        "link": False,
    },
    {
        "term": "Disbursement voucher", "abbr": "DV",
        "means": "The form that asks for and supports a payment from local funds. Before money is paid out, the "
                 "budget officer certifies there is an appropriation, the accountant obligates it, the treasurer "
                 "certifies that funds are available, and the head of office certifies that the claim is valid.",
        "law": "Section 344",
        "more": [NOTE + "disbursements-vouchers-checks-cash-advances/", "/blog/from-budget-to-check/"],
        "see": ["Appropriation", "Check Disbursements Record"],
    },
    {
        "term": "Disbursing officer",
        "means": "An officer who holds a cash advance to pay for a payroll, travel or small expenses. Only "
                 "permanently appointed officials may be designated, and the advance may not be passed to another "
                 "officer.",
        "law": "COA Circular No. 97-002",
        "more": [NOTE + "disbursements-vouchers-checks-cash-advances/", "/blog/cash-advances-explained/"],
        "see": ["Cash advance", "Accountable officer"],
    },
    {
        "term": "Fee", "also": ["fees and charges"],
        "means": "An amount fixed by law or ordinance for regulating or inspecting a business or activity. A "
                 "regulatory fee must match the cost of the regulation. A charge is a payment such as a rent or a "
                 "service fee. Unlike a tax, both are tied to a service or permit.",
        "law": "Sections 131, 147 and 153",
        "more": [NOTE + "fees-and-charges/", "/blog/fee-or-tax/"],
        "see": ["Business tax", "Ordinance"],
        "link": False,
    },
    {
        "term": "Fidelity bond",
        "means": "A bond that protects the government, not the officer, against loss of public money in an "
                 "officer's care. Every officer who holds public funds must be bonded, through the Bureau of the "
                 "Treasury, for an amount based on their maximum accountability.",
        "law": "Section 305; PD 1445, Section 101; Treasury Circular No. 02-2019",
        "more": [NOTE + "accountability-bonds-cash-counts-shortages/"],
        "see": ["Accountable officer"],
    },
    {
        "term": "General Fund",
        "means": "The main fund of a local government, for all money the law has not set aside for a special "
                 "purpose. Most taxes, fees and charges go here.",
        "law": "Section 308",
        "more": [NOTE + "collection-and-deposit/", NOTE + "fees-and-charges/"],
        "see": ["Special Education Fund", "Trust fund"],
    },
    {
        "term": "Idle land tax",
        "means": "An extra tax of up to 5% of assessed value on land left unused: agricultural land over one "
                 "hectare with half uncultivated, or other land over 1,000 square meters with half unused.",
        "law": "Sections 236 and 237",
        "more": ["/blog/idle-land-tax/", NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax"],
    },
    {
        "term": "Local chief executive", "abbr": "LCE",
        "means": "The head of a local government: the governor of a province, the mayor of a city or "
                 "municipality, or the punong barangay. Among other duties, the local chief executive approves "
                 "vouchers for payment.",
        "law": "Section 344 on approving vouchers",
        "more": [NOTE + "disbursements-vouchers-checks-cash-advances/"],
        "see": ["Sanggunian", "Disbursement voucher"],
    },
    {
        "term": "Local revenue code", "also": ["revenue code"],
        "means": "The tax ordinance of a local government that sets its own taxes, fees and charges, within the "
                 "limits of the Code. The rates in the law are ceilings; the revenue code says what your local "
                 "government actually charges.",
        "law": "Sections 132, 186 and 187",
        "more": [NOTE + "sources-of-local-revenue/"],
        "see": ["Ordinance", "Sanggunian"],
    },
    {
        "term": "Local treasurer", "also": ["treasurer"],
        "means": "The head of the treasury office of a province, city or municipality. The treasurer collects "
                 "taxes, keeps custody of local funds, pays out money, and keeps the tax records. The Secretary of "
                 "Finance appoints the treasurer from at least three names recommended by the governor or mayor.",
        "law": "Section 470",
        "more": ["/blog/inside-the-treasurers-office/"],
        "see": ["Bureau of Local Government Finance"],
        "link": False,  # too common to link
    },
    {
        "term": "Malversation",
        "means": "The crime of a public officer who takes, misuses or lets another take public funds or property "
                 "in their care. Failing to produce public funds when an authorized officer asks for them is "
                 "taken as evidence that they were used for personal purposes.",
        "law": "Revised Penal Code, Article 217",
        "more": [NOTE + "accountability-bonds-cash-counts-shortages/"],
        "see": ["Cash examination", "Accountable officer"],
    },
    {
        "term": "Market value", "also": ["fair market value", "FMV"],
        "means": "The price a property would sell for between a willing buyer and a willing seller. For real "
                 "property tax, the assessor takes it from the schedule of market values, then multiplies it by "
                 "the assessment level.",
        "law": "Sections 199 and 201; RA 12001",
        "more": [NOTE + "real-property-tax-basics/", NOTE + "schedule-of-market-values/"],
        "see": ["Schedule of market values", "Assessed value"],
        "link": False,
    },
    {
        "term": "Mayor's permit", "also": ["business permit"],
        "means": "The permit a business needs to operate in a city or municipality, renewed every year. Its "
                 "regulatory fees must match the cost of regulating, inspecting and licensing the business. It "
                 "is applied for through the Business One Stop Shop.",
        "law": "Section 147; RA 11032",
        "more": [NOTE + "business-tax-and-mayors-permit/", "/blog/january-rush-business-permit/"],
        "see": ["Business tax", "Fee"],
    },
    {
        "term": "Motorized Tricycle Operator's Permit", "abbr": "MTOP",
        "means": "The franchise that lets a tricycle operate in a city or municipality. The sanggunian grants "
                 "and regulates it, and the local government collects the fees set by ordinance.",
        "law": "Sections 447 and 458",
        "more": ["/blog/tricycle-franchise-fees/"],
        "see": ["Sanggunian", "Fee"],
    },
    {
        "term": "National Tax Allotment", "abbr": "NTA", "also": ["Internal Revenue Allotment", "IRA"],
        "means": "The share of local governments in national taxes, 40% as a group. It was called the Internal "
                 "Revenue Allotment until the Supreme Court's Mandanas ruling widened its base to all national "
                 "taxes. It is divided 23% to provinces, 23% to cities, 34% to municipalities and 20% to "
                 "barangays.",
        "law": "Sections 284 and 285",
        "more": [NOTE + "sources-of-local-revenue/", "/blog/where-your-towns-money-comes-from/"],
        "see": ["General Fund"],
    },
    {
        "term": "Official receipt", "abbr": "OR",
        "means": "The receipt a collecting officer must issue the moment any payment is received. General "
                 "collections use Accountable Form No. 51; real property tax uses Accountable Form No. 56, which "
                 "shows the basic tax and the SEF separately.",
        "law": "PD 1445, Section 68; Section 305",
        "more": [NOTE + "collection-and-deposit/", NOTE + "accountable-forms-and-raaf/"],
        "see": ["Accountable form", "Collecting officer"],
    },
    {
        "term": "Ordinance",
        "means": "A local law passed by the sanggunian. A tax, fee or charge can be imposed only by an "
                 "ordinance passed after a public hearing.",
        "law": "Sections 132, 186 and 187",
        "more": [NOTE + "fees-and-charges/", NOTE + "sources-of-local-revenue/"],
        "see": ["Sanggunian", "Local revenue code"],
        "link": False,
    },
    {
        "term": "Paid under protest",
        "means": "A mark on the receipt when a taxpayer pays a real property tax they believe is wrong. The tax "
                 "must still be paid first; the written protest is then filed with the treasurer within 30 days, "
                 "and the amount protested is held in trust until it is decided.",
        "law": "Section 252",
        "more": [NOTE + "paying-real-property-tax/", "/blog/local-tax-refunds-and-credits/"],
        "see": ["Real property tax"],
    },
    {
        "term": "Petty cash fund",
        "means": "A small cash advance an office keeps for small, urgent purchases. A payment from it may not "
                 "exceed ₱15,000 per transaction, and splitting one purchase to stay under the cap is not "
                 "allowed.",
        "law": "COA Circular No. 97-002",
        "more": ["/blog/cash-advances-explained/", NOTE + "disbursements-vouchers-checks-cash-advances/"],
        "see": ["Cash advance"],
    },
    {
        "term": "Professional tax", "abbr": "PTR", "also": ["professional tax receipt"],
        "means": "A yearly tax of up to ₱300, levied by the province on each person practicing a profession that "
                 "needs a government examination. It is due on or before January 31. The official receipt for it "
                 "is the PTR, whose number licensed professionals write under their name.",
        "law": "Section 139",
        "more": ["/blog/professional-tax-receipt/", NOTE + "sources-of-local-revenue/"],
        "see": ["Official receipt"],
    },
    {
        "term": "Real property tax", "abbr": "RPT", "also": ["amilyar"],
        "means": "The yearly tax on land, buildings and machinery, computed on assessed value. It is levied by "
                 "provinces, cities and Metro Manila municipalities, and may be paid in four quarterly "
                 "installments. Late payment earns 2% interest a month, for no more than 36 months.",
        "law": "Sections 197 to 283; RA 12001",
        "more": [NOTE + "real-property-tax-basics/", "/blog/how-to-use-the-rpt-calculator/"],
        "see": ["Assessed value", "Special Education Fund", "Warrant of levy"],
    },
    {
        "term": "Report of Accountability for Accountable Forms", "abbr": "RAAF",
        "means": "A monthly report of the accountable forms in an officer's care. For each kind of form it shows "
                 "the beginning balance, the forms received, the forms issued and the ending balance, each with "
                 "serial numbers. Beginning plus received, minus issued, must equal ending.",
        "law": "COA rules on accountable forms (Government Accounting Manual for LGUs)",
        "more": [NOTE + "accountable-forms-and-raaf/"],
        "see": ["Consolidated RAAF", "Accountable form"],
    },
    {
        "term": "Report of Collections and Deposits", "abbr": "RCD",
        "means": "The collector's end-of-day report. It lists the official receipts issued, by serial number, "
                 "payor, nature of collection and amount; the deposits or remittances made; and the accountable "
                 "forms received, used and left.",
        "law": "COA rules for collections (Government Accounting Manual for LGUs); PD 1445, Section 69",
        "more": [NOTE + "collection-and-deposit/"],
        "see": ["Official receipt", "Cash Receipts Record", "Deposit intact"],
    },
    {
        "term": "Sanggunian",
        "means": "The local council that passes ordinances: the Sangguniang Panlalawigan of a province, the "
                 "Sangguniang Panlungsod of a city, or the Sangguniang Bayan of a municipality.",
        "law": "Sections 446, 457 and 467",
        "more": [NOTE + "sources-of-local-revenue/"],
        "see": ["Ordinance", "Local chief executive"],
        "link": False,
    },
    {
        "term": "Schedule of market values", "abbr": "SMV",
        "means": "A table of base values per unit, such as per square meter, for each kind of real property in a "
                 "local government. The assessor prepares it, the BLGF reviews it, and the Secretary of Finance "
                 "certifies it. It is updated every three years.",
        "law": "RA 12001",
        "more": [NOTE + "schedule-of-market-values/", NOTE + "real-property-tax-basics/"],
        "see": ["Market value", "Assessor"],
    },
    {
        "term": "Special Education Fund", "abbr": "SEF",
        "means": "An extra 1% tax on the assessed value of real property, collected together with the basic "
                 "tax and set aside for public schools. It is kept as a separate fund and goes to the local "
                 "school boards.",
        "law": "Sections 235, 272 and 309",
        "more": ["/blog/special-education-fund/", NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax", "General Fund"],
    },
    {
        "term": "Special levy",
        "means": "A charge on land that gains from a public works project, such as a road or drainage, funded "
                 "by the local government. It may not exceed 60% of the project cost and is paid over five to ten "
                 "years.",
        "law": "Sections 240 to 245",
        "more": [NOTE + "special-levy-on-benefited-land/", NOTE + "real-property-tax-basics/"],
        "see": ["Real property tax"],
    },
    {
        "term": "Statement of Assets, Liabilities and Net Worth", "abbr": "SALN",
        "means": "A sworn statement of what a government official or employee owns and owes. It is filed within "
                 "30 days after taking office, on or before April 30 every year, and within 30 days after leaving "
                 "the service.",
        "law": "RA 6713, Section 8",
        "more": [NOTE + "ethics-at-the-collection-window/"],
        "see": [],
    },
    {
        "term": "Tax declaration", "abbr": "TD",
        "means": "The assessor's record of a property, made from the owner's sworn declaration. It describes the "
                 "property and shows its classification, market value and assessed value, which the tax is "
                 "computed on. A buyer or an owner who builds files one within 60 days.",
        "law": "Sections 202 to 204",
        "more": [NOTE + "real-property-tax-basics/"],
        "see": ["Assessor", "Assessed value"],
    },
    {
        "term": "Trust fund",
        "means": "Money a local government holds for a specific purpose, such as a guaranty deposit. It may be "
                 "used only for that purpose and is kept apart from the General Fund.",
        "law": "Sections 305 and 309",
        "more": [NOTE + "fees-and-charges/", NOTE + "collection-and-deposit/"],
        "see": ["General Fund", "Special Education Fund"],
        "link": False,
    },
    {
        "term": "Warrant of levy",
        "means": "The treasurer's order to levy on, or take, a property for unpaid real property tax. It works like a court "
                 "order of execution, is noted on the tax declaration and the title, and can lead to a public "
                 "auction.",
        "law": "Sections 256 to 260",
        "more": ["/blog/unpaid-amilyar-notice-to-auction/", NOTE + "paying-real-property-tax/"],
        "see": ["Real property tax"],
    },
    {
        "term": "Withholding tax", "also": ["expanded withholding tax", "EWT"],
        "means": "A national tax the local government deducts when it pays a supplier or an employee, and sends "
                 "to the BIR. For example, 1% of the price before VAT on goods and 2% on services, for purchases "
                 "over ₱10,000. The payee gets BIR Form 2307 or 2316 as proof.",
        "law": "National Internal Revenue Code, Sections 57 and 58; Revenue Regulations No. 2-98, as amended",
        "more": [NOTE + "taxes-withheld-for-the-bir/"],
        "see": [],
        "link": False,
    },
]

TERMS.sort(key=lambda g: g["term"].lower())


def term_id(g):
    return "".join(c if c.isalnum() else "-" for c in g["term"].lower()).strip("-").replace("--", "-")
