"""Make the "Listen" recording for each blog post (Butch, 2026-11-15: a natural male voice, Voice 1).

Voice: Kokoro (open-source, Apache 2.0), voice "am_michael", run on this computer, so no paid service.
Each post becomes static/audio/<slug>.mp3 plus static/audio/<slug>.json with the time each paragraph
starts (the page uses it to highlight the paragraph being read). A post is only redone when its words change.

Usage (needs:  pip install kokoro-onnx soundfile  and ffmpeg, plus the two model files from
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 in KOKORO_DIR):
    python audio.py                 every post and Study Note that has no recording yet, or whose words changed
    python audio.py <slug> ...      only these posts (a Study Note by its slug or note-<slug>,
                                    a book chapter as book-chapter-<n>,
                                    a Python book page as python-book-<slug>)
The site works without them: a post with no recording uses the phone's own voice instead.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VOICE = "am_michael"  # blog posts
NOTE_VOICE = "bm_george"  # Study Notes: Butch picked "Voice 4", a British male voice, from 6 samples (2026-11-28)
PY_VOICE = "bm_george"  # the Python for Beginners book: Butch "put listen with George" (2026-12-09)
BOOK_VOICE = "bm_george"  # the ALTOS book's chapters: Butch changed Bella to George, the Study Notes' British male voice (2026-11-30)
SPEED = 1.0
OUT = Path(__file__).parent / "static" / "audio"
GAP = {"title": 0.9, "h": 0.55, "p": 0.45}  # seconds of quiet after each kind of part
LEAD_IN = 0.55  # quiet before a heading, so it sounds like a new section


def is_note(b):
    return "practice" in b  # a Study Note (notes.py), not a blog post


def is_pybook(b):
    return "say" in b and "lesson" in b  # a page of Python for Beginners (python_book_pages.py)


def py_title(pg):
    """The page's h1, as pages.py writes it."""
    return f"{pg['label']}: {pg['title']}" if pg["label"].startswith(("Chapter", "Appendix")) else pg["title"]


def py_spoken(s):
    """Fixes for the Python book only: file names, code words and short forms said the way a teacher says them."""
    s = re.sub(r"\(\)", "", s)  # print() -> "print"
    s = re.sub(r"(?<=\w)\.(py|txt|csv|xlsx|json|db|html|out|bat|sh|jpg)\b", lambda m: " dot " + {
        "py": "P-Y", "txt": "T-X-T", "csv": "C-S-V", "xlsx": "X-L-S-X", "json": "Jason", "db": "D-B", "html": "H-T-M-L",
        "out": "out", "bat": "bat", "sh": "S-H", "jpg": "J-peg"}[m.group(1)], s)
    s = re.sub(r"(?<![\w])\.venv\b", "dot V-env", s)
    s = re.sub(r"\bvenv\b", "V-env", s)
    s = re.sub(r"\.gitignore\b", "dot git-ignore", s)
    s = re.sub(r"\bCSV\b", "C-S-V", s)
    s = re.sub(r"\bSQLite\b", "S-Q-Lite", s)
    s = re.sub(r"\bSQL\b", "S-Q-L", s)
    s = re.sub(r"\bpytest\b", "pie-test", s)
    s = re.sub(r"\bopenpyxl\b", "open-pie-X-L", s)
    s = re.sub(r"\bRPT\b", "R-P-T", s)
    s = re.sub(r"\bdef\b", "deff", s)
    s = re.sub(r"\belif\b", "el-if", s)
    s = re.sub(r"\bpip\b", "pip", s)
    s = s.replace(" · ", ", exercise ")  # "Try it yourself · 3.1" -> "Try it yourself, exercise 3.1"
    s = s.replace(">>>", "").replace("==", " equals equals ").replace("!=", " not equal to ")
    s = re.sub(r"(?<=\w)_(?=\w)", " ", s)  # fee_with_surcharge -> "fee with surcharge"
    s = re.sub(r"\b__(\w+)__\b", r"dunder \1", s)
    return s


def is_book(b):
    return "blocks" in b  # a chapter of the ALTOS book (book.py / book_text.json)


def name(b):
    """File name of the recording: blog posts by slug, Study Notes as note-<slug>, book chapters as
    book-chapter-<n> (so they never clash)."""
    if is_pybook(b):
        return f"python-book-{b['slug']}"
    if is_book(b):
        return f"book-chapter-{b['n']}"
    return ("note-" if is_note(b) else "") + b["slug"]


def _plain(rich):
    return "".join(text for _, text in rich)


def _cell(x):
    """A table cell said as its own sentence: "Values and equity" -> "Values and equity."."""
    x = x.strip()
    return x if x[-1:] in ".?!" else x + "."


