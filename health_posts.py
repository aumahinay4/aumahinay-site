"""Health Insurance for Filipinos: a Learn series (Butch 2026-12-02 PH: "go" on 5 parts, "include it to Learn").

Plan: 1 the Universal Health Care Act (who is covered, how PhilHealth is funded); 2 premiums for government
workers and how a local government deducts and remits them; 3 what PhilHealth pays for; 4 what local
governments do under UHC; 5 PhilHealth, HMO and GSIS compared. Informational only, no medical or money
advice (AdSense YMYL). Facts are checked against the law and PhilHealth issuances before each part is
approved; per Butch, posts show no Sources section and no "coming next" teaser.
Category key "health" is grouped under Learn by LEARN_SERIES in content.py. Newest first.
"""

HEALTH_POSTS = [
    {
        "title": "Health Insurance for Filipinos, Part 1: The Universal Health Care Act in Plain Words",
        "slug": "health-insurance-part-1-universal-health-care-act",
        "category": "health",
        "date": "December 10, 2026",
        "publish_on": "2026-12-10 21:00",
        "summary": "Every Filipino is already a PhilHealth member, whether or not they have ever paid a premium. "
                   "This part explains what the Universal Health Care Act says about who is covered, the two "
                   "kinds of members, and where the money comes from.",
        "body": [
            "A tricycle driver brings his mother to the provincial hospital. At the admitting desk, he is "
            "asked for her PhilHealth number. He has none. He has never paid a premium, and he assumes she "
            "is not covered. He starts counting what is in his wallet.",
            "Under the law, he is wrong. Since 2019, every "
            "Filipino citizen has been a member of the national health insurance program, whether or not "
            "they ever registered or paid.",
            "(The driver and the hospital are made up for teaching. This series explains how the system "
            "works. It is not medical, legal or financial advice. For your own case, ask PhilHealth or "
            "your health care provider.)",
            "This post opens a short series on health insurance in the Philippines: what the law promises, "
            "who pays for it, and what it means for workers and local governments. By the end of this post, "
            "you will know what the Universal Health Care Act changed, the two kinds of PhilHealth members, "
            "what “immediate eligibility” means, and where the program’s money comes from.",
            ("h", "One Law, Every Filipino"),
            "The Universal Health Care Act is Republic Act No. 11223, dated February 20, 2019. It opens "
            "with a clear policy: “It is the policy of the State to protect and promote the right to health "
            "of all Filipinos.”",
            "The key sentence for this post is Section 5:",
            ("quote", "Every Filipino citizen shall be automatically included into the NHIP, hereinafter "
                      "referred to as the Program."),
            "NHIP is the National Health Insurance Program, and PhilHealth (the Philippine Health Insurance "
            "Corporation) runs it. The word that matters is “automatically.” Coverage no longer depends on a "
            "form, a card or a first payment. Being a Filipino citizen is enough.",
            ("h", "Two Kinds of Members"),
            "Section 8 simplifies membership into just two types. Section 4 defines each one.",
            ("point", "Direct contributors", "People who have the capacity to pay premiums and are gainfully "
             "employed. The definition covers employees and their employers, self-earning people, "
             "professional practitioners, migrant workers and lifetime members, with their qualified "
             "dependents."),
            ("point", "Indirect contributors", "Everyone not included as a direct contributor, with their "
             "qualified dependents. Their premiums are paid by the national government."),
            "So the tricycle driver’s mother falls into one of these two groups. If no one pays a premium "
            "for her as a worker, she is an indirect contributor, and the government pays for her.",
            "A government worker, including every employee of a local government, is a direct contributor. "
            "The premium is shared with the employer and deducted from the payslip. How that deduction is "
            "computed and remitted is a topic of its own.",
            ("cta", "Read: How a Local Government Salary Is Computed: Grade, Step and Income Class",
             "/blog/local-government-salary-by-income-class/"),
            ("h", "What “Immediate Eligibility” Means"),
            "Section 9 is where the law speaks most directly to the person at the admitting desk.",
            ("point", "Benefits start right away", "“Every member shall be granted immediate eligibility for "
             "health benefit package under the Program.”"),
            ("point", "No ID required", "The PhilHealth ID is not required to avail of any health service."),
            ("point", "No co-payment in ward accommodation", "The law says no co-payment shall be charged "
             "for services rendered in basic or ward accommodation, subject to the rules PhilHealth sets."),
            ("point", "Unpaid premiums do not block benefits", "Section 9 states that “failure to pay "
             "premiums shall not prevent the enjoyment of any Program benefits.” Missed contributions are "
             "still owed and are collected with interest."),
            "That last point does not make premiums optional for direct contributors. It means that a patient is not turned away "
            "from benefits because of a gap in payments.",
            ("h", "What the Law Covers"),
            "Section 6 sets a wide scope. Every Filipino is granted access to preventive, promotive, "
            "curative, rehabilitative and palliative care, including medical, dental, mental and emergency "
            "services. What exactly is paid for, and how much, is decided through a process called health "
            "technology assessment, so the benefit packages are set by PhilHealth and the Department of "
            "Health, not by the law’s text alone.",
            "Section 6 also asks every Filipino to register with a public or private primary care provider "
            "of their choice. The idea is that a person has a regular first point of contact, a doctor or "
            "clinic that knows them and guides them to a hospital or specialist when needed.",
            ("h", "Two Kinds of Health Services, Two Ways to Pay"),
            "Section 7 splits health services into two groups and pays for each in a different way.",
            ("point", "Population-based services", "Services for whole communities, financed by the national "
             "government through the Department of Health and free at the point of service."),
            ("point", "Individual-based services", "Care for one patient at a time, financed primarily "
             "through prepayment, such as social health insurance (PhilHealth), private health insurance "
             "and health maintenance organizations (HMOs)."),
            "This is why PhilHealth and an HMO can both appear on the same hospital bill. They are two kinds "
            "of prepayment for the same individual care.",
            ("h", "Where the Money Comes From"),
            "A promise to cover everyone needs money behind it. Section 37 lists the sources.",
            ("point", "Sin taxes", "The incremental collections from the excise taxes on alcohol and "
             "tobacco under the Sin Tax Reform Law (Republic Act No. 10351)."),
            ("point", "PAGCOR", "Fifty percent of the national government’s share from the income of the "
             "Philippine Amusement and Gaming Corporation."),
            ("point", "PCSO", "Forty percent of the Charity Fund of the Philippine Charity Sweepstakes "
             "Office, net of documentary stamp tax payments."),
            ("point", "Members’ premiums", "The contributions of direct contributors."),
            ("point", "The national budget", "Yearly appropriations for the Department of Health and the "
             "national government’s subsidy to PhilHealth in the General Appropriations Act, which pays "
             "for the indirect contributors."),
            "Section 10 set the premium rate for direct contributors step by step, from 2.75 percent of "
            "monthly income in 2019 up to 5 percent in 2024 and 2025, between an income floor of ₱10,000 "
            "and a ceiling that rose to ₱100,000.",
            ("h", "Why This Matters to a Local Government"),
            "The Universal Health Care Act is a national law, but much of it happens in local governments. "
            "Section 6 names the Department of Health and the local government units as the ones who shall "
            "endeavor to provide the health care delivery system that connects patients to primary care. "
            "Every local government employee is also a direct contributor, and their premiums pass "
            "through the treasury every month.",
            "For anyone who works with public money, the law is a reminder that health insurance is part of "
            "public finance: money collected from taxes and premiums, pooled, and paid out for care.",
            ("cta", "Read: Cybersecurity Series, Part 5: Inside a Ransomware Attack",
             "/blog/cybersecurity-part-5-ransomware/"),
            ("cta", "Read: Inside the Local Treasury, Part 47: GSIS Contributions, Why the Remittance Comes Before Other Bills",
             "/blog/gsis-remittances/"),
            ("h", "A Short Exercise"),
            "Test what you learned with three questions. The answers are in the sections above.",
            ("point", "Question 1", "A 70-year-old farmer has never registered with PhilHealth. Is she a "
             "member? (Section 5)"),
            ("point", "Question 2", "A municipal employee and a jobless neighbor: which one is a direct "
             "contributor, and who pays the neighbor’s premium? (Sections 4 and 8)"),
            ("point", "Question 3", "Name two sources of PhilHealth’s money that are not premiums. "
             "(Section 37)"),
            "The tricycle driver did not need to count his money first. He needed to know that his mother "
            "was already a member.",
        ],
    },
]
