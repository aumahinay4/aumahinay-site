"""Email updates through Buttondown's FREE plan (Butch 2026-12-03: "Buttondown but up 100 only. I don't want to pay").

Used by the deploy workflow, only when the repo secret BUTTONDOWN_API_KEY exists:
  python newsletter.py count                 prints how many readers are signed up (confirmed + waiting to confirm)
  python newsletter.py send live-sitemap.xml emails readers about each blog post that has just gone live

Never-pay safeguards: the free plan needs no card, and once the count reaches NEWSLETTER["limit"] (95) the
signup box turns into "The list is full for now" (pages.newsletter_box), so the list never reaches 100.
Each post is emailed once: a post is "new" only if it is missing from the live sitemap read before publishing,
and it is skipped if Buttondown already has an email with the same subject. At most 2 emails per run.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.buttondown.com/v1"
VERSION = "2026-11-10"
MAX_PER_RUN = 2


def call(path, body=None, live=False):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 method="POST" if body is not None else "GET")
    req.add_header("Authorization", "Token " + os.environ["BUTTONDOWN_API_KEY"])
    req.add_header("X-API-Version", VERSION)
    req.add_header("Content-Type", "application/json")
    if live:
        req.add_header("X-Buttondown-Live-Dangerously", "true")  # Buttondown asks for this before an API send
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def count():
    """Confirmed readers plus those who signed up but have not confirmed yet (they may confirm later)."""
    return sum(call("/subscribers?" + urllib.parse.urlencode({"type": kind}))["count"]
               for kind in ("regular", "unactivated"))


def locs(xml):
    return set(re.findall(r"<loc>([^<]+)</loc>", xml))


def new_posts(live_sitemap):
    from content import SITE
    from pages import live_posts, post_teaser, post_url
    site = "https://" + SITE["domain"]
    if not Path(live_sitemap).is_file():
        print("No copy of the live sitemap, so nothing is treated as new and no email is sent.")
        return []
    before = locs(Path(live_sitemap).read_text(encoding="utf-8"))
    if not before:
        print("The live sitemap was empty, so no email is sent.")
        return []
    after = locs((Path(__file__).parent / "dist" / "sitemap.xml").read_text(encoding="utf-8"))
    fresh = after - before
    posts = [p for p in live_posts() if site + post_url(p) in fresh]
    return [(p["title"], site + post_url(p), p.get("summary") or post_teaser(p)) for p in posts]


def send(live_sitemap):
    posts = new_posts(live_sitemap)
    if not posts:
        print("No new blog post went live in this run; no email sent.")
        return
    sent = {e.get("subject") for e in call("/emails").get("results", [])}
    for title, url, summary in posts[:MAX_PER_RUN]:
        if title in sent:
            print(f"Already emailed: {title}")
            continue
        body = (f"{summary}\n\n**[Read the full post on aumahinay.dev]({url})**\n\n"
                "You get this because you signed up for new posts at aumahinay.dev.")
        call("/emails", {"subject": title, "body": body, "status": "about_to_send"}, live=True)
        print(f"Emailed readers: {title}")


if __name__ == "__main__":
    if not os.environ.get("BUTTONDOWN_API_KEY"):
        sys.exit("BUTTONDOWN_API_KEY is not set")
    if sys.argv[1:2] == ["count"]:
        print(count())
    elif sys.argv[1:2] == ["send"] and len(sys.argv) == 3:
        send(sys.argv[2])
    else:
        sys.exit(__doc__)
