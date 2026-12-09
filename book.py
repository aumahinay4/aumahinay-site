"""360° Accountability as web pages: one page per chapter, plus the glossary and the references
(Butch 2026-11-23: "All chapter now are open for adsense").

The text lives in book_text.json, taken from the 1st Edition PDF (October 2026) and then fact-checked
and proofread. The Preface and About the Author live in this file (no municipality named). Edit the JSON to
change the text; each block is one of:
  {"t": "h", "text": ...}                section heading
  {"t": "p", "r": RICH}                  paragraph
  {"t": "ul"|"ol", "items": [RICH, ...]} list
  {"t": "box", "label": ..., "r": RICH}  "In the treasury" / "In ALTOS" box
  {"t": "table", "head": [...], "rows": [[RICH, ...], ...]}
  {"t": "fig"}                           Figure 1.1 (static/altos-loop.png)
  {"t": "ref", "r": RICH}                one reference
RICH is a list of [style, text] runs, style "" (plain), "b" (bold) or "i" (italic).
"""
import json
from pathlib import Path

_DATA = json.loads((Path(__file__).parent / "book_text.json").read_text(encoding="utf-8"))

BOOK_BASE = "/book/"  # was /projects/altos-book/ until 2026-11-24 (no Projects menu any more); old links redirect

PARTS = [
    ("I", "Foundations", "The ALTOS principle and the theory behind it", range(1, 5)),
    ("II", "The Philippine Setting", "The fiscal state and the treasury as an institution", range(5, 7)),
    ("III", "Collect · Disburse · Report", "The three movements of public money", range(7, 10)),
    ("IV", "Control, Integrity, Evidence and Change", "Trust by design in a digital treasury", range(10, 14)),
    ("V", "The Framework and the Road Ahead", "Ten principles and a research agenda", range(14, 16)),
]

CHAPTERS = [s for s in _DATA if isinstance(s["n"], int)]
GLOSSARY = next(s for s in _DATA if s["n"] == "glossary")
REFERENCES = next(s for s in _DATA if s["n"] == "references")


def part_of(n):
    return next(p for p in PARTS if n in p[3])


def chapter_url(n):
    return f"{BOOK_BASE}chapter-{n}/"


GLOSSARY_URL = f"{BOOK_BASE}glossary/"
REFERENCES_URL = f"{BOOK_BASE}references/"


def plain(rich):
    return "".join(text for _, text in rich)


def words(section):
    total = 0
    for b in section["blocks"]:
        if b["t"] == "h":
            total += len(b["text"].split())
        for r in ([b["r"]] if "r" in b else []) + b.get("items", []) + [c for row in b.get("rows", []) for c in row]:
            total += len(plain(r).split())
    return total


AUTHOR_URL = f"{BOOK_BASE}about-the-author/"


def _p(*runs):
    return {"t": "p", "r": [list(r) if isinstance(r, tuple) else ["", r] for r in runs]}


# Same About the Author as the book "Inside the Local Treasury" (Butch 2026-12-08: "the about the author must be
# the inside the local treasury"). Keep the two books identical; no municipality named.
AUTHOR = {"title": "About the Author", "blocks": [
    _p("Ambrosio U. Mahinay is a career local treasury practitioner in Quezon Province, Philippines. He has more "
       "than 15 years in government service, over 13 of them in local treasury work: collections, disbursements, "
       "supervision of treasury staff and fiscal management. He has been designated head of the Municipal Treasury "
       "Department five times, from 2020 to 2022 and again from 2024; the present designation is his fifth."),
    _p("He holds a Master in Public Administration and a Bachelor of Science in Public Administration (ETEEAP) from "
       "Manuel S. Enverga University Foundation. He passed the Intermediate Competency on Local Treasury Examination "
       "(2018) and the Basic Competency on Local Treasury Examination (2017), and holds Career Service Professional "
       "eligibility (2012). He has also completed Google Professional Certificates in data analytics, business "
       "intelligence, project management, cybersecurity and AI."),
    _p("Outside official working hours, he writes plain-language articles on public finance at aumahinay.dev and "
       "builds software for local treasury work, including ALTOS, the Automated Local Treasury Operations System. "
       "He also tends a three-hectare fruit farm in Quezon."),
    _p(("b", "Email: "), "hello@aumahinay.dev"),
    _p(("b", "Website: "), "aumahinay.dev"),
]}


PREFACE_URL = f"{BOOK_BASE}preface/"


def _h(text):
    return {"t": "h", "text": text}


def _li(*runs):
    return [list(r) if isinstance(r, tuple) else ["", r] for r in runs]


