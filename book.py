"""360° Accountability as web pages: one page per chapter, plus the glossary and the references
(Butch 2026-11-23: "All chapter now are open for adsense").

The text lives in book_text.json, taken from the 1st Edition PDF (October 2026) and then fact-checked
and proofread. The Preface and About the Author are left out (they name a municipality). Edit the JSON to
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
