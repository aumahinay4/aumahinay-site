"""'From the counter' box (Butch 2026-12-04, AdSense review): a short note from Butch's own treasury work,
shown on a post or tool page. Real experience only, in his words; no names of taxpayers or co-workers."""

import tags as t


def counter_box(paragraphs):
    return t.aside(
        t.p("From the counter", class_="eyebrow"),
        *[t.p(p) for p in paragraphs],
        class_="counter-box",
        aria_label="From the counter: a note from the author's treasury work",
    )