def book_parts(c):
    """What is read aloud on a book chapter (Butch 2026-11-28), in page order: the chapter title, then each
    heading, paragraph, list item, box and table row. Not read: "In this chapter", the figure, the page links."""
    out = [("title", f"Chapter {c['n']}: {c['title']}")]
    for b in c["blocks"]:
        k = b["t"]
        if k == "h":
            out.append(("h", b["text"]))
        elif k == "p":
            out.append(("p", _plain(b["r"])))
        elif k in ("ul", "ol"):
            out += [("p", _plain(it)) for it in b["items"]]
        elif k == "box":
            out.append(("p", b["label"].capitalize().replace("Altos", "ALTOS") + ". " + _plain(b["r"])))
        elif k == "table":
            out += [("p", " ".join(_cell(_plain(cell)) for cell in row)) for row in b["rows"]]
    return out


def book_spoken(s):
    """Extra fixes for the book only, so blog and Study Note recordings stay as they are."""
    s = re.sub(r"\b360°(?=\s+[a-z])", "three-sixty-degree", s)  # "a 360° ring", said the way people say it
    s = s.replace("360°", "three-sixty degrees").replace("°", " degrees")
    s = re.sub(r"\bORs\b", "O-R's", s)  # official receipts, not the word "or"
    s = re.sub(r"\bRCDs\b", "R-C-Ds", s)  # otherwise the voice drops the "s"
    s = re.sub(r"\bROCCC\b", "R-O-C-C-C", s)  # spelled out, not "rock"
    s = s.replace(" / ", ", ")  # "Tiebout / Oates" in the tables, not "slash"
    s = re.sub(r"\bOR\b", "O-R", s)
    s = re.sub(r"\bUP\b", "U-P", s)
    s = re.sub(r"\bIT\b", "I-T", s)
    s = re.sub(r"\b(Book|Title|Article|Articles) II\b", r"\1 two", s)
    s = re.sub(r"\bIX-D\b", "nine D", s)
    return s


def note_parts(n):
    """What is read aloud on a Study Note (Butch 2026-11-28: the same voice as the blog), in page order:
    title, summary, the body (each list item and table row on its own), then the worked example.
    Not read: the "Last checked" line, the blog link, the practice quiz, laws cited and the disclaimer."""
    out = [("title", n["title"]), ("p", n["summary"])]
    for x in n["body"]:
        if isinstance(x, str):
            out.append(("p", x))
        elif x[0] == "h":
            out.append(("h", x[1]))
        elif x[0] == "list":
            out += [("p", y) for y in x[1]]
        elif x[0] == "tip":
            out.append(("p", "Tip: " + x[1]))
        elif x[0] == "table":
            out += [("p", f"{row[0]}. {row[1]}") for row in x[2]]
    ex_title, steps, answer = n["example"]
    out.append(("h", ex_title))
    out += [("p", s) for s in steps]
    out.append(("p", "Answer: " + answer))
    return out


def parts(b):
    """What is read aloud, in page order, as (kind, text). Must match the parts the page highlights:
    title, summary, then paragraphs, headings, quotes and points (no photos, sources, buttons, Email me)."""
    if is_pybook(b):
        # Butch 2026-12-10 ("George need fix for these: preface, path and tip"): a one-word part such as
        # "Preface" or "Tip." comes out clipped, so say it as a short natural phrase instead.
        title = py_title(b)
        out = [("title", f"Python for Beginners. {title}." if ":" not in title else title)]
        for k, t in b["say"]:
            out.append((k, "Here is a tip." if t == "Tip." else "Watch out!" if t == "Watch out." else t))
        return out
    if is_note(b):
        return note_parts(b)
    if is_book(b):
        return book_parts(b)
    out = [("title", b["title"])]
    if b.get("summary"):
        out.append(("p", b["summary"]))
    for x in b["body"]:
        if isinstance(x, str):
            out.append(("p", x))
        elif x[0] == "h":
            out.append(("h", x[1]))
        elif x[0] == "quote":
            out.append(("p", x[1]))
        elif x[0] == "point":
            out.append(("p", f"{x[1]}. {x[2]}"))
    return out


_DIG = "zero one two three four five six seven eight nine".split()
_TEENS = "ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()