# The book's Preface (Butch 2026-12-09: "our ALTOS book has no preface" on the site). Same words as the 1st Edition
# PDF, except the line on ALTOS: the system is tested by the author only, never "used in a real local treasury"
# (Butch's rule, 2026-11-13).
PREFACE = {"title": "Preface", "blocks": [
    _p("This book argues that every peso a Philippine local government collects, holds and spends should be accountable "
       "from every side, at every moment. I call this 360° accountability. The ALTOS principles are my attempt to say how "
       "that can be done in a real local treasury."),
    _p("ALTOS is the Automated Local Treasury Operations System. It is meant to give 360° accountability for every "
       "peso taxpayers pay to the treasury. I built it as an answer to the lack of automation in Philippine local treasuries, and it is meant for "
       "any local treasury, whether provincial, city or municipal, not only the office where it began. I wanted whatever "
       "I learned to outlast my stay in the office."),
    _h("The road to the treasury"),
    _p("I came to public finance from inside the treasury itself. In 2013 I joined the Office of the Provincial Treasurer "
       "of Quezon as a disbursing officer. In 2019 I became a Local Revenue Collection Officer, and from 2020 to the "
       "present I have been designated head of the Municipal Treasury Department five times."),
    _p("Collect, Disburse and Report are not chapters I studied first. They are jobs I have held."),
    _h("Why this book"),
    _p("My Master in Public Administration (MPA) taught me the founders of the field: Wilson, Weber, Taylor, Fayol, "
       "Gulick, Simon, Waldo and those who came after. The treasury taught me something the textbooks only hint at. "
       "Theory becomes real in the official receipt, the cash book, the deposit slip and the monthly report due on the 5th."),
    _p("Most public administration texts stop at the level of principles. Most treasury manuals stop at the level of "
       "forms. This book tries to join the two. Each chapter takes an idea from the history of the discipline and shows "
       "where it lives in the daily work of a local treasurer."),
    _h("What makes this book different"),
    _p("This book draws on three teachers rarely found in one place."),
    {"t": "ol", "items": [
        _li(("b", "The founders of public administration"), ", studied in my MPA: the classical theorists, their critics, "
            "and the Filipino scholars who adapted them."),
        _li(("b", "Philippine treasury law and practice"), ", learned at the counter and in the vault: the Local Government "
            "Code, the Government Auditing Code, the Local Treasury Operations Manual (LTOM) and the rules of the "
            "Commission on Audit (COA), applied every working day since I joined the Provincial Treasurer’s Office in 2013."),
        _li(("b", "Modern data and digital skills"), ", learned through six Google Professional Certificates completed "
            "online from 2024 to 2026: Cybersecurity, Project Management, Data Analytics, Advanced Data Analytics, Business "
            "Intelligence and AI. These taught me to treat the treasury’s records as evidence: to ask the right question, "
            "clean and analyze the data, and share findings that lead to action."),
    ]},
    _p("The meeting place of the three is ALTOS, a working system that I built and tested myself. Every principle in this "
       "book was tested there, and the book says where the system enforces a rule and where it only reminds."),
    _h("Who it is for"),
    {"t": "ul", "items": [
        _li("Local treasurers, assistant treasurers, collecting and liquidating officers, and disbursing officers."),
        _li("Local chief executives, budget officers, accountants and members of the Sanggunian who oversee fiscal policy."),
        _li("Students and teachers of public administration and public fiscal administration in Philippine universities."),
        _li("Information technology officers who are asked to digitize government finance."),
    ]},
    _h("How to read it"),
    _p("Part I (Chapters 1 to 4) sets out the ALTOS principle and the theory behind it: the classical founders, the later "
       "schools of thought, and public finance. Part II (Chapters 5 and 6) places the treasury in the Philippine legal and "
       "institutional setting. Part III (Chapters 7 to 9) follows the three movements of public money: Collect, Disburse, "
       "Report. Part IV (Chapters 10 to 13) deals with control, integrity, evidence and digital change. Part V (Chapters 14 "
       "and 15) states the ALTOS framework as ten principles and proposes questions for research."),
    _p("Throughout, the chapters return to five questions in the Philippine setting: why the practice exists, what it "
       "requires, when it must be done, where it happens and who is answerable, and how it is carried out. A glossary, "
       "the references and a note about the author close the book."),
    _h("A note on sources"),
    _p("Laws, circulars and manuals are cited by number so readers can check the current text. Rules change. The LTOM, "
       "COA circulars and the issuances of the Department of Finance’s Bureau of Local Government Finance (DOF-BLGF) are "
       "revised from time to time. Practitioners should always confirm the latest version before acting on any procedure "
       "described here."),
    _p(("i", "Ambrosio U. Mahinay, 2026")),
]}
