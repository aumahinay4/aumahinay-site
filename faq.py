"""Treasury FAQ (proposed 2026-12-03): short answers to common local treasury questions, at /faq/.

Each answer is short on purpose and links out to the study note, post, tool or glossary entry that explains
it in full, so the FAQ never repeats a whole topic. Each question has:
  q      the question, in the words people search with
  a      the short answer (two to four sentences)
  law    where the rule comes from (sections without a law name are from the Local Government Code, RA 7160)
  links  pages that explain it in full, best first; only the ones that are live today are shown
  terms  glossary terms to link (their "term" text in treasury_glossary.py)

Every fact here is taken from a Study Note, post or glossary entry that was already fact-checked, or from the
section of law it cites; nothing here may contradict them.
"""

FAQ_URL = "/faq/"
FAQ_CHECKED = "December 2026"

FAQ_INTRO = (
    "Quick answers to questions people ask about their local treasury: how the amilyar is computed, when "
    "taxes are due, what the cedula costs, and what happens to the money. Each answer is short and points "
    "to the study note or post that explains it in full, with the law it comes from."
)

FAQ_NOTE = (
    "These answers are simplified for learning. They are not legal advice or an official issuance. The rates "
    "in the law are ceilings; your local revenue code says what your local government actually charges, so "
    "check it or ask your treasury office."
)

NOTE = "/study-notes/"

