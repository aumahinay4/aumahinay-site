"""The words on each page of the ALTOS demo (Butch 2026-12-04: "can we index all pages of this demo, like
/tools/altos-demo/collecting-officer/ and cover all its functions").

Every working page of the demo has its own address, built from ROLE_SLUGS and the "slug" below, and its own text
under the demo screen: what the screen is, how to try it with the demo's made-up records, and what ALTOS checks there.
The text is written fresh for these pages, so it does not repeat the ALTOS Demo Guide (/tools/altos-demo-guide/)
or the story of ALTOS under the sign-in screen.

Rules (project memory): ALTOS is only tested on the developer side, never claim it is used in actual treasury work;
never name a real LGU (the demo's LGU is "Sample Municipality"); say "local governments", not "towns"; no "coming
soon" or schedule lines; no Sources sections. Laws are cited only where the site already cites them.
The keys ("col", "issue", ...) are the ones static/altos-demo.js uses for its roles and screens.
"""

# role key -> (address part, name, colour of its page in the demo)
ROLE_SLUGS = {
    "col": ("collecting-officer", "Collecting Officer", "#2f80d8"),
    "lo": ("liquidating-officer", "Liquidating Officer", "#22a06b"),
    "do": ("disbursing-officer", "Disbursing Officer", "#bf4040"),
    "sys": ("system-administrator", "System Administrator", "#7d58d6"),
}