def _two(a):
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    if a < 10:
        return "oh " + _DIG[a]
    return _TEENS[a - 10] if a < 20 else tens[a // 10] + ("-" + _DIG[a % 10] if a % 10 else "")


def ra_words(n):
    """How Butch reads law numbers (2026-11-15): RA 7160 -> "Ar Eh seventy-one sixty" (two pairs);
    RA 12010 -> "Ar Eh twelve zero one zero" (first two digits as a number, the rest digit by digit)."""
    if len(n) == 4:
        return _two(int(n[:2])) + " " + _two(int(n[2:]))
    return _two(int(n[:2])) + " " + " ".join(_DIG[int(d)] for d in n[2:])


def year_words(n):
    """How a year is said (Butch 2026-11-27): 1776 -> "seventeen seventy-six", 1905 -> "nineteen oh five",
    1900 -> "nineteen hundred", 2000 -> "two thousand", 2005 -> "two thousand five", 2024 -> "twenty twenty-four"."""
    y = int(n)
    if 2000 <= y <= 2009:
        return "two thousand" + (" " + _DIG[y - 2000] if y > 2000 else "")
    hi, lo = divmod(y, 100)
    return _two(hi) + " " + ("hundred" if lo == 0 else _two(lo))


def spoken(text):
    """Small fixes so the voice reads the way a person would."""
    s = text
    s = re.sub(r"\b(1[1-9]\d\d|20\d\d)[-–](1[1-9]\d\d|20\d\d)\b", r"\1 to \2", s)  # 2023-2024
    s = re.sub(r"₱\s?([\d,]+(?:\.\d+)?)(\s?(?:million|billion|thousand))?", lambda m: m.group(1) + (m.group(2) or "") + " pesos", s)
    s = s.replace("₱", "pesos ")
    s = re.sub(r"\bNos\.\s*(?=\d)", "Numbers ", s)  # "Republic Act No. 7160" -> "Republic Act Number 7160" (Butch, 2026-11-15)
    s = re.sub(r"\bNo\.\s*(?=\d)", "Number ", s)
    s = re.sub(r"\b(Republic Act Numbers?|RA|R\.A\.)\s*(\d{4,5})\b",
               lambda m: ("Ar Eh" if m.group(1) in ("RA", "R.A.") else m.group(1)) + " " + ra_words(m.group(2)), s)
    # Butch 2026-11-27: RA is said as the letters "Ar Eh" with no pause (he picked this from 3 samples).
    # "R A" made this voice say "Ar uh"; the spelling "Ar Eh" gives the right sound.
    s = re.sub(r"\bR\.?A(?:'s|s)(?=\W|$)", "Ar Eh's", s)
    s = re.sub(r"\bR\.A\.|\bRA\b", "Ar Eh", s)
    s = re.sub(r"\bCRAA[FP](s?)\b", r"Cra-ap\1", s)  # Butch 2026-11-15: CRAAF/CRAAP read "Cra-ap"
    s = re.sub(r"\bRAAF(s?)\b", r"Ra-ap\1", s)  # Butch 2026-11-15: RAAF read "Ra-ap"
    # Butch 2026-11-24: Filipino "ng" (Bangko Sentral ng Pilipinas) is said "nang", not "N G".
    # Voice only; the page keeps the correct spelling "ng". "nahng" makes this voice say the Filipino "nang".
    s = re.sub(r"\bng\b", "nahng", s)
    # Butch 2026-11-27: COA (Commission on Audit) is said "KO-wa", the way Filipinos say it. "kohwa" makes this voice say it.
    s = re.sub(r"\bCOA(?:'s|s)\b", "kohwa's", s)
    s = re.sub(r"\bCOA\b", "kohwa", s)
    # Butch 2026-11-30: VAT is said as the word "vat" (not V-A-T), DILG is spelled out D-I-L-G (not "dilg"),
    # and IRA is said "era" (not I-R-A). Voice only; the page keeps the normal spelling.
    s = re.sub(r"\bVAT\b", "vat", s)
    s = re.sub(r"\bDILG\b", "D-I-L-G", s)
    s = re.sub(r"\bIRA\b", "era", s)
    # Butch 2026-12-05: BCLTE, ICLTE (and ACLTE) are spelled out letter by letter, like DILG.
    s = re.sub(r"\b([ABI]CLTE)\b", lambda m: "-".join(m.group(1)), s)
    # Butch 2026-11-28: ".dev" is said "dot dev", ".com" "dot com", ".org" "dot org" (aumahinay.dev -> "aumahinay dot dev").
    # Without this the voice drops the dot and says only "dev".
    s = re.sub(r"(?<=\w)\.(dev|com|org)\b", lambda m: " dot " + m.group(1).lower(), s, flags=re.I)
    s = re.sub(r"(?<![\w.])\.(dev|com|org)\b", lambda m: "dot " + m.group(1).lower(), s, flags=re.I)
    # Butch 2026-12-07: "2:00 AM" is said "two A M", never "two zero zero". Whole hours drop the ":00";
    # other times keep their minutes ("7:30" -> "seven thirty", "2:05" -> "two oh five").
    s = re.sub(r"(?<![\d:])(1[0-2]|0?[1-9]):([0-5]\d)(?![\d:])",
               lambda m: str(int(m.group(1))) + ("" if m.group(2) == "00" else
                                                 " oh " + m.group(2)[1] if m.group(2)[0] == "0" else " " + m.group(2)), s)
    s = re.sub(r"\be\.g\.,?", "for example,", s)
    s = re.sub(r"\bi\.e\.,?", "that is,", s)
    s = re.sub(r"\bvs\.?(?=\s)", "versus", s)
    s = re.sub(r"\s*[—–]\s*", ", ", s)  # dashes become a short pause
    s = s.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    s = s.replace("/", " / ") if re.search(r"\w/\w", s) and "http" not in s else s
    # Years (1100-2099, four digits, no comma) are said like years, not "one thousand seven hundred ...".
    # Not money ("1500 pesos"), not a number in a list of IDs ("Number 1776"), not part of a longer number.
    s = re.sub(r"(?<![\d,.₱/-])(?<!Number )(?<!Numbers )\b(1[1-9]\d\d|20\d\d)\b(?![\d,]\d|\.\d| pesos)",
               lambda m: year_words(m.group(1)), s)
    return re.sub(r"\s+", " ", s).strip()


def voice_of(b):
    """(voice, accent) for a post, note or book chapter."""
    if is_pybook(b):
        return (PY_VOICE, "en-gb")
    if is_book(b):
        return (BOOK_VOICE, "en-gb")
    return (NOTE_VOICE, "en-gb") if is_note(b) else (VOICE, "en-us")


def said(text, b):
    """The words as the voice gets them: spoken() for all, plus the book's own fixes on a book chapter."""
    if is_pybook(b):
        return spoken(py_spoken(text))
    return spoken(book_spoken(text)) if is_book(b) else spoken(text)


def say(kokoro, text, b):
    voice, lang = voice_of(b)
    if lang == "en-us":
        return kokoro.create(text, voice=voice, speed=SPEED, lang=lang)
    # The British accent links an "r" into "Cra-ap"/"Ra-ap" (CRAAF, RAAF), making "Crar-ap"; take it out.
    ph = re.sub(r"ɑːɹ(\s?)ˈap", "ɑːˈap", kokoro.tokenizer.phonemize(text, lang))
    if is_pybook(b):  # Butch 2026-12-10: "path" said the American way (rhymes with "math"), not the British "pahth"
        ph = re.sub(r"pˈaθ", "pˈæθ", ph)
    return kokoro.create(ph, voice=voice, speed=SPEED, lang=lang, is_phonemes=True)


def words_hash(b):
    return hashlib.sha1(json.dumps([voice_of(b)[0], SPEED, [said(t, b) for _, t in parts(b)]]).encode()).hexdigest()[:12]


def make(b, kokoro):
    import numpy as np
    import soundfile as sf
    pieces, starts, at, rate = [], [], 0.0, 24000
    for i, (kind, text) in enumerate(parts(b)):
        if kind == "h" and i:
            pieces.append(np.zeros(int(LEAD_IN * rate), dtype="float32")); at += LEAD_IN
        starts.append(round(at, 2))
        audio, rate = say(kokoro, said(text, b), b)
        pieces += [audio.astype("float32"), np.zeros(int(GAP[kind] * rate), dtype="float32")]
        at += len(audio) / rate + GAP[kind]
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "a.wav"
        sf.write(wav, np.concatenate(pieces), rate)
        OUT.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-ac", "1", "-ar", "24000",
                        "-b:a", "40k", "-id3v2_version", "3", "-metadata", f"title={parts(b)[0][1]}",
                        "-metadata", "artist=Ambrosio “Butch” U. Mahinay", str(OUT / f"{name(b)}.mp3")], check=True)
    (OUT / f"{name(b)}.json").write_text(json.dumps({"hash": words_hash(b), "voice": voice_of(b)[0],
                                                       "duration": round(at, 1), "starts": starts}) + "\n")


def needs(b):
    j = OUT / f"{name(b)}.json"
    return not (OUT / f"{name(b)}.mp3").exists() or not j.exists() or json.loads(j.read_text())["hash"] != words_hash(b)


def main(slugs):
    from content import BLOG
    from notes import NOTES
    from book import CHAPTERS
    from kokoro_onnx import Kokoro
    d = Path(os.environ.get("KOKORO_DIR", "."))
    kokoro = Kokoro(str(d / "kokoro-v1.0.onnx"), str(d / "voices-v1.0.bin"))
    from python_book_pages import PY_PAGES
    todo = [b for b in BLOG + NOTES + CHAPTERS + [p for p in PY_PAGES if p["say"]] if (b.get("slug") in slugs or name(b) in slugs if slugs else needs(b))]
    for n, b in enumerate(todo, 1):
        print(f"[{n}/{len(todo)}] {name(b)}", flush=True)
        make(b, kokoro)


if __name__ == "__main__":
    main(sys.argv[1:])