FAQ = [
    {
        "q": "How is real property tax (amilyar) computed?",
        "a": "In three steps. The market value of the property is multiplied by the assessment level for its "
             "class, which gives the assessed value. The basic tax is up to 1% of the assessed value for property "
             "in a province, or up to 2% in a city or a Metro Manila municipality. The Special Education Fund "
             "adds another 1% on top. For example, a lot with an assessed value of ₱100,000, in a province that "
             "charges 1%, pays ₱1,000 basic tax plus ₱1,000 SEF, or ₱2,000 a year.",
        "law": "Sections 199, 218, 233 and 235",
        "links": [NOTE + "real-property-tax-basics/", "/tools/rpt-calculator/", "/blog/how-to-use-the-rpt-calculator/"],
        "terms": ["Assessed value", "Assessment level", "Special Education Fund"],
    },
    {
        "q": "When is real property tax due, and is there a discount for paying early?",
        "a": "The basic tax and the SEF may be paid in four equal installments, due on or before March 31, "
             "June 30, September 30 and December 31. If they are paid in advance according to the schedule, the "
             "sanggunian may grant a discount of up to 20% of the annual tax. The exact discount is set in the "
             "local revenue code.",
        "law": "Sections 250 and 251",
        "links": [NOTE + "paying-real-property-tax/", "/tools/rpt-calculator/"],
        "terms": ["Local revenue code"],
    },
    {
        "q": "What happens if I pay my real property tax late?",
        "a": "An installment not paid on time earns interest of 2% a month on the unpaid amount, for no more "
             "than 36 months, so the interest can never go above 72%. If the tax stays unpaid, the treasurer "
             "posts a notice of delinquency, and may issue a warrant of levy, which is noted on the tax "
             "declaration and the title and can lead to a public auction of the property.",
        "law": "Sections 254 to 260",
        "links": [NOTE + "paying-real-property-tax/", "/blog/unpaid-amilyar-notice-to-auction/"],
        "terms": ["Warrant of levy", "Tax declaration"],
    },
    {
        "q": "How much is the cedula?",
        "a": "An individual pays a basic tax of ₱5, plus ₱1 for every ₱1,000 of income, and that additional tax "
             "can never be more than ₱5,000. A salary of ₱360,000 a year, for example, means ₱5 + ₱360 = ₱365. "
             "A corporation pays ₱500, plus ₱2 for every ₱5,000 of real property and of gross receipts, up to "
             "₱10,000 more. The tax is due by the last day of February; after that, interest of 24% a year applies.",
        "law": "Sections 157, 158 and 161",
        "links": [NOTE + "community-tax-cedula/", "/tools/cedula-calculator/", "/blog/the-cedula-explained/"],
        "terms": ["Community tax"],
    },
    {
        "q": "When must the local business tax be paid?",
        "a": "The business tax is computed on the gross sales or receipts of the year before. It is paid within "
             "the first 20 days of January, or within the first 20 days of each quarter for those paying by "
             "installment. If it is paid late, the sanggunian may impose a surcharge of up to 25%, plus interest "
             "of up to 2% a month on the tax and surcharge, for no more than 36 months.",
        "law": "Sections 143, 165, 167 and 168",
        "links": [NOTE + "business-tax-and-mayors-permit/", "/blog/january-rush-business-permit/"],
        "terms": ["Business tax", "Mayor's permit"],
    },
    {
        "q": "What is the difference between a tax and a fee?",
        "a": "A tax is imposed to raise revenue for public purposes, and it does not need to match any service. A "
             "fee is charged for the regulation or inspection of a business or activity, and a regulatory fee, "
             "such as the fees for a mayor's permit, must match the cost of regulating. That is why a business "
             "pays both the business tax and its permit fees. Either one can be imposed only by an ordinance "
             "passed after a public hearing.",
        "law": "Sections 131, 147, 186 and 187",
        "links": [NOTE + "fees-and-charges/", "/blog/fee-or-tax/"],
        "terms": ["Fee", "Ordinance"],
    },
    {
        "q": "Where does a local government's money come from?",
        "a": "Part of it is its own revenue: the taxes, fees and charges set in its local revenue code, such as "
             "real property tax, business tax and permit fees. It also gets a share of national taxes, the "
             "National Tax Allotment. Local governments as a group get 40%, divided 23% to provinces, 23% to "
             "cities, 34% to municipalities and 20% to barangays.",
        "law": "Sections 132, 284 and 285",
        "links": ["/blog/where-your-towns-money-comes-from/", NOTE + "sources-of-local-revenue/"],
        "terms": ["National Tax Allotment", "Local revenue code"],
    },
    {
        "q": "What receipt should I get when I pay at the treasury?",
        "a": "An official receipt, issued the moment your payment is received. General collections use "
             "Accountable Form No. 51. Real property tax uses Accountable Form No. 56, which shows the basic tax "
             "and the SEF separately. Official receipts carry serial numbers, and the collector answers for every "
             "one of them, so keep yours as proof of payment.",
        "law": "PD 1445, Section 68; Section 305; COA rules on accountable forms",
        "links": [NOTE + "collection-and-deposit/", NOTE + "accountable-forms-and-raaf/"],
        "terms": ["Official receipt", "Accountable form"],
    },
    {
        "q": "How soon must the treasury deposit what it collects?",
        "a": "Not later than the next banking day, in the government depository bank, and intact: exactly what "
             "was collected, with nothing taken out to pay expenses, give loans or cash personal checks. At the "
             "end of each day, the collector lists the receipts issued and the deposits made in the Report of "
             "Collections and Deposits.",
        "law": "PD 1445, Section 69; Sections 305 and 307",
        "links": [NOTE + "collection-and-deposit/", "/blog/deposits-cash-box-to-bank/"],
        "terms": ["Deposit intact", "Report of Collections and Deposits"],
    },
    {
        "q": "What is a local government's income class?",
        "a": "A class from first to fifth, based on the average annual regular income over three fiscal years, "
             "under the Automatic Income Classification Act (RA 11964). Only regular income counts; grants, loan "
             "proceeds and sales of assets are left out. The Department of Finance, through the BLGF, issues the "
             "schedule, and a general reclassification is made every three years. The class is used, among "
             "other things, for the salary rate of local personnel and the personal services limit.",
        "law": "RA 11964, Sections 3, 4 and 7",
        "links": ["/blog/local-government-income-class/"],
        "terms": [],
    },
    {
        "q": "Can the treasury tell me how much my neighbor owes?",
        "a": "No. A taxpayer's account is personal information protected by the Data Privacy Act of 2012, so "
             "account details should go only to the owner, or to someone with the owner's written authority and "
             "a valid ID. How the local government spends public money stays public. A notice of delinquency for "
             "unpaid real property tax is posted only because the Local Government Code requires it.",
        "law": "RA 10173 (Data Privacy Act of 2012); Section 254",
        "links": ["/blog/your-data-at-the-treasury-counter/"],
        "terms": [],
    },
]
