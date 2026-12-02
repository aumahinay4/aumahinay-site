"""Health & Benefits Series: a 3-part Learn series written by Butch (Drive doc "Master Claude Integration & Site
Audit", Part 3, Nov 29 2026). Butch 2026-12-02 PH: "include it to Learn".

His prose is kept; only claims that could not be verified were removed or corrected, and out-of-date names were
updated (Konsulta is now PhilHealth YAKAP, 2025). Checked against RA 11223 and its IRR, PhilHealth Advisory
PA2025-0002 and Circular 2017-0017 (No Balance Billing), the PhilHealth YAKAP release (July 25, 2025), RA 8291,
the SSS sickness benefit page and the ECC Employers' Guide and FAQ. Informational only (AdSense YMYL).
Category key "health" is grouped under Learn by LEARN_SERIES in content.py. Newest first.
"""

HEALTH_POSTS = [
    {
        "title": "Health & Benefits Series, Part 3: Beyond PhilHealth, How GSIS, SSS and Employees’ Compensation "
                 "Benefits Protect Filipino Workers",
        "slug": "health-benefits-part-3-gsis-sss-employees-compensation",
        "category": "health",
        "date": "December 24, 2026",
        "publish_on": "2026-12-24 21:00",
        "summary": "PhilHealth helps pay the hospital bill, but what replaces your income when a severe illness or "
                   "workplace accident forces you to miss weeks of work? This guide explains how GSIS, SSS and the "
                   "Employees’ Compensation Program provide sickness, disability and work-related medical benefits "
                   "for public servants and private-sector workers.",
        "body": [
            "PhilHealth helps pay the hospital bill, but what replaces your daily income when a severe illness or "
            "workplace accident forces you to miss weeks of work? This guide explains how GSIS, SSS and the "
            "Employees’ Compensation Program (ECP) provide separate sickness allowances, disability benefits and "
            "work-related medical benefits for both public servants and private-sector workers.",
            "(This series explains how the system works. It is not legal, medical or financial advice. For your "
            "own case, ask GSIS, SSS, the Employees’ Compensation Commission or your HR office.)",
            ("h", "1. Two Different Problems: Hospital Bills vs. Lost Paychecks"),
            "When a worker is hospitalized or recovering from surgery, a household faces two separate financial "
            "pressures at the same time: the medical and hospital bill, handled by PhilHealth and an HMO, and the "
            "pause in regular wages once paid sick leave credits run out, or when an injury happens on the job. "
            "In the Philippines, GSIS, SSS and the Employees’ Compensation Commission (ECC) exist to cushion that "
            "second problem.",
            ("h", "2. Protection for Government and Local Government Employees (GSIS and ECP)"),
            "Regular municipal, city, provincial and national government employees are covered under Republic "
            "Act No. 8291 (the Government Service Insurance System Act of 1997) and Presidential Decree No. 626 "
            "(Employees’ Compensation and State Insurance Fund).",
            ("point", "Earned sick leave credits first", "Government employees earn 1.25 days of sick leave per "
             "month (15 days per year), which can be accumulated without limit and used with full pay during "
             "illness."),
            ("point", "GSIS disability benefits (RA 8291)", "GSIS pays for permanent total disability, permanent "
             "partial disability and temporary total disability. For temporary total disability, Section 18 pays "
             "75 percent of the member’s current daily compensation, for up to 120 days in a calendar year, only "
             "after the member has used up all sick leave credits. Permanent disability benefits are a monthly "
             "income benefit or a cash payment, depending on the kind of disability and the member’s "
             "contributions."),
            ("point", "Employees’ Compensation for the public sector (PD 626)", "Funded by a ₱100 monthly "
             "contribution per employee, paid by the local government or agency, with nothing deducted from the "
             "employee’s salary. When a sickness, injury or death is work-connected, the employee may receive a "
             "daily income benefit for temporary total disability, medical services (including reimbursement of "
             "medicines, limited to ward services in hospitals accredited by the Department of Health) and "
             "rehabilitation services."),
            "An accident while going to or coming from work can count as work-connected under the ECP, provided "
            "the trip was a continuing act, the employee was not diverted by another activity, and did not leave "
            "the usual route.",
            ("h", "3. Protection for Private-Sector and Self-Employed Workers (SSS and ECP)"),
            "Private employees, kasambahays and voluntary or self-employed contributors are covered under "
            "Republic Act No. 11199 (the Social Security Act of 2018) and PD 626.",
            ("point", "SSS sickness benefit (daily cash allowance)", "Available to members who have paid at least "
             "three monthly contributions within the 12-month period immediately before the semester of sickness "
             "and are confined for at least four days, in a hospital or at home. It pays 90 percent of the "
             "member’s average daily salary credit, for up to 120 days in a calendar year, and not more than 240 "
             "days for the same illness. An employed member must first use up all current company sick leave "
             "with pay."),
            ("point", "SSS disability, maternity and other benefits", "Separate lump-sum or monthly pension "
             "benefits apply for partial or total disability, alongside the 105-Day Expanded Maternity Leave Law "
             "(RA 11210)."),
            ("point", "Employees’ Compensation through SSS", "Funded solely by the employer: ₱10 a month for "
             "monthly compensation below ₱14,750, and ₱30 a month from ₱14,750 up. It provides a daily income "
             "benefit, medical services and, for permanent disability, a carer’s allowance, for work-related "
             "injuries or occupational diseases."),
            ("h", "4. Quick Comparison: Public Sector (GSIS) vs. Private Sector (SSS)"),
            ("table", ["Benefit feature", "Government / local government employee (GSIS + ECC)",
                       "Private / self-employed worker (SSS + ECC)"], [
                ["Governing laws", "RA 8291 and PD 626", "RA 11199 and PD 626"],
                ["Primary short-term sick pay", "Paid sick leave credits (15 days a year)",
                 "Company sick leave first, then the SSS sickness benefit (90% of average daily salary credit, "
                 "at least 4 days of confinement)"],
                ["Work-related injury or illness", "EC benefits through GSIS (100% employer-funded)",
                 "EC benefits through SSS (100% employer-funded)"],
                ["Can it be claimed alongside PhilHealth?",
                 "Yes. PhilHealth pays toward the hospital bill; GSIS and EC pay income, disability and medical "
                 "benefits",
                 "Yes. PhilHealth pays toward the hospital bill; SSS and EC pay daily cash allowance and "
                 "disability benefits"],
            ]),
            ("h", "5. Practical Filing Checklist When Illness or Workplace Injury Occurs"),
            ("point", "Notify your HR or supervisor promptly", "For the SSS sickness benefit with home "
             "confinement, an employed member must notify the employer within five calendar days after the "
             "start of confinement. No notice is needed for hospital confinement. For work-related accidents, "
             "make sure the incident is recorded right away in the office logbook or incident report for the EC "
             "claim."),
            ("point", "Keep official receipts and medical abstracts", "Request certified true copies of the "
             "hospital discharge summary, medical certificate and official receipts for medicines and "
             "diagnostic tests paid out of pocket."),
            ("point", "Keep your online accounts active", "Keep your My.SSS or GSIS Touch account active, with a "
             "registered bank account for disbursement, so approved cash benefits can be credited "
             "electronically."),
            "Official sources: Republic Act No. 8291 (Secs. 15 to 18), Republic Act No. 11199, Presidential "
            "Decree No. 626, and the Employees’ Compensation Commission’s Employers’ Guide and FAQ. Last checked: "
            "December 2026.",
            ("cta", "Read: Health & Benefits Series, Part 1: PhilHealth Contributions and Hospital Benefits",
             "/blog/health-benefits-part-1-philhealth-contributions/"),
            ("cta", "Read: Inside the Local Treasury, Part 47: GSIS Contributions, Why the Remittance Comes Before "
             "Other Bills", "/blog/gsis-remittances/"),
        ],
    },
    {
        "title": "Health & Benefits Series, Part 2: PhilHealth, HMO, or Health Insurance? How a Filipino Household "
                 "Can Layer Medical Protection",
        "slug": "health-benefits-part-2-philhealth-hmo-insurance",
        "category": "health",
        "date": "December 17, 2026",
        "publish_on": "2026-12-17 21:00",
        "summary": "PhilHealth, HMOs and critical illness insurance do different jobs. Understanding how they work "
                   "together helps a family see what each layer pays for, and what is left for the household.",
        "body": [
            "Some Filipino households rely only on PhilHealth and are surprised by large out-of-pocket hospital "
            "balances. Others buy overlapping insurance policies whose premiums strain the monthly budget. "
            "Understanding how PhilHealth, Health Maintenance Organizations (HMOs) and critical illness insurance "
            "work together helps a family see what each layer of protection does.",
            "(This series explains how the system works. It is not medical, legal or financial advice, and it "
            "does not recommend any plan or company. Before you buy a plan, read its contract and ask the "
            "provider.)",
            ("h", "1. Why Single-Layer Protection Can Fall Short"),
            "In Part 1 of this series, we looked at how PhilHealth deducts fixed All Case Rates from an accredited "
            "hospital bill. That base is essential. Under PhilHealth’s No Balance Billing policy, indigent, "
            "sponsored, kasambahay, senior citizen and lifetime members admitted to ward accommodation in "
            "accredited government hospitals pay nothing beyond what PhilHealth covers. Since 2025, the "
            "Department of Health has also applied a zero balance billing policy for PhilHealth members admitted "
            "to basic or ward accommodation in DOH hospitals.",
            "For patients admitted to private hospitals or private rooms, however, actual hospital charges and "
            "specialist fees can exceed PhilHealth’s fixed case rate. Without a second layer of protection, the "
            "remaining balance comes out of household savings, or pushes a family into high-interest emergency "
            "debt.",
            ("h", "2. The Three Layers of Philippine Health Care Financing"),
            ("point", "Layer 1: PhilHealth (the mandatory foundation)", "Pays the first layer of inpatient case "
             "rates, selected outpatient procedures and YAKAP primary care services."),
            ("point", "Layer 2: HMO (day-to-day and inpatient bills)", "Covers outpatient specialist "
             "consultations, laboratory tests, emergency room care, and inpatient room, board and doctor fees up "
             "to a yearly Maximum Benefit Limit (MBL), usually cashless through a Letter of Authorization (LOA). "
             "The rules for implementing the Universal Health Care Act say HMOs and private health insurers cover "
             "the amenities and other services that PhilHealth does not cover."),
            ("point", "Layer 3: Critical illness or medical cash insurance (income replacement)", "Pays a lump-sum "
             "cash benefit directly to you (for example, ₱500,000 or ₱1,000,000) upon diagnosis of a covered "
             "major illness, such as cancer, stroke, heart attack or kidney failure, which can help with lost "
             "salary during recovery, home nursing and household bills."),
            ("h", "3. Side by Side: The Right Tool for Each Risk"),
            ("table", ["Feature", "PhilHealth (UHC)", "HMO plan", "Critical illness insurance"], [
                ["Main purpose", "Basic hospital and primary care coverage set by law",
                 "Outpatient checkups, labs and inpatient hospital bills",
                 "Lump-sum cash to replace income during a major illness"],
                ["Who receives the payment?", "Paid directly to the accredited hospital or clinic",
                 "Paid directly to the accredited hospital or clinic (through an LOA)",
                 "Paid directly to the insured member in cash"],
                ["Place on the hospital bill", "Its benefit is applied to the bill",
                 "Covers what PhilHealth does not, up to the plan’s limit",
                 "A separate cash claim upon confirmed diagnosis"],
                ["Outpatient checkups and labs?", "Covered through accredited YAKAP providers",
                 "Yes (a core strength of HMO cards)", "No (diagnosis lump sum only)"],
                ["Cost", "Mandatory premium (5% of basic pay, shared by employer and employee)",
                 "Yearly fee that depends on age and plan limit",
                 "Premium based on age at entry and the term of the policy"],
            ]),
            ("h", "4. Questions a Household Can Ask, in Order"),
            ("point", "Is our PhilHealth record up to date, and do we have cash for emergencies?", "PhilHealth "
             "comes first because every Filipino is already covered. An emergency fund in an accessible savings "
             "account helps with medicines not covered by an LOA, deposits and emergency travel."),
            ("point", "What does our workplace HMO cover?", "If your employer provides an HMO card, learn its "
             "accredited hospital list and emergency rules before you need them. If you are self-employed or "
             "enrolling dependents, compare the coverage, limits and exclusions of standalone plans before "
             "committing to a premium."),
            ("point", "Do we need income protection, and can we afford it?", "If you are the main breadwinner, "
             "compare what a critical illness policy pays with what it costs, and check that the premium fits "
             "the monthly budget over the whole term."),
            "Official sources: Republic Act No. 11223 (Universal Health Care Act of 2019) and its Implementing "
            "Rules and Regulations, and PhilHealth Circular No. 2017-0017 on the No Balance Billing policy. Last "
            "checked: December 2026.",
            ("cta", "Read: Health & Benefits Series, Part 1: PhilHealth Contributions and Hospital Benefits",
             "/blog/health-benefits-part-1-philhealth-contributions/"),
        ],
    },
    {
        "title": "Health & Benefits Series, Part 1: PhilHealth Contributions and Hospital Benefits, a "
                 "Plain-Language Guide for Filipino Employees and Families",
        "slug": "health-benefits-part-1-philhealth-contributions",
        "category": "health",
        "date": "December 10, 2026",
        "publish_on": "2026-12-10 21:00",
        "summary": "How monthly PhilHealth contributions are computed under the Universal Health Care Act, how All "
                   "Case Rates and YAKAP reduce out-of-pocket costs, and what documents to prepare before "
                   "discharge.",
        "body": [
            "Every payslip in a government office or private company carries a PhilHealth deduction, yet some "
            "members only find out how the system works when a family member is already sitting in a hospital "
            "admitting room. This guide explains how monthly contributions are computed under the Universal "
            "Health Care Act, how All Case Rates and YAKAP reduce out-of-pocket costs, and what documents to "
            "prepare before discharge.",
            "(This series explains how the system works. It is not medical, legal or financial advice. For your "
            "own case, ask PhilHealth or your health care provider.)",
            ("h", "1. Why Understanding PhilHealth Before an Emergency Matters"),
            "In local government and office administration, we see the same pattern every month: employees "
            "dutifully pay their deductions on payday, but rarely check their Member Data Record (MDR) or list "
            "of qualified dependents until an emergency happens.",
            "Under the Universal Health Care (UHC) Act (Republic Act No. 11223), every Filipino citizen is "
            "automatically included in the National Health Insurance Program. Still, knowing how much is "
            "deducted, what benefits apply at the hospital billing window, and which records must be updated in "
            "advance can save a family money and hours of stress when medical care is needed.",
            ("h", "2. How Monthly PhilHealth Contributions Are Computed"),
            "Under the UHC Act schedule, implemented through PhilHealth Circular No. 2020-0005 and later "
            "PhilHealth advisories, the premium rate for direct contributors is 5.0 percent of the monthly basic "
            "salary, with an income floor of ₱10,000.00 and an income ceiling of ₱100,000.00.",
            "For employed members, including regular local government personnel, national government employees "
            "and private-sector workers, that 5.0 percent premium is shared equally by the employee (2.5 "
            "percent) and the employer (2.5 percent). Self-earning individuals, professionals and voluntary "
            "members pay the full 5.0 percent based on their declared monthly income.",
            ("table", ["Monthly basic salary", "Total premium (5%)", "Employee (2.5%)", "Employer (2.5%)"], [
                ["₱10,000 (floor)", "₱500", "₱250", "₱250"],
                ["₱15,000", "₱750", "₱375", "₱375"],
                ["₱25,000", "₱1,250", "₱625", "₱625"],
                ["₱40,000", "₱2,000", "₱1,000", "₱1,000"],
                ["₱100,000 and up (ceiling)", "₱5,000", "₱2,500", "₱2,500"],
            ]),
            "A voluntary or self-earning member with the same monthly income pays the whole amount in the "
            "Total premium column.",
            "Only the monthly basic salary is used. PhilHealth defines it as the fixed basic rate, without sales "
            "commission, overtime pay, allowances, thirteenth month pay, bonuses or other gratuity payments, so "
            "allowances such as PERA, RATA and the clothing allowance are not counted.",
            ("h", "3. Direct vs. Indirect Contributors"),
            "The UHC Act divides members into two groups so that lack of cash does not block access to basic "
            "health coverage.",
            ("point", "Direct contributors", "Employees with formal employer-employee relationships, kasambahays, "
             "self-earning individuals, practicing professionals and overseas Filipino workers (OFWs), who pay "
             "premiums from their earnings."),
            ("point", "Indirect contributors", "Indigents identified by the DSWD, 4Ps beneficiaries, senior "
             "citizens (Republic Act No. 10645), persons with disability (Republic Act No. 11228), Sangguniang "
             "Kabataan officials and others without the capacity to pay, whose premiums are subsidized by the "
             "national government."),
            "Even if a direct contributor has missed recent monthly payments because of a job change or financial "
            "hardship, Section 9 of RA 11223 grants immediate eligibility for benefits, though unpaid premiums "
            "remain collectible, with interest, under PhilHealth rules.",
            ("h", "4. How PhilHealth Pays Hospital Bills: All Case Rates, Z Benefits and YAKAP"),
            "PhilHealth does not reimburse a random percentage of whatever a hospital charges. It uses three "
            "structured payment mechanisms.",
            ("point", "All Case Rates (inpatient and day surgeries)", "Every covered illness or procedure has a "
             "fixed peso benefit, split into hospital facility charges and professional fees. When you are "
             "discharged from a PhilHealth-accredited hospital, that fixed case rate is deducted from your total "
             "bill. PhilHealth is preparing hospitals for a move from All Case Rates to Diagnosis-Related Groups "
             "(DRG), with pilot hospitals testing it in 2026."),
            ("point", "Z Benefits (catastrophic illnesses)", "High-cost conditions that need prolonged care, such "
             "as early-stage breast cancer, cervical cancer, leukemia in children, kidney transplantation and "
             "coronary artery bypass surgery, have dedicated benefit packages at contracted hospitals."),
            ("point", "PhilHealth YAKAP (outpatient primary care, formerly Konsulta)", "In July 2025, PhilHealth "
             "launched YAKAP (Yaman ng Kalusugan Program) as the expanded version of Konsulta. It covers check-ups, "
             "basic laboratory tests and medicines from the PhilHealth-accredited primary care clinic, public or "
             "private, that the member chooses."),
            ("h", "5. Hospital Billing Window Checklist (Prepare Before Discharge)"),
            ("point", "Updated Member Data Record (MDR)", "Get your latest MDR through the PhilHealth Member Portal "
             "and confirm that your name, birth date and employer details match your valid IDs."),
            ("point", "Declared qualified dependents", "Make sure your legitimate spouse who is not a member, your "
             "children below 21 years old who are unmarried and unemployed, and your parents aged 60 and above "
             "who are not members themselves are listed on your MDR."),
            ("point", "PhilHealth Claim Form 1 (CF1)", "For employed members, ask your HR or administrative "
             "officer to sign the employer’s certification on CF1 promptly upon hospital admission."),
            ("point", "Valid government-issued ID", "Present a clear copy of the member’s and the patient’s valid "
             "ID."),
            ("point", "Supporting civil registry documents, if needed", "Keep digital copies of your PSA marriage "
             "certificate or your child’s birth certificate ready in case a dependent is not yet on record."),
            "Official sources: Republic Act No. 11223 (Secs. 8, 9 and 10) and its Implementing Rules and "
            "Regulations, Republic Act No. 10645, Republic Act No. 11228, PhilHealth Circular No. 2020-0005, and "
            "PhilHealth Advisory No. 2025-0002. Last checked: December 2026.",
            ("cta", "Read: How a Local Government Salary Is Computed: Grade, Step and Income Class",
             "/blog/local-government-salary-by-income-class/"),
            ("cta", "Read: Cybersecurity Series, Part 5: Inside a Ransomware Attack",
             "/blog/cybersecurity-part-5-ransomware/"),
        ],
    },
]
