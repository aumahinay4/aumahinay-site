"""Export the site as static HTML into ./dist for free HTTPS hosting
(Cloudflare Pages, GitHub Pages, Netlify). Usage:  python build.py
Upload the dist folder itself; see DEPLOY_CLOUDFLARE.md.
"""

import shutil
from pathlib import Path

from content import SITE
from lessons import LESSONS
from datetime import datetime
from email.utils import format_datetime
from html import escape, unescape
import json
import re

from treasury_glossary import GLOSSARY_URL, TERMS, term_id
from faq import FAQ, FAQ_URL
from pages import NOINDEX_URLS, VOCAB_HELD, held_post_urls, ROUTES, live_notes, TUTORIALS, lesson_is_live, lesson_url, live_posts, not_found, post_teaser, post_url, PH, TUTORIAL

DIST = Path(__file__).parent / "dist"


MOVED_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>ALTOS moved to the home page</title><link rel="canonical" href="%(canonical)s">
<meta http-equiv="refresh" content="0; url=%(to)s"><script>location.replace("%(to)s")</script></head>
<body><p>ALTOS is now on the <a href="%(to)s">home page</a>.</p></body></html>
"""


# Addresses people type or trim that have no page of their own: each one goes to the right page.
SHORT_LINKS = [
    ("/altos/", "/#altos"),                      # the very first site had an ALTOS page here
    ("/tools/", "/tools/rpt-calculator/"),       # the first free tool
    ("/rpt-calculator/", "/tools/rpt-calculator/"),
    ("/calculator/", "/tools/rpt-calculator/"),
    ("/cedula-calculator/", "/tools/cedula-calculator/"),
    ("/cedula/", "/tools/cedula-calculator/"),
    ("/transfer-tax-calculator/", "/tools/transfer-tax-calculator/"),
    ("/transfer-tax/", "/tools/transfer-tax-calculator/"),
    ("/business-tax-calculator/", "/tools/business-tax-calculator/"),
    ("/business-tax/", "/tools/business-tax-calculator/"),
    ("/demo/", "/tools/altos-demo/"),
    ("/projects/altos-demo/", "/tools/altos-demo/"),  # its address until 2026-11-24 (old #col-issue links still open their screen)
    ("/tutorials/civil-service-vocabulary/", "/tutorials/#english-exam-vocabulary"),  # the series' first address (renamed 2026-11-24)
    ("/tutorials/english-exam-vocabulary/", "/tutorials/#english-exam-vocabulary"),
    ("/blog/the-altos-framework-principle-1-legality-first/", "/blog/altos-framework-legality-first/"),
    ("/feed/", "/feed.xml"),
    ("/rss/", "/feed.xml"),
]


# IndexNow (Butch, 2026-11-10): the deploy tells Bing about new pages; the key is public by design
INDEXNOW_KEY = "b555a2cf9c5446677189c26e434c02e7"


def sitemap(site):
    """Every live page (scheduled posts and lessons appear on their date, with the nightly build)."""
    # Study Notes stays out of the sitemap until its first note is live (no empty hub pages for AdSense)
    urls = "".join(f"  <url><loc>{site}{route}</loc></url>\n" for route in ROUTES
                   if (route != "/study-notes/" or live_notes()) and route not in NOINDEX_URLS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


# Site search (Butch 2026-12-02): the search box reads this list in the reader's browser.
# Only the sitemap's pages go in, so hidden, scheduled and noindex pages never show up.
SEARCH_SKIP = {"/", "/privacy/", "/terms/", "/disclaimer/", "/contact/"}


def search_kind(route):
    """The coloured label on a search result, and its CSS class."""
    if route.startswith("/blog/"):
        return "Post", "post"
    if route.startswith("/tutorials/english-exam-vocabulary/"):
        return "Vocabulary", "vocab"
    if route.startswith("/tutorials/"):
        return "Lesson", "lesson"
    if route.startswith("/study-notes/"):
        return "Study note", "note"
    if route.startswith("/tools/"):
        return ("Calculator", "calc") if "calculator" in route else ("Tool", "calc")
    if route.startswith("/book/"):
        return "Book", "book"
    if route == GLOSSARY_URL:
        return "Glossary", "gl"
    if route == FAQ_URL:
        return "FAQ", "faq"
    return "Page", "page"


def _plain(fragment):
    return unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))).strip()


# Smart search (Butch 2026-12-03): each heading of a post, note, lesson or book chapter is also its own entry, so
# a question like "how is amilyar computed?" can show the exact part of the page that answers it, as a best-answer
# card at the top of the search panel. All of it is the site's own published text; nothing is made up or sent away.
SECTION_SKIP = {"related reading", "about the author", "practice", "laws and rules cited", "output", "the code",
                "contact", "try it yourself", "try it in the demo", "the other officers", "latest posts", "browse by topic", "sources", "share this"}


def _fragment_link(route, heading):
    """A link that scrolls to the heading: its id when it has one, else a text fragment (Chrome, Samsung, Safari)."""
    from urllib.parse import quote
    return route + "#:~:text=" + quote(heading, safe="").replace("-", "%2D")


def search_sections(route, title, kind, css, main):
    out = []
    main = re.sub(r"<(script|style|svg|button)\b.*?</\1>", " ", main, flags=re.S)
    parts = re.split(r"(<h[23][^>]*>.*?</h[23]>)", main, flags=re.S)
    for i in range(1, len(parts) - 1, 2):
        heading = _plain(parts[i])
        text = _plain(parts[i + 1])
        if (not heading or heading.lower() in SECTION_SKIP or heading == title or len(text) < 60
                or heading.lower().startswith("other pages of the")):  # the link lists under each ALTOS demo page
            continue
        hid = re.search(r'\bid="([^"]+)"', parts[i])
        url = f"{route}#{hid.group(1)}" if hid else _fragment_link(route, heading)
        out.append({"u": url, "t": heading, "p": title, "k": kind, "c": css, "s": 1, "b": text[:1500]})
    return out


def search_index(site):
    items = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", sitemap(site)):
        route = loc.removeprefix(site)
        page = DIST / route.strip("/") / "index.html"
        if route in SEARCH_SKIP or not page.exists():
            continue
        html = page.read_text(encoding="utf-8")
        title = _plain(re.search(r"<title>(.*?)</title>", html, re.S).group(1))
        title = re.split(r" [·|—] ", title)[0]
        desc = re.search(r'<meta name="description" content="([^"]*)"', html)
        # the ALTOS demo pages draw their screen with JavaScript; their words are in <article id="demo-text">
        main = re.search(r"<main.*?</main>", html, re.S) or re.search(r'<article id="demo-text".*?</article>', html, re.S)
        body = _plain(re.sub(r"<(script|style)\b.*?</\1>", " ", main.group(0) if main else "", flags=re.S))
        kind, css = search_kind(route)
        items.append({"u": route, "t": title, "d": unescape(desc.group(1)) if desc else "", "k": kind, "c": css,
                      "b": body[:4000]})
        if css in ("post", "note", "lesson", "book", "calc") and route.count("/") >= 3 and main:
            items.extend(search_sections(route, title, kind, css, main.group(0)))
    # each glossary term is its own result, so typing "RCD" shows its meaning and jumps right to it
    for g in TERMS:
        items.append({"u": f"{GLOSSARY_URL}#{term_id(g)}", "t": g["term"] + (f" ({g['abbr']})" if g.get("abbr") else ""),
                      "d": g["means"], "k": "Glossary", "c": "gl", "b": " ".join([*g.get("also", []), g["law"]])})
    # each FAQ question is its own result too, so a search for "cedula" shows the short answer
    from pages import faq_id
    for f in FAQ:
        items.append({"u": f"{FAQ_URL}#{faq_id(f)}", "t": f["q"], "d": f["a"], "k": "FAQ", "c": "faq", "b": f["law"]})
    return json.dumps(items, ensure_ascii=False, separators=(",", ":"))


# Lesson 0 has no publish date; the Tutorials page went live on this day.
FIRST_LESSON_DATE = "2026-11-02"


def feed_items():
    """Every live blog post and lesson, newest first, as (date, title, url, summary)."""
    items = []
    for p in live_posts():
        day = p.get("publish_on") or datetime.strptime(p["date"], "%B %d, %Y").date().isoformat()
        items.append((day, p["title"], post_url(p), p.get("summary") or post_teaser(p)))
    for x in LESSONS:
        if lesson_is_live(x):
            items.append((x.get("publish_on") or FIRST_LESSON_DATE, f"Lesson {x['number']}: {x['title']}",
                          lesson_url(x), x["summary"]))
    return sorted(items, key=lambda i: i[0], reverse=True)


def feed(site):
    """RSS news feed of new posts and lessons, for reading apps and follow-by-email services."""
    def when(day):
        fmt = "%Y-%m-%d %H:%M" if len(day) > 10 else "%Y-%m-%d"  # posts may go live at a set time
        return format_datetime(datetime.strptime(day, fmt).replace(tzinfo=PH))
    items = feed_items()
    rows = "".join(
        f"    <item>\n      <title>{escape(title)}</title>\n      <link>{site}{url}</link>\n"
        f"      <guid isPermaLink=\"true\">{site}{url}</guid>\n      <pubDate>{when(day)}</pubDate>\n"
        f"      <description>{escape(summary)}</description>\n    </item>\n"
        for day, title, url, summary in items)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n  <channel>\n'
            f"    <title>{escape(SITE['short_name'])}</title>\n    <link>{site}/</link>\n"
            f'    <atom:link href="{site}/feed.xml" rel="self" type="application/rss+xml"/>\n'
            f"    <description>New blog posts and {escape(TUTORIAL['title'])} lessons by {escape(SITE['short_name'])}</description>\n"
            "    <language>en</language>\n"
            + (f"    <lastBuildDate>{when(items[0][0])}</lastBuildDate>\n" if items else "")
            + rows + "  </channel>\n</rss>\n")


def build():
    shutil.rmtree(DIST, ignore_errors=True)  # start clean so deleted pages don't linger
    for route, render in ROUTES.items():
        out = DIST / route.strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(), encoding="utf-8")
        print("wrote", out.relative_to(DIST.parent))
    # fallback if the host serves files before _redirects: a tiny page that jumps to the ALTOS section of Home
    gone = DIST / "projects" / "index.html"
    if not gone.exists():
        gone.parent.mkdir(parents=True, exist_ok=True)
        gone.write_text(MOVED_PAGE % {"to": "/#altos", "canonical": f"https://{SITE['domain']}/"}, encoding="utf-8")
    (DIST / "404.html").write_text(not_found(), encoding="utf-8")
    shutil.copytree(Path(__file__).parent / "static", DIST / "static", dirs_exist_ok=True)
    shutil.copy(DIST / "static" / "favicon.ico", DIST / "favicon.ico")  # browsers look for it at the root
    # each published lesson's scripts and data files, for the Download buttons
    for x in LESSONS:
        if lesson_is_live(x):
            for f in (TUTORIALS / x["folder"]).iterdir():
                if f.suffix in (".py", ".csv"):
                    shutil.copy(f, DIST / lesson_url(x).strip("/") / f.name)
    # the old IT News page now points to the tutorials (Cloudflare Pages reads this file)
    (DIST / "_redirects").write_text("/news/ /tutorials/ 301\n/news /tutorials/ 301\n/courses/ /study-notes/ 301\n/courses /study-notes/ 301\n"
                                      # Projects page removed (Butch 2026-11-20): its ALTOS content is on Home now
                                      "/projects/ /#altos 301\n/projects /#altos 301\n"
                                      # short or guessed addresses that used to show "Page not found" (Butch 2026-11-24)
                                      + "".join(f"{a} {b} 301\n{a.rstrip('/')} {b} 301\n" for a, b in SHORT_LINKS)
                                      # the book's own address until 2026-11-24: every chapter keeps working
                                      + "/projects/altos-book/* /book/:splat 301\n/projects/altos-book /book/ 301\n"
                                      # vocabulary modules' first address until 2026-11-24: every module keeps working
                                      "/tutorials/civil-service-vocabulary/* /tutorials/english-exam-vocabulary/:splat 301\n"
                                      # held back for the AdSense review (Butch 2026-12-04): Learn posts go to the blog,
                                      # vocabulary modules to the tutorials; both come back when the holds are lifted
                                      + "".join(f"{u} /blog/ 301\n{u.rstrip('/')} /blog/ 301\n" for u in held_post_urls())
                                      + ("/tutorials/english-exam-vocabulary/* /tutorials/ 301\n" if VOCAB_HELD else ""))
    # help search engines find every page
    site = f"https://{SITE['domain']}"
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site}/sitemap.xml\n")
    if SITE.get("adsense_client"):  # ads.txt names Google as the site's only authorised ad seller
        pub = SITE["adsense_client"].removeprefix("ca-")
        (DIST / "ads.txt").write_text(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    (DIST / "sitemap.xml").write_text(sitemap(site), encoding="utf-8")
    (DIST / "feed.xml").write_text(feed(site), encoding="utf-8")
    (DIST / "search-index.json").write_text(search_index(site), encoding="utf-8")
    # the search list is for the search box only: keep it out of Google
    (DIST / "_headers").write_text("/search-index.json\n  X-Robots-Tag: noindex\n")
    # IndexNow key file: proves to Bing and other IndexNow engines that this site sends the pings
    (DIST / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n")
    # GitHub Pages custom domain file
    (DIST / "CNAME").write_text(SITE["domain"] + "\n")


if __name__ == "__main__":
    build()