# Each page: role, page (the demo's screen key), slug ("" = the officer's Home), name (as in the demo menu),
# h1, description (search result text), lead, sections [(heading, [paragraphs])], steps (how to try it), more [(label, url)]
PAGES = [
    # ------------------------------------------------------------------ Collecting Officer
    dict(
        role="col", page="home", slug="", name="Home",
        h1="The Collecting Officer in ALTOS",
        description=("Try the Collecting Officer's page of the ALTOS demo: issue official receipts, close the day with an "
                     "RCD, render the RAAF and keep a cash book, with made-up data."),
        lead=("The Collecting Officer is the person at the treasury window. Every peso a taxpayer pays passes through "
              "this officer's hands first, so this is where the accountability of ALTOS begins."),
        sections=[
            ("What the Collecting Officer does", [
                "A collecting officer receives payments for taxes, fees and charges and gives an official receipt for each "
                "one. At the end of the day the officer lists every receipt on a report, hands the money to the "
                "Liquidating Officer, and once a month accounts for the receipt booklets as well as the cash.",
                "In the demo you work as Maria Santos, a made-up collecting officer of a made-up local government, Sample "
                "Municipality. Four of her receipts from this morning are already on the list, waiting to be reported.",
            ]),
            ("What you see on the Home page", [
                "The Home page opens with the duties of the role, written the way ALTOS shows them: issue official receipts "
                "from the series assigned to you, in serial order; view your own collections; prepare your own daily report "
                "per bank account and remit it. It also says what the role cannot do: see another collector's records or "
                "change the settings of the system.",
                "Below that is a short list called What needs attention today. It counts the receipts not yet in a report, "
                "reminds you when the monthly report on accountable forms is due, and links straight to the screen that "
                "settles each item. The list changes as you work, so it is a good place to come back to.",
            ]),
            ("Why the role is kept narrow", [
                "A collector who could also deposit the money, or edit another collector's receipts, could hide a shortage. "
                "ALTOS gives each officer only the menu their job needs. The Collecting Officer's menu covers the window "
                "and the officer's own reports, nothing more.",
            ]),
        ],
        steps=[
            "Open Issue Official Receipt and issue one receipt to any made-up payor.",
            "Open My RCD and close the day; your receipts are remitted to the Liquidating Officer.",
            "Open My RAAF and submit it, then look at My Cash Book to see the day's collections and remittance.",
        ],
    ),
    dict(
        role="col", page="issue", slug="issue-official-receipt", name="Issue Official Receipt",
        h1="Issue Official Receipt (AF 51 and AF 56)",
        description=("How an official receipt is issued in ALTOS: the general AF 51 and the real property tax AF 56, in "
                     "strict serial order, with the amount from the Revenue Code schedule. Try it with sample data."),
        lead=("This is the screen a collecting officer uses most. A taxpayer pays at the window, and the officer issues an "
              "official receipt for the exact amount, with the next number in the booklet."),
        sections=[
            ("Two receipts, two tabs", [
                "The screen has two tabs. AF 51 · General is for business taxes, permit fees, market rentals, "
                "certifications and other local charges. AF 56 · Real Property Tax is the receipt for amilyar: you choose "
                "the property by its PIN, and the tax due for each unpaid quarter is computed for you, with the basic tax "
                "and the Special Education Fund tax on separate lines.",
                "On the AF 51 tab, the Nature of Payment list comes from a sample Revenue Code schedule. Choosing a "
                "Mayor's Permit Fee fills in 500.00; choosing a business tax leaves the amount for you to type, because "
                "that tax depends on the business's gross sales. Use + Add a line when one person pays several items at "
                "once, as happens with a business permit renewal.",
            ]),
            ("What ALTOS checks here", [
                "The Next OR No. box cannot be typed over. Receipts are issued strictly in serial order, so a gap or a "
                "skipped number would show at once in the officer's reports. The Issue button stays grey until there is "
                "a payor's name and an amount above zero.",
                "Each line also carries its fund. Real property tax is split between the General Fund and the Special "
                "Education Fund the moment the receipt is issued, so the money is never mixed later when it is reported "
                "and deposited.",
            ]),
            ("After the receipt", [
                "Every receipt you issue goes to My Collections, where you can open it as a printed receipt stamped as a "
                "sample, and it waits there until you close the day in My RCD. The Activity Log of the System "
                "Administrator records it too, with the time and your name.",
            ]),
        ],
        steps=[
            "Stay on the AF 51 · General tab and type any name in Payor.",
            "Keep the Mayor's Permit Fee or pick another Nature of Payment, and add a line if you like.",
            "Tap Issue OR. The next number moves up by one and a green note confirms the receipt.",
            "Switch to AF 56 · Real Property Tax, pick a property and issue a receipt for its tax.",
        ],
        more=[("How to Use the RPT Calculator", "/blog/how-to-use-the-rpt-calculator/")],
    ),
    dict(
        role="col", page="rptcalc", slug="rpt-tax-calculator", name="RPT Tax Calculator",
        h1="RPT Tax Calculator: Real Property Tax Due by Quarter",
        description=("The ALTOS demo's real property tax calculator: pick a property by PIN, set the date of payment and "
                     "see each quarter's tax with the discount or the interest. Sample properties only."),
        lead=("Before an owner pays amilyar, the collecting officer has to tell them how much is due. This screen answers "
              "that question for any date, quarter by quarter."),
        sections=[
            ("Five sample properties", [
                "The demo holds five made-up properties, each with a PIN, a tax declaration, an owner, a barangay and an "
                "assessed value: residential and commercial land and buildings, and one agricultural lot. Some are up to "
                "date and some are behind, so you can see both a discount and interest at work.",
                "Take the first one, a residential lot with an assessed value of ₱120,000.00. The demo charges a basic "
                "tax of 1% and a Special Education Fund tax of 1% a year, so the year's tax is ₱2,400.00 and each quarter "
                "is ₱600.00.",
            ]),
            ("Discount, interest and the date of payment", [
                "Each quarter falls due on the last day of March, June, September or December. In the demo, a quarter "
                "paid on time earns a 10% discount when nothing earlier is unpaid, and a late quarter adds 2% for each "
                "month of delay, up to 36 months. Move the Date of payment forward or back and the table changes on the "
                "spot. Tick Include the rest of the year to see what paying the whole year now would cost.",
                "These are the demo's settings. In a real local government the basic rate, the discount and its "
                "conditions come from the Local Government Code and the local Revenue Code, so the screen always notes "
                "that its figures are samples.",
            ]),
            ("Why a calculator sits beside the receipt", [
                "An owner who is told the wrong amount either pays too little and falls into arrears, or pays too much and "
                "needs a refund. ALTOS uses the same computation for this calculator and for the AF 56 receipt, so the "
                "amount quoted at the window is the amount on the receipt.",
            ]),
        ],
        steps=[
            "Pick a property from the list; its tax declaration, assessed value and last quarter paid appear below.",
            "Change the Date of payment to a later month and watch the interest grow on the late quarters.",
            "Pick a property that is paid up and see the 10% discount on a quarter paid on time.",
        ],
        more=[("How to Use the RPT Calculator", "/blog/how-to-use-the-rpt-calculator/"),
              ("Paying real property tax", "/study-notes/paying-real-property-tax/")],
    ),
    dict(
        role="col", page="collections", slug="my-collections", name="My Collections",
        h1="My Collections: A Collector's Own Receipts",
        description=("My Collections in the ALTOS demo lists the collecting officer's own official receipts with time, "
                     "payor, amount and whether each is already in an RCD. Open any receipt as a sample printout."),
        lead=("My Collections is the collecting officer's own list of receipts for the day, with a running total. It is "
              "the screen to check before the money is counted and the day is closed."),
        sections=[
            ("What the list shows", [
                "Each row is one official receipt: its number, its form (AF 51 or AF 56), the time it was issued, the "
                "payor and the amount. The last column says whether the receipt is already in an RCD. A receipt marked "
                "Not yet still has to be reported, and the money for it is still in the collector's hands.",
                "Tap any OR number and the receipt opens above the list, laid out like the printed form, with the name "
                "of the local government, the nature of each collection and the collector's name. In the demo every "
                "receipt is stamped as a sample, not an official receipt.",
            ]),
            ("Only your own receipts", [
                "The list shows the receipts of the officer who is signed in, never those of another collector. The "
                "complete list of every officer's receipts belongs to the Collections Register, which the Liquidating "
                "Officer and the System Administrator can open. Keeping each collector to their own records is part of "
                "separating the hands that handle public money.",
            ]),
            ("A quick check before closing the day", [
                "The total at the bottom should match the cash in the collector's drawer. If it does not, this is the "
                "moment to find out why, before the report goes to the Liquidating Officer, who will count the money "
                "again and refuse a report that comes up short.",
            ]),
        ],
        steps=[
            "Look at the four sample receipts from this morning and their total.",
            "Tap OR No. 5670011 to see a real property tax receipt with its basic and SEF lines.",
            "Issue a new receipt, come back, and see it at the top marked Not yet.",
        ],
    ),
    dict(
        role="col", page="rcd", slug="my-rcd", name="My RCD",
        h1="My RCD: Closing the Day with the Report of Collections and Deposits",
        description=("Close a collecting officer's day in the ALTOS demo: My RCD builds the Report of Collections and "
                     "Deposits per bank account, with accountable forms and the summary, then remits it."),
        lead=("At the end of the day, a collector's receipts and cash become one report, the Report of Collections and "
              "Deposits (RCD). My RCD builds that report from the receipts not yet reported, so nothing is copied by hand."),
        sections=[
            ("One report for each bank account", [
                "The General Fund and the Special Education Fund are kept in separate bank accounts, so ALTOS prepares a "
                "separate RCD for each one. In the demo, Maria Santos issued a real property tax receipt this morning, "
                "which carries an SEF share. That is why her unreported receipts make two RCDs instead of one.",
            ]),
            ("Laid out like the printed form", [
                "Each RCD follows the layout of the printed form: the list of receipts by number and amount, then part "
                "C, the Accountability for Accountable Forms, which shows the receipt numbers the officer started with, "
                "used and still holds, and part D, the Summary of Collections and Remittances or Deposits. A certification "
                "by the collector and a verification by the Liquidating Officer close the form.",
                "Because the report is built from the receipts themselves, the totals cannot drift from the receipts, and "
                "the receipt numbers on part C follow on from the receipts actually issued.",
            ]),
            ("Remitting the money", [
                "Tapping Close the day and remit sends each RCD to the Liquidating Officer, marks its receipts as "
                "reported, and records the remittance in the Activity Log. From then on the report waits on the "
                "Liquidating Officer's Consolidated RCD screen, where the money is counted before it is deposited.",
                "The rules behind this step are strict: every collecting officer must remit or deposit the full amount "
                "collected, intact. The report shows exactly what that full amount is.",
            ]),
        ],
        steps=[
            "Read the note at the top: it says how many RCDs your unreported receipts make and their total.",
            "Scroll through each RCD and find parts C and D.",
            "Tap Close the day and remit, then open the Liquidating Officer's Consolidated RCD to see it arrive.",
        ],
        more=[("Collection and deposit", "/study-notes/collection-and-deposit/"),
              ("From the Cash Box to the Bank", "/blog/deposits-cash-box-to-bank/")],
    ),
    dict(
        role="col", page="raaf", slug="my-raaf", name="My RAAF",
        h1="My RAAF: The Monthly Report on Accountable Forms",
        description=("The RAAF in the ALTOS demo: a collecting officer's monthly Report of Accountability for "
                     "Accountable Forms (LTOM Annex 16), filled in from the receipts issued, due on the 5th."),
        lead=("A collector answers for blank receipts as well as cash. Once a month, the Report of Accountability for "
              "Accountable Forms (RAAF) shows every receipt number that passed through the officer's hands."),
        sections=[
            ("Four balances for each kind of receipt", [
                "The RAAF follows Annex 16 of the Local Treasury Operations Manual. For each form, it shows the beginning "
                "balance at the start of the month, the receipts received during the month, the receipts issued, and the "
                "ending balance still in the officer's custody, each with its quantity and its first and last serial "
                "number.",
                "The ending balance is not just a figure. It must match the booklets the officer can show if someone "
                "walks in and asks. A missing booklet is serious, because blank official receipts in the wrong hands "
                "can be used to collect money that never reaches the treasury.",
            ]),
            ("Filled in from the day's work", [
                "In the demo the RAAF is not typed. It is built from the receipts Maria Santos has issued, so if you issue "
                "another receipt and come back, the Issued column ends at the new number and the ending balance is one "
                "smaller. The form keeps its wide landscape layout, and on a phone you can pinch to zoom.",
            ]),
            ("Due on the 5th", [
                "The note at the top shows the month being reported and the due date: on or before the 5th of the "
                "following month. Once you tap Submit my RAAF, the report goes to the Liquidating Officer, who gathers "
                "every officer's RAAF into one consolidated report.",
            ]),
        ],
        steps=[
            "Read the due date in the blue note at the top.",
            "Find the Issued and Ending Balance columns for the AF 51 and the AF 56.",
            "Tap Submit my RAAF, then open RAAF & CRAAF as Liquidating Officer to see it received.",
        ],
        more=[("Accountable forms and the RAAF", "/study-notes/accountable-forms-and-raaf/")],
    ),
    dict(
        role="col", page="cashbook", slug="my-cash-book", name="My Cash Book",
        h1="My Cash Book: The Collecting Officer's Cashbook",
        description=("The collecting officer's cashbook (LTOM Form No. 1) in the ALTOS demo: collections per RCD as "
                     "debit, remittances as credit, and the balance of cash still on hand."),
        lead=("My Cash Book answers a simple question for the collector: how much public money is in my hands right "
              "now? It is the collecting officer's cashbook, LTOM Form No. 1."),
        sections=[
            ("Debit, credit and balance on hand", [
                "Each day's collections, taken from the officer's RCD, are written under Debit, because the officer "
                "becomes answerable for them. What the officer remits to the Liquidating Officer is written under Credit, "
                "because that answerability passes on. The Balance on Hand column is what is left: money the collector "
                "still holds and must be able to produce.",
                "On a normal day, a collector who closes the day and remits everything ends with a balance on hand of "
                "zero. A balance that stays above zero for days is a question an auditor will ask.",
            ]),
            ("Receipts not yet in an RCD", [
                "Receipts issued today but not yet reported do not enter this cashbook. The screen says so in a blue note, "
                "with the amount, and links to My RCD. They enter the book only once the day is closed, the same way a "
                "paper cashbook is written from the day's report and not from loose receipts.",
            ]),
            ("Two cashbooks, two officers", [
                "The Liquidating Officer keeps a cashbook of the same kind, LTOM Form No. 2, for the money received from "
                "all the collectors. A remittance that leaves this book as a credit should arrive in that one as a debit, "
                "so the two books check each other.",
            ]),
        ],
        steps=[
            "Look at the earlier days of the month: each has a debit and a matching credit.",
            "Read the blue note about today's receipts not yet in an RCD.",
            "Close the day in My RCD, come back, and see today's lines added.",
        ],
    ),
    # ------------------------------------------------------------------ Liquidating Officer
    dict(
        role="lo", page="home", slug="", name="Home",
        h1="The Liquidating Officer in ALTOS",
        description=("Try the Liquidating Officer's page of the ALTOS demo: receive the collectors' RCDs, count and "
                     "deposit the money, refuse a short remittance and keep the Cash Book, with made-up data."),
        lead=("The Liquidating Officer stands between the collectors and the bank. Every report and every peso from the "
              "windows comes to this officer to be checked, counted and deposited."),
        sections=[
            ("What the Liquidating Officer does", [
                "The Liquidating Officer receives the RCDs and the cash of all the collecting officers, consolidates the "
                "reports of the same bank account into one, and records the bank deposit. When a remittance is short or a "
                "report is wrong, this officer refuses it with the reason. Once a month the officer also gathers every "
                "collector's report on accountable forms into a consolidated one.",
                "In the demo you work as Ana Cruz. Two collectors, Jose Reyes and Luz Ramos, have already remitted their "
                "reports this morning. One of them is complete; the other is short.",
            ]),
            ("What you see on the Home page", [
                "The Home page lists the duties of the role and one thing it cannot do: manage users, receipt series or "
                "bank accounts, which belong to the System Administrator. What needs attention today shows each RCD "
                "waiting to be counted, and how many of the month's RAAFs have arrived, with a link to the screen for "
                "each.",
            ]),
            ("The check in the middle", [
                "The Liquidating Officer is the first person after the collector to see the money, which makes this role "
                "the treasury's first real check. A report accepted here becomes a deposit; a shortage refused here goes "
                "back to the collector on record. Nothing is quietly adjusted.",
            ]),
        ],
        steps=[
            "Open Refused Reports and refuse the RCD that is short by ₱50.00.",
            "Open Consolidated RCD, tick the remaining report, count the money and record the deposit.",
            "Open the Cash Book and find your deposit as the newest line.",
        ],
    ),
    dict(
        role="lo", page="crcd", slug="consolidated-rcd", name="Consolidated RCD",
        h1="Consolidated RCD: Counting the Money and Recording the Deposit",
        description=("The Consolidated RCD in the ALTOS demo: tick the collectors' RCDs for one bank account, count the "
                     "cash by denomination, and record the deposit only when it agrees to the centavo."),
        lead=("This is where the collections of many windows become one bank deposit. The Liquidating Officer counts "
              "the cash against the reports, and ALTOS will not record a deposit that does not agree."),
        sections=[
            ("One account at a time", [
                "The screen opens on the General Fund, with a tab for the Special Education Fund. Under each tab are the "
                "RCDs of that account that collectors have remitted and that are still waiting: the RCD number, the "
                "collector, how many receipts it covers, the amount and the time it was remitted. Tap View to open any "
                "RCD in full before accepting it.",
            ]),
            ("Counting by denomination", [
                "Tick the reports you have received, and their total appears. Then count the cash the way it is counted "
                "on a real table: how many ₱1,000 bills, how many ₱500 bills, and so on down to the ₱1 coin and the 25 "
                "centavos. The Counted figure adds up as you type. Fill in the money received does the counting for you "
                "with the cash the collectors actually handed over.",
                "If the count and the reports agree to the last centavo, a green note says so and the deposit button "
                "turns on. If they do not, a red note shows how much is short or over, and the button stays off. The "
                "way forward is to find the report with the difference and refuse it.",
            ]),
            ("The deposit and the Cash Book", [
                "Recording the deposit with its deposit slip number creates one consolidated RCD for all the ticked "
                "reports and writes the deposit into the Cash Book of that account, under Debit. It also appears under "
                "Consolidated today, where you can open it as a report with its deposit slip.",
            ]),
        ],
        steps=[
            "Tick both RCDs and tap Fill in the money received: the red note shows the ₱50.00 shortage.",
            "Refuse the short report in Refused Reports, then come back and tick the complete one.",
            "Fill in the money, check the green note, and tap Record the deposit.",
        ],
        more=[("Collection and deposit", "/study-notes/collection-and-deposit/"),
              ("From the Cash Box to the Bank", "/blog/deposits-cash-box-to-bank/")],
    ),
    dict(
        role="lo", page="refused", slug="refused-reports", name="Refused Reports",
        h1="Refused Reports: Sending Back a Short Remittance",
        description=("Refused Reports in the ALTOS demo: the Liquidating Officer refuses a short or wrong RCD with a "
                     "written reason, and the refusal stays on record. Try it with a sample ₱50 shortage."),
        lead=("When the money handed over is less than the report says, the Liquidating Officer has two bad options on "
              "paper: accept it quietly or fix the figure. ALTOS offers a third, on record."),
        sections=[
            ("The sample shortage", [
                "In the demo, the market collector Luz Ramos remitted an RCD of ₱3,250.00 for three receipts: two stall "
                "rentals and a garbage fee. The cash she handed over was ₱3,200.00. The screen picks her report first and "
                "fills in the reason for you: short by ₱50.00, with the money counted and the amount on the report.",
            ]),
            ("What refusing does", [
                "Refuse this report sends the RCD back to the collector to correct and settle. It leaves the list of "
                "reports waiting for deposit, so it cannot slip into a consolidated RCD by mistake. It appears under "
                "Refused today with the reason, the name of the officer who refused it and the time, and the Activity Log "
                "records the same.",
                "The report is not deleted and its figures are not changed. A shortage that is refused stays visible "
                "until it is settled, which protects the Liquidating Officer as much as the treasury.",
            ]),
            ("Not only for shortages", [
                "The same screen is used for any report that should not be accepted as it is: a wrong total, receipts "
                "that belong to another account, or a missing receipt number. The reason box is free text, because the "
                "officer must say exactly what is wrong.",
            ]),
        ],
        steps=[
            "Check that the selected report is RCD -042 of Luz Ramos and read the reason.",
            "Tap Refuse this report.",
            "See it under Refused today, then open the Activity Log as System Administrator to find the refusal.",
        ],
    ),
    dict(
        role="lo", page="craaf", slug="raaf-and-craaf", name="RAAF & CRAAF",
        h1="RAAF and CRAAF: Consolidating the Accountable Forms Reports",
        description=("RAAF & CRAAF in the ALTOS demo: the Liquidating Officer tracks every collector's RAAF and prepares "
                     "the Consolidated RAAF (LTOM Annex 17), certified by the Treasurer, due on the 5th."),
        lead=("Every month each accountable officer renders a RAAF, and the Liquidating Officer combines them into the "
              "Consolidated RAAF, or CRAAF. This screen shows who has submitted and builds the consolidated report."),
        sections=[
            ("Who has submitted", [
                "The first table lists the collecting officers and the status of each one's RAAF for the month: Submitted, "
                "with the date and time, or Not yet, with the due date, on or before the 5th of the following month. "
                "Tap View RAAF beside a submitted one to open the officer's own report on the same screen.",
                "In the demo none of the collectors has submitted yet. Sign in as Collecting Officer, submit Maria "
                "Santos's RAAF, and come back: the count goes up and her row turns green.",
            ]),
            ("The Consolidated RAAF", [
                "The CRAAF follows Annex 17 of the Local Treasury Operations Manual. It starts with the Treasurer's own "
                "stock of blank forms, then lists the forms in the hands of every accountable officer, with the "
                "beginning balance, receipts, issues and ending balance of each. It is prepared by the Liquidating Officer "
                "and certified correct by the Treasurer.",
                "Put together, the CRAAF shows where every serial number of every accountable form is at the end of the "
                "month: still in the vault, with an officer, or already issued.",
            ]),
            ("Why the deadline is on screen", [
                "A report that is due on the 5th is easy to forget in a busy office. ALTOS shows the deadline and the "
                "missing reports in one place, so the Liquidating Officer can follow up before the date rather than "
                "after it.",
            ]),
        ],
        steps=[
            "Read the RAAFs table: how many of the month's reports have arrived.",
            "Scroll to the CRAAF and find the Treasurer's stock and each officer's lines.",
            "Submit a RAAF as Collecting Officer and come back to see it counted.",
        ],
        more=[("Accountable forms and the RAAF", "/study-notes/accountable-forms-and-raaf/")],
    ),
    dict(
        role="lo", page="register", slug="collections-register", name="Collections Register",
        h1="Collections Register: Every Receipt of Every Collector",
        description=("The Collections Register in the ALTOS demo, Liquidating Officer view: all official receipts of all "
                     "collecting officers for the period, filterable by collector, to check RCDs against."),
        lead=("The Collections Register is the full list of official receipts issued in the period, by every collecting "
              "officer. For the Liquidating Officer, it is the record to check the remitted reports against."),
        sections=[
            ("What it lists", [
                "Each row is one receipt, with its number, form, collector and payor, and the amount split between the "
                "General Fund and the SEF, with its total. A filter at the top "
                "narrows the list to one collector, and the total at the bottom follows the filter. In the demo you will "
                "find the receipts of three made-up collectors: Maria Santos at the main window, Jose Reyes, and Luz "
                "Ramos at the public market.",
            ]),
            ("How the Liquidating Officer uses it", [
                "When an RCD arrives, the Liquidating Officer can filter the register by that collector and compare: are "
                "all the receipt numbers there, in sequence, and do the amounts add up to the report? A receipt that is in "
                "the register but missing from the report is a question to ask before the money is deposited.",
                "The register also shows receipts issued today that are not yet in any report. Those are still the "
                "collector's to remit, and they should appear on that collector's next RCD.",
            ]),
            ("One list, many readers", [
                "The register reads from the same receipts the collectors issued, so the Liquidating Officer, the System "
                "Administrator and the Treasurer all see the same figures. A collector cannot open it; each collector "
                "sees only their own receipts in My Collections.",
            ]),
        ],
        steps=[
            "Filter the register by Luz Ramos and add up her three receipts.",
            "Compare that total with her RCD in Consolidated RCD.",
            "Issue a receipt as Collecting Officer and find it here.",
        ],
    ),
    dict(
        role="lo", page="locash", slug="my-cash-book", name="My Cash Book",
        h1="My Cash Book: The Liquidating Officer's Cashbook per Fund",
        description=("The Liquidating Officer's cashbook (LTOM Form No. 2) in the ALTOS demo, per fund: collections "
                     "turned over as debit, bank deposits as credit, and the balance of cash on hand."),
        lead=("The Liquidating Officer holds the collectors' money between the window and the bank. This cashbook, LTOM "
              "Form No. 2, shows how much of it is still in the officer's custody, fund by fund."),
        sections=[
            ("Kept per fund", [
                "The book has a tab for the General Fund and one for the Special Education Fund, because each fund has "
                "its own bank account and its own deposits. Collections that the collecting officers turn over are "
                "written under Debit. What the Liquidating Officer deposits in the bank is written under Credit. The "
                "Balance on Hand is the cash not yet deposited.",
            ]),
            ("Following one day through the book", [
                "In the demo, the RCDs that Jose Reyes and Luz Ramos remitted this morning are already in this book as "
                "debits, so the balance on hand is up by their total. Record a deposit in Consolidated RCD and a credit "
                "for the same amount appears here, bringing the balance back down.",
                "If you refuse a report instead, it leaves this book, because refused money is not accepted into the "
                "Liquidating Officer's custody.",
            ]),
            ("Checking against the other books", [
                "Every debit here should match a credit in a collector's cashbook, and every credit should match a deposit "
                "in the Cash Book of the bank account. When the three books agree, the money has been followed from the "
                "window to the bank without a gap.",
            ]),
        ],
        steps=[
            "Switch between the General Fund and Special Education Fund tabs.",
            "Note today's debits and the balance on hand.",
            "Record a deposit in Consolidated RCD and come back to see the credit.",
        ],
    ),
    dict(
        role="lo", page="cashbook", slug="cash-book", name="Cash Book",
        h1="Cash Book: Cash in Bank, Where the Deposit Lands",
        description=("The Cash Book (Cash in Bank) in the ALTOS demo, Liquidating Officer view: each consolidated RCD "
                     "deposit is a debit, each check a credit, with the running balance per bank account."),
        lead=("For the Liquidating Officer, the Cash Book is where a day's work ends: the deposit just recorded appears "
              "as money in the bank."),
        sections=[
            ("Cash in Bank, one book per account", [
                "This Cash Book follows the money in the local government's bank accounts, with a tab for the General "
                "Fund and one for the Special Education Fund. Its columns are the date, the reference (a consolidated RCD "
                "and deposit slip, or a check number), the particulars, and Cash in Bank under Debit, Credit and Balance.",
                "The month opens with the balance brought forward. In the demo, the General Fund starts at "
                "₱2,450,000.00 and the Special Education Fund at ₱380,000.00, followed by a few earlier deposits and checks "
                "to sample suppliers.",
            ]),
            ("Your deposit, as the newest line", [
                "When you record a deposit in Consolidated RCD, ALTOS writes it here at once, under Debit, with the "
                "consolidated RCD number and the deposit slip as reference. Nobody types it a second time. The Balance "
                "column moves up by the amount, and the totals row at the bottom follows.",
            ]),
            ("What the Liquidating Officer checks here", [
                "The amount on the deposit line should be the same as the amount on the bank's validated deposit slip, "
                "and later on the bank statement. If the deposit you recorded does not appear here, or appears with "
                "another amount, something went wrong between the count and the bank.",
            ]),
        ],
        steps=[
            "Read the opening balance and the earlier lines of the General Fund.",
            "Record a deposit in Consolidated RCD.",
            "Come back and find it at the bottom, under Debit, with the new balance.",
        ],
    ),
    # ------------------------------------------------------------------ Disbursing Officer
    dict(
        role="do", page="home", slug="", name="Home",
        h1="The Disbursing Officer in ALTOS",
        description=("Try the Disbursing Officer's page of the ALTOS demo: prepare checks in serial order, refuse a "
                     "check above the bank balance, release checks to payees and read the Cash Book."),
        lead=("The Disbursing Officer is on the paying side of the treasury. Once a payment has been approved, this "
              "officer writes the check and hands it to the payee."),
        sections=[
            ("What the Disbursing Officer does", [
                "The Disbursing Officer prepares checks from the check booklets assigned to them, in serial order, "
                "releases each check to its payee, and keeps the Cash Book. Every check prepared in ALTOS goes into the "
                "Cash Book automatically, so the balance of the account is always up to date.",
                "In the demo you work as Ramon Garcia. Four checks to sample suppliers have already been released this "
                "month, and one, for the repair of the public market roof, is prepared and waiting for its payee.",
            ]),
            ("What you see on the Home page", [
                "The Home page lists the role's duties, and What needs attention today shows each check ready for release "
                "and the current balance of the General Fund in the Cash Book, with a link to prepare a new check.",
            ]),
            ("Separate from collections", [
                "The officer who pays is not the officer who collects or deposits. The Disbursing Officer's menu has no "
                "receipts and no deposits, only checks and the Cash Book. That separation is one of the oldest controls "
                "in public finance, and ALTOS builds it into the menus themselves.",
            ]),
        ],
        steps=[
            "Open Prepare Check and write a check to any made-up payee.",
            "Try an amount above the balance to see ALTOS refuse it.",
            "Open Check Issuance and release a prepared check.",
        ],
        more=[("Disbursements: vouchers, checks and cash advances", "/study-notes/disbursements-vouchers-checks-cash-advances/"),
              ("From Budget to Check", "/blog/from-budget-to-check/")],
    ),
    dict(
        role="do", page="prepare", slug="prepare-check", name="Prepare Check",
        h1="Prepare Check: Writing a Check from the Booklet",
        description=("Prepare Check in the ALTOS demo: choose the bank account, see the Cash Book balance, and write the "
                     "next check in serial order with its DV number. A check above the balance is refused."),
        lead=("Prepare Check is where an approved payment becomes a check. The screen shows the account's balance "
              "beside the form, because a check must never be written for money that is not there."),
        sections=[
            ("The form", [
                "Choose the bank account, General Fund or Special Education Fund, and its Cash Book balance appears "
                "beside it. The next check number comes from the booklet in serial order, and the number of the "
                "disbursement voucher (DV) that approves the payment is filled in as well. You type the payee, the "
                "particulars (what the payment is for) and the amount.",
            ]),
            ("What ALTOS checks here", [
                "Type an amount larger than the balance and ALTOS refuses to prepare the check, with a message that shows "
                "the balance. Leave out the payee or the particulars and it asks for them. The check number cannot be "
                "typed over, so checks, like receipts, are used strictly in sequence.",
                "When the check is prepared, a sample of it appears below the form with the amount in figures and in "
                "words, the payee and the DV number. It is marked as a sample from the demo, not a check.",
            ]),
            ("Straight into the Cash Book", [
                "A prepared check is written into the Cash Book of its account on the same day, under Credit, and the "
                "balance drops by the amount. That is why the next check you prepare shows a smaller balance. The check "
                "then waits in Check Issuance until the payee comes to receive it.",
            ]),
        ],
        steps=[
            "Keep the General Fund and note the Cash Book balance.",
            "Type a payee, particulars and an amount, then tap Prepare Check.",
            "Try again with an amount above the new balance and read the refusal.",
        ],
        more=[("Disbursements: vouchers, checks and cash advances", "/study-notes/disbursements-vouchers-checks-cash-advances/"),
              ("From Budget to Check", "/blog/from-budget-to-check/")],
    ),
    dict(
        role="do", page="checks", slug="check-issuance", name="Check Issuance",
        h1="Check Issuance: Releasing Checks to Payees",
        description=("Check Issuance in the ALTOS demo: every check with its number, account, payee, amount and status, "
                     "and a Release button for a prepared check when the payee receives it."),
        lead=("A check that has been prepared is still in the treasury. Check Issuance tracks each check until it is in "
              "the payee's hands."),
        sections=[
            ("The list of checks", [
                "Each row is one check: its number, date, bank account, payee and amount, and its status. Prepared means "
                "the check is written and recorded but not yet handed over. Released means the payee has received it.",
                "In the demo, the check to Sample Hardware for the repair of the public market roof is still Prepared. "
                "Any check you write on Prepare Check joins the list at the top.",
            ]),
            ("Releasing a check", [
                "When the payee comes to the window, the Disbursing Officer taps Release beside the check. Its status "
                "changes to Released, the check is recorded as received by its payee, and the Activity Log "
                "notes the release with the time.",
                "Nothing changes in the Cash Book at this moment, because the check already entered the Cash Book on the "
                "day it was prepared. The release records the handover, not a second payment.",
            ]),
            ("Why the status matters", [
                "Checks that stay Prepared for a long time are worth a question: was the payee told, or should the check "
                "be cancelled? A clear status for every check makes that question easy to ask, and the list makes it "
                "easy to match the treasury's records against the checks the bank has paid.",
            ]),
        ],
        steps=[
            "Find the check marked Prepared.",
            "Tap Release and see its status change.",
            "Prepare a new check, come back, and release it too.",
        ],
    ),
    dict(
        role="do", page="cashbook", slug="cash-book", name="Cash Book",
        h1="Cash Book: Reading the Balance Before Writing a Check",
        description=("The Cash Book in the ALTOS demo, Disbursing Officer view: every check prepared is a credit to Cash "
                     "in Bank, so the balance shows what the account can still pay."),
        lead=("For the Disbursing Officer, the Cash Book answers one question before every check: how much is left in "
              "this account?"),
        sections=[
            ("Checks under Credit", [
                "Every check prepared from an account is written in its Cash Book under Credit, with the check number as "
                "reference and the payee, purpose and DV number as particulars. The balance after each line is what the "
                "account can still pay. In the demo, the General Fund's earlier checks went to sample suppliers for office "
                "supplies, electricity, fuel and a roof repair.",
            ]),
            ("Deposits from the other side", [
                "The debits in the same book come from the Liquidating Officer's deposits of collections. The Disbursing "
                "Officer does not record them, but sees them, so the balance always reflects both sides of the treasury. "
                "Record a deposit as Liquidating Officer and the Disbursing Officer's balance goes up at once.",
            ]),
            ("One book, kept once", [
                "The Disbursing Officer, the Liquidating Officer and the System Administrator all read the same Cash Book. "
                "No one keeps a private copy that could drift from the others, and nothing in it is typed twice: deposits "
                "come from the consolidated RCD and credits come from the checks. When a check is refused because the "
                "balance is too low, the figure it was compared with is the one on this page.",
            ]),
        ],
        steps=[
            "Read the General Fund's balance at the bottom of the book.",
            "Prepare a check, come back, and find it under Credit.",
            "Switch to the Special Education Fund tab and compare its balance.",
        ],
    ),
    # ------------------------------------------------------------------ System Administrator
    dict(
        role="sys", page="home", slug="", name="Home",
        h1="The System Administrator in ALTOS",
        description=("Try the System Administrator's page of the ALTOS demo: monitor collections on a dashboard, read the "
                     "Collections Register and the Cash Book, and check every action in the sealed Activity Log."),
        lead=("The System Administrator sees the whole of ALTOS at once. On the web, this role watches over the work of "
              "every officer without doing that work itself."),
        sections=[
            ("What the System Administrator does", [
                "On the web, the System Administrator monitors all collections, reports, checks and disbursements, reads "
                "everything done in the system in the Activity Log, and follows the Cash Book. In ALTOS the same role also "
                "manages users, receipt series, check booklets, bank accounts and the settings of the system; the demo "
                "leaves those screens out and shows the monitoring side.",
                "In the demo you work as Leo Mercado, and the menu is grouped the way ALTOS groups it: Control & Security, "
                "Collections and Reporting.",
            ]),
            ("What you see on the Home page", [
                "What needs attention today gives the day's collections so far and the number of actions recorded in the "
                "log, with links to the dashboard and the Activity Log. Both numbers grow as you work in the other roles.",
            ]),
            ("Watching without handling the money", [
                "The administrator can see every receipt and every check but issues neither. Keeping the person who "
                "watches separate from the people who collect and pay is what makes the watching worth something.",
            ]),
        ],
        steps=[
            "Open the Collections Dashboard and read today's total.",
            "Open the Activity Log and find the actions of each officer this morning.",
            "Work in another role, then come back and see the log and the dashboard change.",
        ],
    ),
    dict(
        role="sys", page="dashboard", slug="collections-dashboard", name="Collections Dashboard",
        h1="Collections Dashboard: A Local Treasury's Collections at a Glance",
        description=("The Collections Dashboard in the ALTOS demo: collections today, this month and year to date, money "
                     "waiting for deposit, a chart by month, and today by source and by collector."),
        lead=("The Collections Dashboard sums up what the treasury has collected, from today back to January, on one "
              "screen. Every figure on it comes from the receipts themselves."),
        sections=[
            ("Four tiles", [
                "Across the top are four figures: collections today with the number of receipts, the month so far, the "
                "year to date, and the amount waiting for deposit, which is the total of RCDs remitted but not yet "
                "deposited by the Liquidating Officer. That last tile drops to zero as the day's money reaches the bank.",
            ]),
            ("By month, by source, by collector", [
                "A bar chart shows collections for each month of the year so far, with the amount written beside every "
                "bar, because a chart alone can hide a number and a written figure cannot. Below it, today's collections are broken "
                "down by source, such as business tax, permit fees, market rentals and real property tax, with the share "
                "of each, and by collecting officer.",
                "The months before today are sample figures for the made-up local government. Today's figures come from "
                "the receipts in the demo, including any you issue.",
            ]),
            ("Why it reads from the receipts", [
                "A dashboard fed from a separate spreadsheet can say one thing while the records say another. In ALTOS "
                "the dashboard is computed from the same official receipts the collectors issued, so a total on this "
                "screen can always be traced back to the receipts behind it.",
            ]),
        ],
        steps=[
            "Read today's total and the amount waiting for deposit.",
            "Issue a receipt as Collecting Officer and come back: today's total and its source go up.",
            "Record a deposit as Liquidating Officer and watch the waiting amount fall.",
        ],
    ),
    dict(
        role="sys", page="register", slug="collections-register", name="Collections Register",
        h1="Collections Register: Monitoring Every Window",
        description=("The Collections Register in the ALTOS demo, System Administrator view: every official receipt from "
                     "every window, filterable by collector, for monitoring and audit."),
        lead=("For the System Administrator, the Collections Register is the place to look when a figure on the "
              "dashboard needs explaining. It lists every official receipt behind the totals."),
        sections=[
            ("From total to receipt", [
                "The dashboard gives totals; the register gives the receipts that make them up. Filter by a collector "
                "and the list shows only that officer's receipts, with their sum at the bottom, which should match that "
                "collector's line in the dashboard's Today by Collecting Officer table.",
            ]),
            ("What to look for", [
                "A monitor reads the register for patterns rather than single entries: receipt numbers that skip, a "
                "collector whose receipts stop early in the day, or many receipts for round amounts. In the demo the "
                "receipts run in sequence for each collector, and you can follow them from the first payment of the "
                "morning at the public market to the latest one you issue yourself.",
            ]),
            ("Read only", [
                "The System Administrator can read the register but cannot issue, edit or cancel a receipt from it. A "
                "correction in ALTOS is made by the officer responsible and recorded as a correction, never by changing "
                "the original from the administrator's screen.",
            ]),
        ],
        steps=[
            "Filter the register by each collector in turn and note their totals.",
            "Compare the totals with the Collections Dashboard.",
            "Issue a receipt as Collecting Officer and find it here.",
        ],
    ),
    dict(
        role="sys", page="cashbook", slug="cash-book", name="Cash Book",
        h1="Cash Book: Following the Bank Balance as Administrator",
        description=("The Cash Book in the ALTOS demo, System Administrator view: deposits and checks of each bank "
                     "account with the running balance, read for reporting and monitoring."),
        lead=("The System Administrator follows the Cash Book under Reporting. It shows the treasury's two sides, money "
              "deposited and money paid out, meeting in one balance."),
        sections=[
            ("Both sides in one book", [
                "Each bank account has its own book: the General Fund and the Special Education Fund. Deposits recorded by "
                "the Liquidating Officer are the debits; checks prepared by the Disbursing Officer are the credits. The "
                "administrator records neither, but sees both, line by line, with the running balance after each.",
            ]),
            ("Reading it for reports", [
                "At month's end the Cash Book is the basis for reporting the cash position of each fund. Its last balance "
                "should agree with the bank statement after the usual reconciling items, such as checks issued but not "
                "yet paid by the bank. The totals row gives the month's deposits and checks at a glance.",
                "Because the book is built from consolidated RCDs and prepared checks, every line carries its reference, "
                "so it can be traced back: a deposit to the reports and receipts behind it, a check to its disbursement "
                "voucher.",
            ]),
            ("Changes as the day goes on", [
                "In the demo, the book changes the moment another role acts. Record a deposit or prepare a check in the "
                "other pages, come back here, and the new line is at the bottom with the balance updated.",
            ]),
        ],
        steps=[
            "Read the totals row of the General Fund.",
            "Switch to the Special Education Fund and compare the balances.",
            "Prepare a check as Disbursing Officer and see the credit appear here.",
        ],
    ),
    dict(
        role="sys", page="log", slug="activity-log", name="Activity Log",
        h1="Activity Log: Every Action, by Whom and When",
        description=("The Activity Log in the ALTOS demo: every sign-in, receipt, remittance, refusal, deposit and check, "
                     "with the time and the officer. In ALTOS the log is sealed and cannot be edited."),
        lead=("The Activity Log is the memory of ALTOS. Whatever any officer does, the log records it, with the time, the "
              "person and their role."),
        sections=[
            ("What it records", [
                "The log lists actions newest first: sign-ins, receipts issued with their numbers and amounts, RCDs "
                "remitted, reports refused, deposits recorded, RAAFs submitted, and checks prepared and released. In the "
                "demo it already holds this morning's work by the sample collectors, starting with the market collector's "
                "sign-in before eight.",
                "Everything you do in the demo is added as you go, under the name of the officer whose page you were "
                "using. Work through the guided tour and the log tells the whole day back to you.",
            ]),
            ("Sealed, not just saved", [
                "In ALTOS no one can change or delete an entry in the log, not even the System Administrator. Each entry "
                "is linked to the one before it, so an entry that was removed or altered would show as a break in the "
                "chain. A mistake in the records is fixed through a recorded correction, and that correction becomes one "
                "more line in the log.",
            ]),
            ("Why it matters to an auditor", [
                "Paper records show what was written; a sealed log also shows who did it and when. When a question comes "
                "up months later, such as who refused a report or who released a check, the answer is a line in the log "
                "instead of someone's memory.",
            ]),
        ],
        steps=[
            "Read the earliest entries at the bottom: the sample collectors' morning.",
            "Issue a receipt as Collecting Officer and come back to see it at the top.",
            "Follow the guided tour to the end and read your whole day in the log.",
        ],
        more=[("Principle 5: Every Record Has a Seal", "/blog/altos-framework-every-record-has-a-seal/")],
    ),
]
