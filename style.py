"""Site stylesheet, kept as a Python string so the project stays pure Python.

The palette comes from the ALTOS book cover: a deep treasury navy, and the five
letter colours of the ALTOS wordmark (gold, blue, green, coral, lavender).
"""

CSS = """
/* Layout: navy cover-style panels for the big moments, quiet white pages for reading; the five ALTOS colours mark sequence and emphasis. */
:root {
  /* ALTOS colours, bright (fills, on navy) */
  --gold: #f6c453; --blue: #6fa8f0; --green: #3ddc97; --coral: #ff8a80; --violet: #c9a7ff;
  /* the same colours, deep enough to read as text on white */
  --gold-ink: #9a6500; --blue-ink: #1d58b8; --green-ink: #0b7d55; --coral-ink: #c43d33; --violet-ink: #6f45c7;
  --navy: #12397f; --navy-deep: #0b2a63; --bar-ink: #12397f; --on-navy: #eef3ff; --on-navy-muted: #a9b6d3;
  --bg: #ffffff; --surface: #ffffff;  /* pure white page on every screen, no blue tint in the wide side margins of big desktops (Butch 2026-11-27) */
  --text: #0d1d3d; --muted: #50617f; --line: #dbe3f0;
  --shadow: 0 1px 2px rgba(11, 42, 99, .06), 0 12px 32px -18px rgba(11, 42, 99, .28);
  --rainbow: linear-gradient(90deg, var(--gold), var(--blue) 25%, var(--green) 50%, var(--coral) 75%, var(--violet));
  --font-display: "Outfit", "Figtree", system-ui, sans-serif;
  --font-body: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif;
  --radius: 0;  /* boxes have square 90-degree corners (Butch, 2026-11-04) */ --max: 1120px;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --gold-ink: #f6c453; --blue-ink: #8fbaf5; --green-ink: #3ddc97; --coral-ink: #ff8a80; --violet-ink: #c9a7ff;
    --navy: #123272; --navy-deep: #0a2458; --bar-ink: #e8edf7;
    --bg: #071631; --surface: #0d2147; --text: #e8eef9; --muted: #a0b0cf; --line: #1c3566;
    --shadow: 0 1px 2px rgba(0, 0, 0, .3), 0 16px 36px -20px rgba(0, 0, 0, .7);
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --gold-ink: #f6c453; --blue-ink: #8fbaf5; --green-ink: #3ddc97; --coral-ink: #ff8a80; --violet-ink: #c9a7ff;
  --navy: #123272; --navy-deep: #0a2458; --bar-ink: #e8edf7;
  --bg: #071631; --surface: #0d2147; --text: #e8eef9; --muted: #a0b0cf; --line: #1c3566;
  --shadow: 0 1px 2px rgba(0, 0, 0, .3), 0 16px 36px -20px rgba(0, 0, 0, .7);
  color-scheme: dark;
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; background: var(--bg); }  /* no navy footer any more (Butch 2026-11-09) */  /* navy above the top bar and below the footer when a phone over-scrolls */
html:has(.word-index) { scroll-behavior: auto; }  /* glossary letter/word links show the spot at once, no scrolling (Butch 2026-12-10) */
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } * { transition: none !important; } }
body { margin: 0; min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; background: var(--bg); color: var(--text); font: 17.144px/1.5 var(--font-body);  /* line spacing 1.5 on every screen */ -webkit-font-smoothing: antialiased; }
a { color: var(--blue-ink); text-decoration: none; font-weight: 600; }
a:hover { text-decoration: underline; text-underline-offset: 3px; }
a:focus-visible, summary:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; border-radius: 6px; }
img { max-width: 100%; height: auto; }
.wrap { max-width: var(--max); margin: 0 auto; padding-left: max(20px, env(safe-area-inset-left, 0px)); padding-right: max(20px, env(safe-area-inset-right, 0px)); }

/* Header: white bar like the page below it, navy blue three-bar button (Butch 2026-11-09, like Malaya) */
header.site { background: var(--bg); box-shadow: 0 1px 0 var(--line), 0 6px 16px -12px rgba(11, 42, 99, .35); position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; }
header.site::after { content: none; }  /* plain navy top bar, no rainbow line (Butch 2026-11-09) */
header.site .wrap { display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 66px; flex-wrap: wrap; }
.brand { font: 700 1.2101rem var(--font-display); color: var(--on-navy); letter-spacing: -0.01em; }
.brand b { color: var(--gold); font-weight: inherit; }
.brand:hover { text-decoration: none; }
.brand { display: inline-flex; align-items: center; gap: 10px; white-space: nowrap; }
.brand .avatar { width: 31px; height: 31px; border-radius: 50%; flex: none; display: block; box-sizing: border-box; padding: 3px;
                 /* ALTOS colour ring around the photo, as on share option 1; 31px overall (10% smaller than 34px) */
                 background: radial-gradient(closest-side, var(--navy-deep) 86%, transparent 87%),
                             conic-gradient(var(--gold) 0 72deg, var(--blue) 0 144deg, var(--green) 0 216deg, var(--coral) 0 288deg, var(--violet) 0 360deg); }
nav { display: flex; gap: 4px; flex-wrap: wrap; }
nav a { color: var(--on-navy-muted); padding: 8px 14px; font-size: 16.8078px; font-weight: 500; border-bottom: 2px solid transparent; }
nav a:hover { color: var(--on-navy); text-decoration: none; }
nav a.active { color: var(--on-navy); border-bottom-color: var(--gold); }
/* Links in page navs (book contents, breadcrumbs, previous/next) turn gold on hover, not near-white (Butch, 2026-12-09) */
nav:not(#site-menu):not(.top-nav) a:hover { color: var(--gold-ink); }
/* Full-screen button: floats at the bottom left (hidden where the browser can't do full screen) */
header.site nav { margin-left: auto; }
.fs { position: fixed; left: max(16px, env(safe-area-inset-left, 0px)); bottom: calc(2px + env(safe-area-inset-bottom, 0px)); z-index: 20;
      width: 36px; height: 36px; display: grid; place-content: center; padding: 0; cursor: pointer;
      color: #12397f; background: transparent; border: 0; border-radius: 50%;
      box-shadow: none; filter: drop-shadow(0 0 1.5px rgba(255, 255, 255, .9)); }  /* full-screen button floats at the bottom left on every screen */
.fs[hidden] { display: none; }
.fs:hover, .fs:focus-visible { color: var(--gold); }
.fs svg { width: 29px; height: 29px; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }
.fs .exit, .fs[aria-pressed="true"] .enter { display: none; }
.fs[aria-pressed="true"] .exit { display: block; }
@media (max-width: 480px) { nav { gap: 0; flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; } nav a { padding: 8px 6px; font-size: 15.127px; white-space: nowrap; } }

main { flex: 1 0 auto; padding: 20px 0 48px; }  /* gap under the top bar 20px (phones 12px); no footer or full-screen button below (Butch 2026-11-09) */
h1, h2, h3 { font-family: var(--font-display); text-wrap: balance; color: var(--text); }
h2 { line-height: 1.2; } h3 { line-height: 1.3; }  /* headings that wrap stay one block, not spaced like body text */
h1 { font-size: clamp(1.5128rem, 3.4064vw, 2.2074rem);  /* page titles: another 25% smaller (phones floor at the section-heading size), same on every page */ line-height: 1.08; letter-spacing: -0.025em; margin: 0 0 12px; font-weight: 700; }
main h1 + p { margin-top: 12px; }  /* text under a page title: 30% closer (was 17px) */
h2 { font-size: clamp(1.5128rem, 3.0254vw, 1.916rem); letter-spacing: -0.015em; margin: 31px 0 8px; font-weight: 700; }  /* space above section headings (72px halved, then 15% less) */
h2::after { content: ""; display: block; width: 72px; height: 4px; border-radius: 4px; background: var(--rainbow); margin-top: 4px; }  /* bar nearly touches the heading */
h2 + .muted { margin-top: 16px; }
/* one rhythm under every section heading: 16px to an intro line, 24px to anything else */
main h2 + p { margin-top: 16px; }
main h2 + :not(p, .muted) { margin-top: 24px; }
* + .grid, h2 + .grid, h2 + table, h2 + .timeline, h2 + .tags, h2 + ol, h2 + .card { margin-top: 24px; }
h3 { font-size: 1.1597rem; margin: 0 0 6px; font-weight: 600; letter-spacing: -0.005em; }
.lead { font-size: 1.1899rem; line-height: 1.5; color: var(--muted); max-width: 680px; }
.eyebrow { color: var(--gold-ink); font: 600 12.6058px var(--font-body); text-transform: uppercase; letter-spacing: 0.16em; margin: 0 0 12px; }
.muted { color: var(--muted); }
.rule { width: 96px; height: 4px; border-radius: 4px; background: var(--rainbow); margin: 22px 0; }

/* Cover-style navy panel, used for the home hero, ALTOS hero and the principle */
.hero, .altos-hero, blockquote {
  position: relative; overflow: hidden; border-radius: var(--radius); color: var(--on-navy);
  background: radial-gradient(130% 100% at 15% 0%, #1d4b98 0%, var(--navy) 50%, var(--navy-deep) 100%);
  box-shadow: var(--shadow);
}
/* the two arches from the cover */
.hero::before, .altos-hero::before {
  content: ""; position: absolute; right: -60px; bottom: -220px; width: 460px; height: 520px; pointer-events: none;
  border: 34px solid rgba(111, 168, 240, .10); border-bottom: 0; border-radius: 230px 230px 0 0;
}
.hero::after, .altos-hero::after {
  content: ""; position: absolute; right: -10px; bottom: -260px; width: 330px; height: 470px; pointer-events: none;
  border: 22px solid rgba(255, 255, 255, .05); border-bottom: 0; border-radius: 165px 165px 0 0;
}
.hero > *, .altos-hero > * { position: relative; z-index: 1; min-width: 0; }
.hero h1, .altos-hero h1, .hero h3 { color: var(--on-navy); }
.hero h1 { font-size: clamp(1.2325rem, 2.4539vw, 1.5911rem); margin-bottom: 0; }  /* about 40% of the default h1 */
.hero h1 { line-height: 1.1; }
.hero .eyebrow, .altos-hero .eyebrow { color: var(--gold); }
.hero .lead, .altos-hero .lead { color: var(--on-navy-muted); }

.hero { display: grid; grid-template-columns: minmax(0, 1fr); gap: 48px; align-items: center; padding: clamp(28px, 5.5vw, 64px); }
/* Phones and tablets: the three buttons stay on one line, each box just fitting its words */
@media (max-width: 1024px) {
  .hero { --bgap: 12px; }
  .hero .btns { flex-wrap: nowrap; gap: var(--bgap); }
  .hero .btn { flex: 0 0 auto; text-align: center; white-space: nowrap; }
}
@media (max-width: 640px) { .hero { --bgap: 8px; } }

/* Photo inside the home hero: same size and ALTOS colour ring as the top-bar photo (31px), beside the name, all screens */
.hero-photo { width: 31px; height: 31px; border-radius: 50%; display: block; object-fit: cover; box-sizing: border-box; padding: 3px;
  background: radial-gradient(closest-side, var(--navy-deep) 86%, transparent 87%),
              conic-gradient(var(--gold) 0 72deg, var(--blue) 0 144deg, var(--green) 0 216deg, var(--coral) 0 288deg, var(--violet) 0 360deg); }
.hero { grid-template-columns: auto minmax(0, 1fr); column-gap: 4px; row-gap: 0; }  /* name nearly touches the photo */
.hero-text { display: contents; }
.hero-name { display: contents; }
.hero-photo { grid-column: 1; grid-row: 1; align-self: center; margin-block: -8px; }  /* centred on the name line itself; negative margin keeps the colour bar nearly touching the name */
/* Page titles (About, Projects, Courses, Tutorials, Blog): ringed photo nearly touching the title */
.about-hello { display: flex; align-items: center; gap: 4px; margin: 0 0 12px; }
.about-hello h1 { margin: 0; }
.hero h1 { grid-column: 2; grid-row: 1; align-self: center; }
@media (max-width: 640px) { .hero h1 { font-size: min(1.2325rem, calc((100vw - 90px) / 15.6)); } }  /* phones: name shrinks just enough to stay on one line */
.hero .lead { margin-top: 19.08px; }
.hero .btns { margin-top: 21.87px; }  /* navy above the buttons 10% less, three times (was 30px) */
.hero { padding-bottom: clamp(20.41px, 4.01vw, 46.66px); }  /* navy below the buttons 10% less, three times */  /* photo-to-intro gap cut 40%, then 10% more (33.2 -> 17.9px) */
.hero { border-bottom: 3px solid transparent; border-image: var(--rainbow) 1; }  /* rainbow line across the bottom of the Home navy box, like the one under the top bar */  /* no colour bar under the name; intro stays where it was */
.hero .lead { grid-column: 1 / -1; grid-row: 3; }
.hero .btns { grid-column: 1 / -1; grid-row: 4; }
.hero .lead { margin-bottom: 0; }  /* keeps the same gap above the buttons as before (grid margins do not overlap) */

.btns { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 30px; }
.btn { display: inline-block; padding: 12px 22px; border-radius: 10px; font-weight: 600; font-size: 15.127px; border: 1.5px solid transparent; transition: transform .15s, background .15s; }
.btn:hover { text-decoration: none; transform: translateY(-1px); }
.btn.primary { background: var(--gold); color: var(--navy-deep); }
.btn.primary:hover { background: #ffd472; }
.btn.white { background: #fff; color: var(--navy-deep); border-color: var(--line); }  /* Home ALTOS card button: white instead of gold (Butch 2026-11-04) */
.btn.white:hover { border-color: var(--gold); }
.btn.ghost { color: var(--on-navy); border-color: rgba(238, 243, 255, .35); }
.btn.ghost:hover { border-color: var(--on-navy); background: rgba(255, 255, 255, .06); }

/* Figures strip */
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-top: 22px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); }
.stat { padding: 18px 22px 14px; border-left: 1px solid var(--line); display: flex; flex-direction: column; align-items: center; text-align: center; gap: 5px; }
.stat:first-child { border-left: 0; }
.stat b { display: block; font: 700 1.5733rem/.82 var(--font-display); letter-spacing: -0.03em; font-variant-numeric: tabular-nums; }
.stat b small { font-size: .6em; font-weight: 700; margin-left: 2px; vertical-align: .55em; }
.stat:nth-child(1) b { color: var(--gold-ink); } .stat:nth-child(2) b { color: var(--blue-ink); }
.stat:nth-child(3) b { color: var(--green-ink); } .stat:nth-child(4) b { color: var(--coral-ink); }
.stat b::after { content: ""; display: block; width: 28px; height: 3px; border-radius: 3px; margin: 3px auto 0; background: currentColor; opacity: .55; }
.stat span { font-size: 14.6227px; line-height: 1.35; font-weight: 500; color: var(--muted); max-width: 18ch; }
@media (max-width: 760px) { .stats { grid-template-columns: 1fr 1fr; } .stat:nth-child(3) { border-left: 0; } .stat:nth-child(n+3) { border-top: 1px solid var(--line); } }

/* Cards: white sheets; a thin top line takes the next ALTOS colour */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 18px; }
.grid.one { grid-template-columns: 1fr; }
.grid.three { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
.grid.four { grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); }
/* Home "What you'll find here" (4 cards since Treasury Study Notes, 2026-11-14): 4 across on computers, 2 x 2 on tablets, never a lonely card */
.grid.three.find { grid-template-columns: repeat(3, minmax(0, 1fr)); }  /* 3 cards since the ALTOS card left (2026-11-20) */
@media (max-width: 1024px) { .grid.three.find { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 640px) { .grid.three.find { grid-template-columns: 1fr; } }
.grid > *:nth-child(5n+1) { --c: var(--gold); --ci: var(--gold-ink); }
.grid > *:nth-child(5n+2) { --c: var(--blue); --ci: var(--blue-ink); }
.grid > *:nth-child(5n+3) { --c: var(--green); --ci: var(--green-ink); }
.grid > *:nth-child(5n+4) { --c: var(--coral); --ci: var(--coral-ink); }
.grid > *:nth-child(5n+5) { --c: var(--violet); --ci: var(--violet-ink); }
.card { min-width: 0; position: relative; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 24px 26px; display: flex; flex-direction: column; box-shadow: var(--shadow); }
.card::before { content: ""; position: absolute; left: 26px; right: 26px; top: -1px; height: 3px; border-radius: 0 0 3px 3px; background: var(--c, var(--gold)); }
.card .meta { font-size: 14.1185px; line-height: 1.45; color: var(--muted); margin-bottom: 10px; }
.card p { margin: 8px 0 0; }
.card ul { padding-left: 20px; margin: 10px 0 0; }
.card li { margin: 4px 0; }
.card li::marker { color: var(--ci, var(--muted)); }
.card .foot { margin-top: auto; padding-top: 18px; }
/* Certificate picture on each certificate card; tap to see it full screen */
.cert-thumb { display: block; margin: 4px 0 14px; border: 1px solid var(--line); line-height: 0; overflow: hidden; cursor: zoom-in; }
.cert-thumb img { width: 100%; height: auto; display: block; transition: transform .2s; }
.cert-thumb:hover img { transform: scale(1.03); }
.cert-view { border: 0; padding: 0; background: transparent; max-width: min(96vw, 1100px); width: 100%; overflow: visible; }
.cert-view::backdrop { background: rgba(7, 22, 49, .95); }
.cert-view img { width: 100%; height: auto; display: block; background: #fff; max-height: 82vh; object-fit: contain; }
.cert-view .cert-close:not(.btn) { position: absolute; top: -40px; right: 0; background: none; border: 0; color: #fff; font-size: 30px; line-height: 1; cursor: pointer; padding: 4px 8px; }
.cert-bar { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 10px; }
.cert-bar a { color: #fff; font-weight: 600; }
.cert-bar .btn.ghost { color: #fff; border-color: rgba(255,255,255,.4); background: transparent; cursor: pointer; font-family: inherit; }
.card .foot a:not(.btn) { color: var(--ci, var(--blue-ink)); }

/* Home: ALTOS feature */
.card.feature { flex-direction: row; gap: 18px; padding: 32px; align-items: center; }
.card.feature::before { background: var(--rainbow); }
.feature-art { flex: none; width: 190px; }
.feature-cover { display: block; width: 100%; border-radius: 4px 10px 10px 4px; box-shadow: 0 18px 36px -18px rgba(11, 42, 99, .6); }
.feature-body { min-width: 0; display: flex; flex-direction: column; }
.feature-body h3 { font-size: 1.4623rem; }
.feature .foot { padding-top: 22px; display: flex; flex-wrap: wrap; gap: 8px; }  /* Explore ALTOS + Try the demo (2026-11-19) */
.altos-hero .demo-cta { margin: 18px 0 6px; }
.altos-hero .demo-cta + .muted { text-align: left; hyphens: none; -webkit-hyphens: none; }
.feature-art.wide { width: 23%; max-width: 220px; }
.feature-shot { display: block; width: 100%; height: auto; border-radius: 0;  /* square (90-degree) corners, Butch 2026-11-04 */  border: 1px solid var(--line); box-shadow: 0 18px 36px -18px rgba(11, 42, 99, .5); }
@media (max-width: 640px) { .card.feature { flex-direction: column; align-items: flex-start; padding: 24px; } .feature-art { display: none; } .feature-art.wide { display: block; width: 50%; max-width: none; } .card.feature { gap: 14px; } }  /* phones: label sits half as far under the ALTOS picture */
@media (max-width: 640px) {  /* phones: ALTOS picture on the left, only the label beside it on the right; tags and button below (Butch 2026-11-07) */
  .card.feature { display: grid; grid-template-columns: 46% 1fr; grid-template-areas: "art eye" "tags tags" "foot foot"; column-gap: 12px; row-gap: 0; align-items: start; }
  .card.feature .feature-art.wide { grid-area: art; width: 100%; align-self: center; }
  .card.feature .feature-body { display: contents; }
  .card.feature .eyebrow { grid-area: eye; align-self: center; margin: 0; letter-spacing: .1em; text-align: left; }
  .card.feature .feature-body h3 { display: none; }  /* phones: only the label beside the picture (Butch 2026-11-07) */
  .card.feature .tags { grid-area: tags; margin-top: 14px; }
  .card.feature .foot { grid-area: foot; }
}

/* The ALTOS wordmark: one colour per letter, as on the cover */
.wordmark { font-family: var(--font-display); font-weight: 800; letter-spacing: 0.01em; }
.wordmark .l0 { color: var(--gold); } .wordmark .l1 { color: var(--blue); } .wordmark .l2 { color: var(--green); }
.wordmark .l3 { color: var(--coral); } .wordmark .l4 { color: var(--violet); }
.card .wordmark .l0 { color: var(--gold-ink); } .card .wordmark .l1 { color: var(--blue-ink); } .card .wordmark .l2 { color: var(--green-ink); }
.card .wordmark .l3 { color: var(--coral-ink); } .card .wordmark .l4 { color: var(--violet-ink); }

.tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 16px; }
.tag { font-size: 13.1101px; padding: 4px 11px; border-radius: 999px; font-weight: 500; color: var(--text); background: var(--bg); border: 1px solid var(--line); }
.hero .tag, .altos-hero .tag { color: var(--on-navy); background: rgba(255, 255, 255, .07); border-color: rgba(255, 255, 255, .16); }

details { margin-top: 12px; font-size: 15.127px; }
summary { cursor: pointer; color: var(--muted); font-weight: 600; }
details ul { color: var(--muted); }
.badge { display: inline-block; font-size: 11.5973px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; padding: 3px 9px; border-radius: 6px; color: var(--ci, var(--gold-ink)); background: color-mix(in srgb, var(--c, var(--gold)) 18%, transparent); }
.badge.spec { background: transparent; border: 1.5px solid currentColor; }

/* About */
.timeline { position: relative; padding-left: 30px; }
.timeline::before { content: ""; position: absolute; left: 7px; top: 8px; bottom: 8px; width: 3px; border-radius: 3px; background: linear-gradient(var(--gold), var(--green), var(--violet)); }
.timeline .item { margin-bottom: 20px; position: relative; }  /* 30% closer (was 28px) */
.timeline .item:last-child { margin-bottom: 0; }
.timeline + .two { margin-top: 0; }
.two + h2 { margin-top: 20px; }  /* About: Skills closer (31px, -25%, then -15%) */
@media (max-width: 1024px) { .two + h2 { margin-top: 17px; } }  /* tablet: was 26px */
@media (max-width: 640px) { .two + h2 { margin-top: 12px; } }  /* phone: gap under the Eligibilities list 37px -> 27px */  /* Education sits about half as far under the timeline: only its normal heading space remains */
.timeline .item::before { content: ""; position: absolute; left: -30px; top: 6px; width: 17px; height: 17px; border-radius: 50%; background: var(--surface); border: 4px solid var(--gold); }
.timeline .item:nth-child(2)::before { border-color: var(--green); }
.timeline .item:nth-child(3)::before { border-color: var(--violet); }
.timeline .item:nth-child(4)::before { border-color: var(--coral); }
.timeline .item:nth-child(5)::before { border-color: var(--blue); }
.timeline ul { margin: 8px 0 0; padding-left: 20px; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 36px; }
.two > * { min-width: 0; }
@media (max-width: 760px) { .two { grid-template-columns: 1fr; } .timeline + .two { row-gap: 7px; } }  /* About: Eligibilities half as far under Education when stacked (58px -> 29px) */
table { width: 100%; border-collapse: collapse; font-size: 15.127px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); overflow: hidden; box-shadow: var(--shadow); }
td { padding: 14px 16px; border-bottom: 1px solid var(--line); vertical-align: top; overflow-wrap: anywhere; line-height: 1.45; }
tr:last-child td { border-bottom: 0; }
td:last-child { white-space: nowrap; color: var(--muted); text-align: right; font-variant-numeric: tabular-nums; }

/* ALTOS page */
.altos-hero { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 48px; align-items: center; padding: clamp(28px, 5.5vw, 64px); }
.altos-hero .big-wordmark { font-size: clamp(1.9049rem, 6.1629vw, 3.4737rem); line-height: 1; margin: 0; letter-spacing: 0.02em; }
.subtitle { font: 600 1.3109rem/1.35 var(--font-display); margin: 10px 0 18px; color: var(--on-navy); text-align: left; }  /* a title line: never stretched by justify */
/* one solid navy, top to bottom; ALTOS title and text (no ring or book) */
.altos-hero { background: var(--navy-deep); grid-template-columns: 1fr; }

blockquote { margin: 28px 0 0; padding: 16px 20px 16px 52px; }
blockquote::before { content: "\\201C"; position: absolute; left: 16px; top: 10px; font: 800 2.521rem/1 var(--font-display); color: var(--gold); }
blockquote p { margin: 0 0 6px; font: 500 clamp(1.1093rem, 2.4203vw, 1.4118rem)/1.5 var(--font-display); color: var(--on-navy); }
blockquote footer { font-size: 12.6058px; font-weight: 600; text-transform: uppercase; letter-spacing: .16em; color: var(--gold); }
@media (max-width: 560px) { blockquote { padding: 36px 16px 14px; } blockquote::before { left: 14px; top: 6px; } }

.forms { margin-top: auto; padding-top: 14px; font-size: 13.1101px; font-weight: 700; letter-spacing: .05em; color: var(--ci); }

ol.principles { list-style: none; counter-reset: p; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
@media (max-width: 700px) { ol.principles { grid-template-columns: 1fr; } }
ol.principles li { counter-increment: p; display: grid; grid-template-columns: 46px minmax(0, 1fr); column-gap: 16px; padding: 18px 20px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); }
ol.principles li::before { content: counter(p); grid-row: span 2; width: 46px; height: 46px; border-radius: 12px; display: grid; place-content: center; font: 700 1.1597rem var(--font-display); color: var(--navy-deep); background: var(--c); }
ol.principles li:nth-child(5n+1) { --c: var(--gold); } ol.principles li:nth-child(5n+2) { --c: var(--blue); }
ol.principles li:nth-child(5n+3) { --c: var(--green); } ol.principles li:nth-child(5n+4) { --c: var(--coral); }
ol.principles li:nth-child(5n+5) { --c: var(--violet); }
ol.principles li b { font-family: var(--font-display); font-weight: 600; }
ol.principles li span { color: var(--muted); font-size: 15.127px; line-height: 1.5; margin-top: 2px; }

.card.book { flex-direction: row; gap: 36px; align-items: center; padding: 32px; --c: var(--violet); --ci: var(--violet-ink); }
.card.book::before { background: var(--rainbow); }
.card.book > div:last-child { min-width: 0; }
.card.book h3 { margin-top: 12px; font-size: 1.4118rem; }
.book-cover { flex: none; width: 230px; border-radius: 4px 10px 10px 4px; box-shadow: 0 24px 44px -20px rgba(11, 42, 99, .65); }
/* phones: small cover on the left, badge + title + subtitle on its right; blurb and button below, full width */
@media (max-width: 640px) {
  .card.book { display: grid; grid-template-columns: 112px minmax(0, 1fr); column-gap: 14px; row-gap: 0; align-items: start; padding: 20px 12px; }
  .card.book > div:last-child { display: contents; }
  .card.book .book-link { grid-column: 1; grid-row: 1 / span 3; align-self: start; }
  .book-cover { width: 112px; }
  .card.book .badge, .card.book h3, .card.book .muted { grid-column: 2; justify-self: start; }
  .card.book .badge { white-space: normal; }
  .card.book h3 { margin: 8px 0 4px; text-align: left; hyphens: manual; }
  .card.book .muted { margin: 0; text-align: left; }
  .card.book > div:last-child > p:not(.muted), .card.book .btn { grid-column: 1 / -1; justify-self: start; }
  .card.book > div:last-child > p:not(.muted) { margin-top: 16px; justify-self: stretch; }
}
.motto { text-align: center; margin-top: 56px; font: 600 1.3109rem var(--font-display); color: var(--muted); }
.motto em { font-style: normal; }

/* Projects: ALTOS as the mother system, subsystems branching below */
.family { margin-top: 36px; }
#altos { scroll-margin-top: 80px; }
#blog-cats { scroll-margin-top: 72px; }  /* /blog/#cat-... topic links land on the category button below the sticky top bar */  /* /#altos (old Projects link) lands with the heading below the sticky top bar */
#english-exam-vocabulary { scroll-margin-top: 96px; }  /* Home "Practice English vocabulary" link lands with the heading below the sticky top bar */
@media (max-width: 1024px) { #english-exam-vocabulary { scroll-margin-top: 130px; } }
.node { position: relative; min-width: 0; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 22px 24px; box-shadow: var(--shadow); }
.node h3 { margin: 12px 0 4px; }
.node p { margin: 10px 0 0; color: var(--muted); font-size: 15.6312px; line-height: 1.5; }
.node-head { display: flex; align-items: center; justify-content: space-between; gap: 10px 12px; flex-wrap: wrap; }
.code { font: 800 1.3614rem/1.15 var(--font-display); letter-spacing: .06em; color: var(--ci, var(--text)); }
.status { font-size: 12.1016px; font-weight: 600; letter-spacing: .04em; padding: 3px 10px; border-radius: 999px; color: var(--muted); border: 1.5px dashed var(--line); }
.status.live { color: var(--navy-deep); background: var(--green); border: 0; }
.node.mother { max-width: 620px; margin: 0 auto; border: 0; color: var(--on-navy);
               background: radial-gradient(130% 120% at 15% 0%, #1d4b98 0%, var(--navy) 55%, var(--navy-deep) 100%); }
.node.mother .code { font-size: 1.6135rem; }
.node.mother { padding-top: 17.6px; }
.node.mother h3 { color: var(--on-navy); margin-top: 6px; }
.node.mother p { color: var(--on-navy-muted); }
.branch { position: relative; height: 48px; }
.branch::before { content: ""; position: absolute; left: 50%; top: 0; height: 50%; border-left: 2px solid var(--line); }
.branch::after { content: ""; position: absolute; left: 25%; right: 25%; top: 50%; height: 50%; border: 2px solid var(--line); border-bottom: 0; border-radius: 10px 10px 0 0; }
.children { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
.children > :nth-child(1) { --c: var(--green); --ci: var(--green-ink); }
.children > :nth-child(2) { --c: var(--coral); --ci: var(--coral-ink); }
.node.child { border-top: 3px solid var(--c); }
.children.compact { margin-top: 18px; }
@media (max-width: 700px) {
  .children { grid-template-columns: 1fr; }
  .branch { height: 28px; } .branch::before { height: 100%; } .branch::after { display: none; }
}

/* Justified paragraphs (Butch's choice), with hyphenation to keep word spacing even */
main p { text-align: justify; -webkit-hyphens: auto; hyphens: auto; text-wrap: pretty; }

/* Screen sizes: phones up to 640px, tablets 641-1024px, computers above that. */
/* Tablets: three cards per row so lists don't end with a lonely card, and a roomier page edge. */
@media (min-width: 641px) and (max-width: 1024px) {
  .wrap { padding-left: max(28px, env(safe-area-inset-left, 0px)); padding-right: max(28px, env(safe-area-inset-right, 0px)); }
  .grid, .grid.four { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
  .grid.one { grid-template-columns: 1fr; }
  .card { padding: 22px 22px; }
  .card::before { left: 22px; right: 22px; }
  h2, main .section-head { margin-top: 26px; }
}
/* Phones: all six menu links visible, bigger tap targets, tighter spacing. Text stays justified (Butch's choice). */
@media (max-width: 640px) {
  main { padding: 12px 0 64px; }
  main .wrap { padding-left: max(10px, env(safe-area-inset-left, 0px)); padding-right: max(10px, env(safe-area-inset-right, 0px)); }  /* phones, all pages: less empty space at the sides (was 20px) */
  .hero .lead { margin-top: 18.15px; }  /* phones: photo-to-intro gap cut 40%, then 10% more (24.1 -> 13px) */
  main h2 + p, h2 + .muted { margin-top: 10px; }  /* phones: text a little closer under each heading bar */
  main h2 + :not(p, .muted) { margin-top: 16px; }
  main .post p { text-align: justify; }  /* stronger than a later left-align rule for blog posts: keep them justified on phones */
  h2, main .section-head { margin-top: 22px; }  /* phones: 52px halved, then 15% less */
  header.site .wrap { row-gap: 0; padding-top: 8px; padding-bottom: 5px; min-height: 0; }  /* navy strip under the menu so the gold line shows clear of the rainbow */
  nav { width: 100%; justify-content: space-between; overflow: visible; }
  nav a { padding: 6px 2px 2px; line-height: 1.2; font-size: clamp(11.6924px, 4.04vw, 16.2475px); }  /* menu sits close under the photo; gold/rainbow line nearly touches the words */
  .fs svg { width: 27px; height: 27px; }
  .fs { width: 34px; height: 34px; left: max(14px, env(safe-area-inset-left, 0px)); bottom: calc(2px + env(safe-area-inset-bottom, 0px)); }
  nav { order: 2; }
  .grid, .grid.three, .grid.four { grid-template-columns: 1fr; gap: 14px; }
  .card { padding: 20px 12px; }  /* text 22px from the screen edge (was 40px) */
  .card::before { left: 12px; right: 12px; }
  .card.feature { padding: 22px 12px; }
  .btns { margin-top: 24px; }
  .btn { padding: 13px 20px; }
  .hero { padding: 20px 6px 18.95px; }
  .hero .btns { margin-top: 17.5px; }  /* phones: navy above and below the buttons 10% less, three times (24 -> 17.5, 26 -> 18.95) */  /* phones: name nearly touches the top of the navy box; text 6px from its sides */
  main .wrap > .hero:first-child { margin: -12px -10px 0; padding-left: 12px; padding-right: 12px; }  /* phones: Home navy box right under the top bar and edge to edge (Butch) */
  /* the three hero buttons share one line */
  .hero .btn { flex: 0 0 auto; text-align: center; white-space: nowrap; padding: 11px 2.3vw; font-size: clamp(11.0931px, 3.3279vw, 15.127px); }
  @media (max-width: 360px) { .hero { padding: 20px 6px 17.5px; } .hero { --bgap: 6px; } }
  td { padding: 12px 14px; }
  .stat { padding: 10px 14px 8px; gap: 4px; }
  .stat b { font-size: 1.3312rem; }
  .stat span { font-size: 13.6143px; }
}
/* Large computer screens: let the page breathe a little wider. */
@media (min-width: 1440px) { :root { --max: 1200px; } }

footer.site { padding: 32px 0; color: var(--on-navy-muted); font-size: 15.6873px; background: var(--navy-deep); }
footer.site::before { content: none; }  /* plain navy footer, no rainbow line (Butch 2026-11-09) */
footer.site a { color: var(--on-navy); }
/* Product screenshot */
figure.screenshot { margin: 28px 0 8px; }
figure.screenshot img { display: block; width: 100%; height: auto; border-radius: 14px; border: 1px solid var(--line); box-shadow: 0 18px 40px -18px rgba(11, 42, 99, .45); }
figure.screenshot figcaption { margin-top: 10px; font-size: 14.1185px; color: var(--muted); text-align: center; }
.note { margin-top: 28px; font-size: 14.1185px; }
.thanks { margin: 18px 0 0; padding: 14px 18px; border-left: 4px solid var(--gold); border-radius: var(--radius); background: color-mix(in srgb, var(--gold) 12%, transparent); }
.thanks p { margin: 0; }
.thanks .thanks-label { margin-bottom: 4px; font-size: 12.6058px; font-weight: 700; text-transform: uppercase; letter-spacing: .14em; color: var(--gold-ink); }
@media (max-width: 640px) { .thanks { padding: 12px 12px; } }
figure.diagram img { background: #fff; padding: clamp(10px, 3vw, 28px); box-sizing: border-box; }

.section-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 8px 20px; flex-wrap: wrap; margin-top: 31px; }
.section-head h2 { margin: 0; }
.section-head .more { font-size: 15.127px; padding-bottom: 10px; }
.section-head + .grid { margin-top: 24px; }
.card.focus h3 { margin: 0; color: var(--ci); }

.post { margin-top: 56px; padding-top: 8px; scroll-margin-top: 90px; }
.post h2 { margin-top: 6px; }
.post .lead { margin-top: 18px; }
.post-index { margin-top: 28px; }
.post-index ul { list-style: none; padding: 0; margin: 4px 0 0; }
.post-index li { margin: 8px 0; }
.card.empty { margin-top: 28px; }
.card.empty h3 { margin: 0; }
.post h3 { margin: 18px 0 4px; font-size: 1.2606rem; }  /* blog headings: space above halved (was 36px), all screens */
.post h3 + p { margin-top: 11.7px; }  /* text under a blog heading: 15.3px, -15%, then -10% more, all screens */
.post figure { margin: 28px 0; }
.post figure:has(+ h3) { margin-bottom: 18px; }  /* a heading after a picture: same halved gap (was 36px) */
.post .ask { margin-top: 28px; padding: 16px 20px; border-radius: var(--radius); background: color-mix(in srgb, var(--gold) 14%, transparent); }
.post figure.small { max-width: 440px; margin-left: auto; margin-right: auto; }
.post figure.medium { max-width: 600px; margin-left: auto; margin-right: auto; }
.post figure.half { width: 75%; max-width: 450px; margin-left: auto; margin-right: auto; }  /* 25% smaller than medium, all screens */
.post .cta { margin: 18px 0; text-align: center; }  /* button link inside a post */
.post .point { padding-left: 16px; border-left: 3px solid var(--gold); }
.post .source { margin: 4px 0 0; font-size: 0.8571rem; text-align: left; hyphens: manual; }  /* Sources links nearly touching (was 28px apart), all screens */
.post h3 + .source { margin-top: 11.7px; }  /* first source: same gap as other text under a heading */
.post .point b { color: var(--text); }
.blog-col { max-width: 820px; margin: 0 auto; }
.blog-col .lead { max-width: none; }
.post { position: relative; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); padding: 36px 44px 40px; margin-top: 40px; }
.post::before { content: ""; position: absolute; left: 44px; right: 44px; top: -1px; height: 4px; border-radius: 0 0 4px 4px; background: var(--rainbow); }
.post > .meta { margin: 0; }
.post > :last-child { margin-bottom: 0; }
@media (max-width: 640px) { .post { padding: 24px 12px 28px; } .post::before { left: 12px; right: 12px; } }  /* phones: with the 10px page edge, post text sits 22px from the screen (was 40px) */
/* Tutorials: Python for Treasury Work */
.lesson-list { display: grid; gap: 18px; margin-top: 28px; }
.lesson-list > :nth-child(5n+1) { --c: var(--gold); --ci: var(--gold-ink); }
.lesson-list > :nth-child(5n+2) { --c: var(--blue); --ci: var(--blue-ink); }
.lesson-list > :nth-child(5n+3) { --c: var(--green); --ci: var(--green-ink); }
.lesson-list > :nth-child(5n+4) { --c: var(--coral); --ci: var(--coral-ink); }
.lesson-list > :nth-child(5n+5) { --c: var(--violet); --ci: var(--violet-ink); }
.card.lesson { color: inherit; font-weight: 400; transition: transform .15s ease; }
a.card.lesson:hover { text-decoration: none; transform: translateY(-2px); }
.card.lesson .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; }
.card.lesson h3 { margin: 0; font-size: 1.2101rem; }
.card.lesson.mini h3 { font-size: 1.0589rem; line-height: 1.4; margin-bottom: 14px; }
.card.lesson .go { margin-top: auto; padding-top: 14px; font-size: 14.6227px; font-weight: 600; color: var(--ci); }
.card.lesson.upcoming { box-shadow: none; background: transparent; border-style: dashed; }
.card.lesson.upcoming .go { color: var(--muted); font-weight: 500; }
.badge.soon { color: var(--muted); background: transparent; border: 1.5px dashed var(--line); }
.card.setup { margin-top: 24px; border-left: 4px solid var(--green); --c: var(--green); }
.card.setup p { margin: 0; }
.card.setup.pledge { margin-top: 12px; border-left-color: var(--gold); --c: var(--gold); }
.lesson-page .checked { margin: -6px 0 12px; font-size: 14.6227px; font-weight: 600; color: var(--green-ink); }
@media (prefers-reduced-motion: reduce) { .card.lesson { transition: none; } a.card.lesson:hover { transform: none; } }

.lesson-page { max-width: 820px; margin: 0 auto; }
.lesson-page .crumb { display: inline-block; margin-bottom: 22px; font-size: 15.127px; }
.lesson-page h1.lesson-title { font-size: clamp(1.5128rem, 3.4064vw, 2.2074rem); }
.lesson-page .lead { max-width: none; }
.lesson-page h2 { margin-top: 26px; }  /* tutorial headings: space above halved (was 52px), all screens */
.card.learn { margin-top: 28px; --c: var(--blue); --ci: var(--blue-ink); }
.card.learn .eyebrow { margin: 0; color: var(--blue-ink); }
.lesson-page .point { padding-left: 16px; border-left: 3px solid var(--gold); }
.lesson-page .point code, .lesson-page p code { font: 600 0.88em/1.4 ui-monospace, "SF Mono", Menlo, Consolas, monospace; color: var(--violet-ink); background: color-mix(in srgb, var(--violet) 12%, transparent); padding: 1px 6px; border-radius: 5px; overflow-wrap: anywhere; }
.lesson-page .tip { padding: 14px 18px; border-radius: var(--radius); background: color-mix(in srgb, var(--gold) 14%, transparent); }
.lesson-page .tip b { color: var(--gold-ink); }
.card.try { margin-top: 18px; --c: var(--green); border-left: 4px solid var(--green); }
.card.try .eyebrow { margin: 0; color: var(--green-ink); }
.lesson-nav { display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-top: 52px; padding-top: 22px; border-top: 1px solid var(--line); font-size: 15.127px; }

/* Code boxes: navy like the ALTOS screens, ALTOS colours for the syntax */
.codebox { margin: 18px 0; border-radius: var(--radius); overflow: hidden; background: #0b2149; border: 1px solid #1b3a72; box-shadow: var(--shadow); }
.codebox figcaption { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 8px 10px 8px 16px; background: #12397f; color: #b9c8e6; font-size: 13.1101px; }
.codebox .fname { font: 600 13.1101px ui-monospace, "SF Mono", Menlo, Consolas, monospace; color: #eef3ff; overflow-wrap: anywhere; }
.codebox .actions { display: flex; gap: 6px; flex: none; }
.codebox button, .codebox .actions a { font: 600 12.6058px var(--font-body); color: #eef3ff; background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .18); border-radius: 7px; padding: 4px 11px; cursor: pointer; }
.codebox button:hover, .codebox .actions a:hover { background: rgba(255, 255, 255, .16); text-decoration: none; }
.codebox pre { margin: 0; padding: 16px 18px; overflow-x: auto; color: #e8edf7; font: 15.127px/1.6 ui-monospace, "SF Mono", Menlo, Consolas, monospace; tab-size: 4; }
.codebox code { font: inherit; }
.codebox .k { color: #c9a7ff; font-weight: 600; } .codebox .s { color: #3ddc97; } .codebox .c { color: #8ea3c9; font-style: italic; }
.codebox .n { color: #f6c453; } .codebox .b { color: #6fa8f0; } .codebox .f { color: #ff8a80; }
.codebox.data pre { color: #f6e3b0; }
.codebox.output { background: #071936; }
.codebox.output figcaption { background: #0b2a63; border-bottom: 1px solid #1b3a72; }
.codebox.output pre { color: #cfe8d9; }
@media (max-width: 640px) { .codebox pre { font-size: 13.4462px; padding: 14px; } .lesson-nav { font-size: 14.1185px; } }
/* Lesson extras: line by line, steps, terminal, answers, glossary */
.lesson-page .line { margin: 14px 0; padding-left: 16px; border-left: 3px solid var(--blue); }
.lesson-page .line code { display: block; width: fit-content; max-width: 100%; overflow-x: auto; white-space: pre; font: 600 0.86em/1.5 ui-monospace, "SF Mono", Menlo, Consolas, monospace; color: var(--violet-ink); background: color-mix(in srgb, var(--violet) 12%, transparent); padding: 3px 8px; border-radius: 6px; }
.lesson-page .line p { margin: 6px 0 0; }
.lesson-page ol.steps { padding-left: 22px; }
.lesson-page ol.steps li { margin: 8px 0; padding-left: 4px; text-align: justify; -webkit-hyphens: auto; hyphens: auto; }
.lesson-page ol.steps li::marker { color: var(--gold-ink); font-weight: 700; }
.codebox.terminal pre { color: #cfe8d9; }
details.answer { margin: 14px 0 0; font-size: inherit; }
details.answer > summary { display: inline-block; padding: 8px 16px; border-radius: 10px; border: 1.5px solid var(--green); color: var(--green-ink); background: var(--surface); }
details.answer > summary:hover { background: color-mix(in srgb, var(--green) 12%, transparent); }
details.answer[open] > summary { margin-bottom: 4px; }
.word-index { display: flex; flex-wrap: wrap; gap: 6px; margin: 14px 0 0; text-align: left; }
.word-index .tag { text-decoration: none; }
.word-index .tag:hover { border-color: var(--gold); }
.glossary { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 420px), 1fr)); gap: 14px; margin: 20px 0 0; }
.glossary dt { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; font: 600 1.15rem var(--font-display); color: var(--violet-ink); }
.glossary .word-lesson { flex: none; font: 500 13.1101px var(--font-body); color: var(--blue-ink); text-decoration: none; }
.glossary .word-lesson:hover { text-decoration: underline; }
.glossary .term { min-width: 0; padding: 16px 18px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); scroll-margin-top: 80px; }
.glossary .term:target { border-color: var(--gold); box-shadow: 0 0 0 2px color-mix(in srgb, var(--gold) 35%, transparent); }
.glossary dd { margin: 6px 0 0; }
.glossary dd p { margin: 8px 0 0; text-align: justify; -webkit-hyphens: auto; hyphens: auto; }
.glossary dd .word-why b { color: var(--green-ink); }
.glossary dd .codebox { margin: 12px 0 0; }
.glossary dd .codebox pre { font-size: 14.1185px; padding: 12px 14px; }
.glossary dd .word-after { color: var(--muted); font-size: 15.127px; }
/* Treasury Glossary (/glossary/) and the term links in posts and notes (Butch 2026-12-02) */
.gl-jump { margin: 14px 0 0; }
.gl-letters { gap: 4px; margin: 0; }
.gl-letters .tag { min-width: 30px; justify-content: center; text-align: center; }
.gl-page .gl-letter { margin-top: 26px; scroll-margin-top: 80px; font-size: 1.5rem; color: var(--gold-ink); }
.treasury-glossary { margin-top: 10px; }
.treasury-glossary .term { scroll-margin-top: 80px; }
.treasury-glossary dt { justify-content: flex-start; flex-wrap: wrap; }
.gl-abbr { font: 700 12.5px var(--font-body); letter-spacing: .04em; padding: 2px 8px; border-radius: 999px; color: var(--blue-ink); border: 1px solid color-mix(in srgb, var(--blue-ink) 40%, var(--line)); }
.treasury-glossary dd .gl-law, .treasury-glossary dd .gl-see { color: var(--muted); font-size: 15.127px; text-align: left; }
.treasury-glossary dd .gl-law b, .treasury-glossary dd .gl-see b, .treasury-glossary dd .gl-more b { color: var(--text); }
.treasury-glossary dd .gl-more { text-align: left; font-size: 15.127px; }
.gl-note { margin-top: 26px; }
.gl-page .checked { text-align: left; }
a.gl-term, a.gl-term:hover { color: inherit; font-weight: inherit; text-decoration: none; } /* no dotted line (Butch 2026-12-03); still links to /glossary/ */
@media (max-width: 640px) { .glossary .term { padding: 14px 12px; } .glossary dd .codebox pre { font-size: 13.1101px; padding: 12px; } }
.gl-faq { margin-top: 22px; text-align: left; font-weight: 600; }
/* Popular treasury topics box on the Blog page (proposed 2026-12-03) */
.popular-box { position: relative; margin: 18px 0 20px; padding: 18px 20px 14px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); }
.popular-box::before { content: ""; position: absolute; left: -1px; right: -1px; top: -1px; height: 4px; background: var(--rainbow); border-radius: var(--radius) var(--radius) 0 0; }
.popular-box .pop-title { margin: 2px 0 10px; font-size: 1.18rem; color: var(--text); }
.pop-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }
.pop-list a { display: flex; align-items: flex-start; gap: 12px; padding: 9px 4px; color: var(--text); text-decoration: none; border-top: 1px solid var(--line); }
.pop-list li:first-child a { border-top: 0; }
.pop-list a:hover b { color: var(--blue-ink); }
.pop-num { flex: none; width: 30px; height: 30px; border-radius: 50%; display: grid; place-content: center; font: 700 15px var(--font-display); color: var(--gold); background: var(--navy-deep); }
.pop-list b { display: block; font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
.pop-meta { display: block; margin-top: 3px; font-size: 13.5px; color: var(--muted); }
.popular-box .pop-more { margin: 8px 0 0; padding-top: 10px; border-top: 1px solid var(--line); text-align: left; font-weight: 600; }
@media (min-width: 900px) { .pop-list { grid-template-columns: 1fr 1fr; column-gap: 24px; } .pop-list li:nth-child(2) a { border-top: 0; } }
@media (max-width: 640px) { .popular-box { padding: 16px 12px 12px; } .pop-num { width: 26px; height: 26px; font-size: 13.5px; } .pop-list b { font-size: 16px; } .pop-meta { font-size: 13px; } }
/* Treasury FAQ page (proposed 2026-12-03) */
.faq-jump { margin: 16px 0 4px; padding: 14px 18px; border-left: 4px solid var(--gold); background: color-mix(in srgb, var(--gold) 10%, transparent); }
.faq-toc { margin: 0; padding-left: 22px; }
.faq-toc li { margin: 5px 0; text-align: left; }
.faq-toc li::marker { color: var(--gold-ink); font-weight: 700; }
.faq-item { margin-top: 20px; padding: 16px 20px; background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--blue-ink); scroll-margin-top: 80px; }
.faq-page .faq-item:nth-of-type(5n+2) { border-left-color: var(--green-ink); } .faq-page .faq-item:nth-of-type(5n+3) { border-left-color: var(--coral-ink); }
.faq-page .faq-item:nth-of-type(5n+4) { border-left-color: var(--violet-ink); } .faq-page .faq-item:nth-of-type(5n+5) { border-left-color: var(--gold-ink); }
.faq-page h2.faq-q { margin: 0 0 8px; font-size: 1.2rem; line-height: 1.3; }
.faq-item p { margin: 8px 0 0; }
.faq-item .faq-law, .faq-item .faq-terms { text-align: left; font-size: 15.127px; color: var(--muted); }
.faq-item .faq-law b, .faq-item .faq-terms b, .faq-label b { color: var(--text); }
.faq-more { margin-top: 8px; }
.faq-more .faq-label { margin: 0; font-size: 15.127px; text-align: left; }
.faq-more ul { margin: 2px 0 0; padding-left: 20px; }
.faq-more li { margin: 3px 0; font-size: 15.127px; font-weight: 600; }
.faq-ask { margin-top: 24px; text-align: left; font-weight: 600; }
.faq-page .checked { text-align: left; }
@media (max-width: 640px) { .faq-item { padding: 14px 12px; } .faq-jump { padding: 12px 12px 12px 14px; } }

/* Blog categories: a small coloured label on each post, and filter pills above the posts */
.post > .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.cat { font-size: 13.4462px; font-weight: 600; letter-spacing: .02em; padding: 3px 10px; border-radius: 999px; }
.cat-blue { color: var(--blue-ink); background: color-mix(in srgb, var(--blue) 18%, transparent); }
.cat-green { color: var(--green-ink); background: color-mix(in srgb, var(--green) 18%, transparent); }
.cat-coral { color: var(--coral-ink); background: color-mix(in srgb, var(--coral) 18%, transparent); }
.cat-gold { color: var(--gold-ink); background: color-mix(in srgb, var(--gold) 18%, transparent); }
.cat-violet { color: var(--violet-ink); background: color-mix(in srgb, var(--violet) 18%, transparent); }
.cat-teal { color: var(--green-ink); background: color-mix(in srgb, var(--blue) 12%, color-mix(in srgb, var(--green) 14%, transparent)); }  /* Business Intelligence */
.cat-amber { color: var(--coral-ink); background: color-mix(in srgb, var(--gold) 16%, color-mix(in srgb, var(--coral) 12%, transparent)); }  /* Inside the Local Treasury */
.cat-navy { color: var(--bar-ink); background: color-mix(in srgb, var(--blue) 14%, transparent); }  /* Project Management */
.cat-indigo { color: var(--violet-ink); background: color-mix(in srgb, var(--blue) 12%, color-mix(in srgb, var(--violet) 12%, transparent)); }  /* Public Administration */
/* Blog category menu: a three-bar button with the chosen category and its count; it opens a vertical list. */
.blog-filters { margin-top: 26px; position: relative; max-width: 340px; }
.blog-filters > summary { list-style: none; display: flex; align-items: center; gap: 10px; cursor: pointer; padding: 10px 14px;
  background: var(--surface); border: 1px solid var(--line); color: var(--text); font-weight: 600; font-size: 16.0795px; }
.blog-filters > summary::-webkit-details-marker { display: none; }
.blog-filters > summary svg { width: 22px; height: 22px; flex: none; fill: none; stroke: var(--bar-ink); stroke-width: 2; stroke-linecap: round; }
.blog-filters > summary:hover, .blog-filters[open] > summary { border-color: var(--navy); }
.blog-filters > summary:focus-visible { outline: 2px solid var(--blue-ink); outline-offset: 2px; }
.blog-filters .cat-now { display: none; }
.blog-filters .count { font-weight: 500; color: var(--muted); margin-left: 6px; }
.blog-filters .cat-caret { margin-left: auto; color: var(--muted); transition: transform .15s; }
.blog-filters[open] .cat-caret { transform: rotate(180deg); }
.blog-filters .cat-list { display: flex; flex-direction: column; background: var(--surface); border: 1px solid var(--line); border-top: 0; }
.blog-filters input { position: absolute; opacity: 0; width: 1px; height: 1px; pointer-events: none; }
.blog-filters label { display: flex; justify-content: space-between; align-items: center; cursor: pointer; padding: 11px 14px;
  font-weight: 600; font-size: 16.0795px; color: var(--text); border-top: 1px solid var(--line); }
.blog-filters input:first-child + label { border-top: 0; }
.blog-filters label:hover { background: color-mix(in srgb, var(--navy) 6%, var(--surface)); }
.blog-filters input:checked + label { background: var(--surface); color: var(--bar-ink); font-weight: 700; box-shadow: inset 4px 0 0 var(--gold); }  /* white, not navy (Butch 2026-11-10) */
.blog-filters input:checked + label .count { color: var(--bar-ink); }
.blog-filters input:focus-visible + label { outline: 2px solid var(--blue-ink); outline-offset: -2px; }
@media (max-width: 640px) { .blog-filters { margin-top: 22px; max-width: none; } }
.post > .meta .dot { margin: 0 -4px; }
.post > .meta { font-size: 15.6873px; }
.post h1 { font-size: clamp(1.5128rem, 3.4064vw, 2.2074rem); line-height: 1.15; margin: 18px 0 0; }
.blog-col > .back { display: inline-block; margin-top: 8px; font-weight: 600; font-size: 16.8078px; }
.blog-col > .back + .post { margin-top: 20px; }

/* Blog list: one card per post, linking to the post's own page */
.post-list { margin-top: 24px; display: grid; gap: 18px; }
.post-card { position: relative; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); padding: 26px 32px 24px; scroll-margin-top: 90px; transition: border-color .15s, transform .15s; }
.post-card:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); transform: translateY(-1px); }
.post-card .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; font-size: 15.6873px; }
.post-card .meta .dot { margin: 0 -4px; }
.post-card h2 { margin: 12px 0 0; font-size: clamp(1.4006rem, 2.9133vw, 1.6808rem); line-height: 1.25; }
.post-card h2::after { display: none; }
.post-card h2 a { color: var(--text); }
.post-card h2 a::before { content: ""; position: absolute; inset: 0; border-radius: var(--radius); }  /* whole card is clickable */
.post-card h2 a:hover { color: var(--blue-ink); }
.post-card .teaser { margin: 10px 0 0; color: var(--muted); text-align: justify; -webkit-hyphens: auto; hyphens: auto; }
.post-card .more { display: inline-block; margin-top: 12px; font-weight: 600; font-size: 16.8078px; }
@media (max-width: 640px) { .post-card { padding: 20px 20px 18px; } }

/* Follow, Heart, Like and Share buttons under each blog post and lesson */
.react { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 12.24px; }  /* 25%, 15%, then 40% closer to the post above (Butch, 2026-11-06) */
.react-btn { display: inline-flex; align-items: center; gap: 7px; padding: 9px 16px 9px 13px; border-radius: 999px; border: 1.5px solid var(--line); background: var(--surface); color: var(--text); font: 600 15.6873px var(--font-body); cursor: pointer; transition: border-color .15s, background .15s; --c: var(--blue-ink); --f: var(--blue); }
.react-btn[hidden] { display: none; }
.react-btn svg { width: 20px; height: 20px; fill: none; stroke: var(--c); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; transition: transform .2s; }
.react-heart { --c: var(--coral-ink); --f: var(--coral); }
.react-follow { --c: var(--green-ink); --f: var(--green); }
.react-follow[aria-pressed="true"] svg { fill: none; }
.react-follow[aria-pressed="true"] svg path:first-child { fill: var(--c); }
.react-share { --c: var(--muted); }
.react-btn:hover { border-color: var(--c); }
.react-btn:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
.react-btn[aria-pressed="true"] { border-color: var(--c); background: color-mix(in srgb, var(--f) 14%, var(--surface)); }
.react-btn[aria-pressed="true"] svg { fill: var(--c); transform: scale(1.1); }
.react-count { color: var(--muted); font-weight: 500; }
.react-count:empty { display: none; }
.react-btn:disabled { cursor: progress; }
.lesson-page .react ~ .lesson-nav { margin-top: 26px; }
/* Phones: the four buttons share one line; each icon sits in a circle with the word and count under it (Butch, 2026-11-06) */
@media (max-width: 640px) {
  .react { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 5px; align-items: start; }
  .react-btn, .react-btn[aria-pressed="true"] { flex-direction: column; align-items: center; gap: 0; padding: 2px 0; border: 0; border-radius: 0; background: none; font-size: 12.353px; line-height: 1.08; white-space: nowrap; }
  .react-btn svg { box-sizing: border-box; width: 42px; height: 42px; padding: 10px; margin-bottom: 1px; border-radius: 50%;  /* circle nearly touching its word (Butch, 2026-11-06) */ border: 1.5px solid var(--line); background: var(--surface); transition: border-color .15s, background .15s; }
  .react-btn:hover svg { border-color: var(--c); }
  .react-btn[aria-pressed="true"] svg { transform: none; border-color: var(--c); background: color-mix(in srgb, var(--f) 16%, var(--surface)); }
  .react-word, .react-count { text-align: center; }
  .react-count { font-size: 11.3692px; }
  .react ~ .post-steps { margin-top: 12px; }  /* Older/Newer post box close under the circles (Butch, 2026-11-06) */
  .lesson-page .react ~ .lesson-nav { margin-top: 12px; padding-top: 12px; }
}

/* Newer / older post links under a post */
.post-steps { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 32px; }
.post-steps a { display: flex; flex-direction: column; gap: 4px; padding: 16px 20px; border-radius: var(--radius); background: var(--surface); border: 1px solid var(--line); color: var(--text); }
.post-steps a:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
.post-steps .muted { font-size: 14.5667px; }
.post-steps b { font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
.post-steps .older { text-align: right; }
@media (max-width: 640px) { .post-steps { grid-template-columns: 1fr; } .post-steps .older { text-align: left; } .post-steps > span:empty { display: none; } .post-steps a { white-space: normal; padding: 14px 16px; font-size: inherit; line-height: inherit; } }  /* the top-menu phone rules for nav links made these one long line that ran off the screen */

/* The ALTOS Framework series (Butch 2026-11-11): series page, Blog page card, and the box under each series post */
.series-line { margin: 4px 0 0; font-size: 15.6873px; color: var(--muted); }
.series-line a { font-weight: 600; }
.series-banner { display: block; position: relative; margin-top: 22px; padding: 20px 24px 18px; background: var(--surface); color: var(--text); border: 1px solid var(--line); border-left: 5px solid var(--navy); border-radius: var(--radius); box-shadow: var(--shadow); }
.series-banner:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); border-left-color: var(--gold); }
.series-banner .eyebrow { margin: 0 0 6px; }
.series-name { display: block; font-family: var(--font-display); font-weight: 700; font-size: 1.3rem; line-height: 1.25; color: var(--text); }
.series-banner .series-tag { display: block; margin-top: 6px; color: var(--muted); }
.series-banner .more { display: inline-block; margin-top: 10px; font-weight: 600; font-size: 16.8078px; color: var(--blue-ink); }
.series-box { margin-top: 24px; padding: 20px 24px; background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--navy); border-radius: var(--radius); box-shadow: var(--shadow); }
.series-box .eyebrow { margin: 0 0 4px; }
.series-head { display: flex; flex-wrap: wrap; align-items: baseline; column-gap: 12px; }
.series-head .eyebrow { flex-basis: 100%; }
.series-head .muted { font-size: 14.5667px; }
.series-pn { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 14px; }
.series-pn > a, .series-pn > span.later { display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding: 12px 16px; border: 1px solid var(--line); border-radius: var(--radius); background: var(--bg); color: var(--text); }
.series-pn > a:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
.series-pn .muted { font-size: 14.5667px; }
.series-pn b { font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
.series-pn .next { align-items: flex-end; text-align: right; }
.series-pn .later { opacity: .8; }
.series-box > .more { display: inline-block; margin-top: 12px; font-weight: 600; font-size: 16.8078px; }
.series-page h1 { margin-bottom: 8px; }
.series-status { margin: 18px 0 0; padding: 10px 14px; background: color-mix(in srgb, var(--gold) 14%, var(--surface)); border-left: 4px solid var(--gold); font-weight: 600; text-align: left !important; }
ol.series-list { list-style: none; margin: 22px 0 0; padding: 0; display: grid; gap: 12px; }
ol.series-list li { display: grid; grid-template-columns: 44px minmax(0, 1fr); column-gap: 16px; padding: 18px 22px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); position: relative; }
ol.series-list li:not(.upcoming):hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
ol.series-list li:nth-child(5n+1) { --c: var(--gold); --ci: var(--gold-ink); }
ol.series-list li:nth-child(5n+2) { --c: var(--blue); --ci: var(--blue-ink); }
ol.series-list li:nth-child(5n+3) { --c: var(--green); --ci: var(--green-ink); }
ol.series-list li:nth-child(5n+4) { --c: var(--coral); --ci: var(--coral-ink); }
ol.series-list li:nth-child(5n+5) { --c: var(--violet); --ci: var(--violet-ink); }
ol.series-list .num { width: 44px; height: 44px; display: grid; place-items: center; border-radius: 50%; font: 700 1.15rem var(--font-display); color: var(--ci); background: color-mix(in srgb, var(--c) 18%, transparent); }
ol.series-list .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 14.5667px; }
ol.series-list h3 { margin: 8px 0 0; font-size: 1.15rem; line-height: 1.3; }
ol.series-list h3 a { color: var(--text); }
ol.series-list h3 a::before { content: ""; position: absolute; inset: 0; }  /* whole row is clickable */
ol.series-list h3 a:hover { color: var(--blue-ink); }
ol.series-list li p { margin: 6px 0 0; color: var(--muted); }
ol.series-list li.upcoming { background: color-mix(in srgb, var(--surface) 55%, var(--bg)); box-shadow: none; }
ol.series-list li.upcoming h3 { color: var(--muted); }
ol.series-list li.upcoming .num { filter: grayscale(.6); opacity: .75; }
.series-more { margin-top: 28px; }
.series-more h2 { margin-top: 0; }
.series-more .actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px; }
@media (max-width: 640px) {
  .series-banner, .series-box { padding: 16px 14px; }
  .series-pn { grid-template-columns: 1fr; gap: 8px; }
  .series-pn .next { align-items: flex-start; text-align: left; }
  .series-pn > span:empty { display: none; }
  ol.series-list li { grid-template-columns: 34px minmax(0, 1fr); column-gap: 10px; padding: 14px 12px; }
  ol.series-list .num { width: 34px; height: 34px; font-size: 1rem; }
}
"""

# One hide rule per category: when its pill is picked, cards from other categories hide.
from content import BLOG_CATEGORIES  # noqa: E402

CSS += "".join(
    f'.blog-col:has(#cat-{key}:checked)  .post-card:not([data-cat="{key}"]) {{ display: none; }}\n'
    for key, _, _ in BLOG_CATEGORIES
)
# The menu button names the chosen category ("All posts" until one is picked).
CSS += "".join(
    f'.blog-col:has(#cat-{key}:checked) .cat-now[data-k="{key}"] {{ display: inline; }}\n'
    for key in ["all"] + [k for k, _, _ in BLOG_CATEGORIES]
)

# About story: "View more" / "View less" read like links in the ALTOS violet, gold on hover
CSS += """
.story-toggle { display: none; background: none; border: 0; padding: 0; margin: 0; font: inherit; font-weight: 700; color: var(--violet-ink); cursor: pointer; white-space: nowrap; }
.story-toggle:hover { color: var(--gold-ink); text-decoration: underline; text-underline-offset: 3px; }
.story-toggle:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; border-radius: 6px; }
.story.js .story-toggle { display: inline; }
.story.js:not(.closed) #story-more-btn, .story.closed #story-rest, .story.closed ~ .story-extra { display: none; }
"""

CSS += """
/* swipe to the next / previous menu page on phones: the page slides out the way the finger went */
main { transition: transform .14s ease-in, opacity .14s ease-in; }
main.swipe-next { transform: translateX(-28%); opacity: 0; }
main.swipe-prev { transform: translateX(28%); opacity: 0; }
@media (prefers-reduced-motion: reduce) { main.swipe-next, main.swipe-prev { transform: none; } }
"""

# ALTOS book reader (/book/, was /projects/altos-book/)
CSS += """
.book-link { display: block; flex: none; }
.book-link:hover img { filter: brightness(1.05); }
.card.book .btn { margin-top: 6px; }
.crumb { display: inline-block; margin-bottom: 16px; font-size: 15.127px; }
.reader { margin: 22px auto 0; max-width: 580px; scroll-margin-top: 64px; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; }
.reader .page { position: relative; background: #fff; border: 1px solid var(--line); box-shadow: 0 18px 40px -18px rgba(11, 42, 99, .45); touch-action: pan-y pinch-zoom; }
.reader .page img { display: block; width: 100%; height: auto; pointer-events: none; -webkit-user-drag: none; }
.reader .shield { position: absolute; inset: 0; }
.reader .controls { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 12px; }  /* above the page, so Next stays in the same spot */
.reader .controls.bottom { margin: 14px 0 0; }  /* a second Previous/Next under the page, so a reader at the bottom of a page need not scroll back up */
.reader .controls .btn { background: var(--surface); color: var(--text); border-color: var(--line); cursor: pointer; font-family: inherit; }
.reader .controls .btn:hover:not(:disabled) { border-color: var(--gold); }
.reader .controls .btn:disabled { opacity: .4; cursor: default; transform: none; }
.reader .count { font-size: 15.127px; font-weight: 600; color: var(--muted); }
.reader-note { text-align: center; max-width: 560px; margin-left: auto; margin-right: auto; }
@media (max-width: 640px) { .reader { max-width: none; margin-left: -10px; margin-right: -10px; } .reader .page { border-left: 0; border-right: 0; } .reader .controls { padding: 0 10px; } .reader .controls .btn { padding: 10px 14px; } }  /* phones: page runs edge to edge, so the book text is as big as the screen allows */
@media print { .reader { display: none; } }  /* printing the page leaves out the book */
"""

CSS += """
.reader-request { max-width: 560px; margin: 26px auto 0; text-align: center; }
.reader-request h2 { margin-top: 0; }
.reader-request h2::after { margin-left: auto; margin-right: auto; }
.reader-request p { text-align: center; }
"""


# Computer screens only (wider than 1024px): every text size 2.5% larger
# (Butch, 2026-11-04). Phones and tablets keep the sizes above. The override
# rules are made from the stylesheet itself, so new font sizes are covered too.
DESKTOP_MIN_WIDTH = 1025
DESKTOP_TEXT_SCALE = 1.025


def _desktop_text_rules(css, scale):
    import re

    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    rules, stack, start = [], [], 0
    for i, ch in enumerate(css):
        if ch == "{":
            stack.append(css[start:i].strip())
            start = i + 1
        elif ch == "}":
            body, start = css[start:i], i + 1
            if not stack:
                continue
            selector = stack.pop()
            if selector.startswith("@") or not body.strip():
                continue
            # skip rules that only apply below computer width, or never on screen
            if any("max-width" in m or "print" in m for m in stack):
                continue
            rules.append((tuple(stack), selector, body))

    def bigger(size):
        num = re.fullmatch(r"([\d.]+)(px|rem)", size)
        if num:
            return f"{float(num[1]) * scale:.4f}".rstrip("0").rstrip(".") + num[2]
        if size.startswith(("clamp(", "min(", "max(", "calc(")):
            return f"calc({size} * {scale})"
        return None  # inherit, em, %: these follow their parent, which is already bigger

    out = []
    for media, selector, body in rules:
        size = None
        for decl in body.split(";"):
            prop, _, value = decl.partition(":")
            prop, value = prop.strip(), value.strip()
            if prop == "font-size":
                size = bigger(value)
            elif prop == "font":
                m = re.search(r"(?:^|\s)((?:clamp|min|max|calc)\([^;]*?\)|[\d.]+(?:px|rem))(?=/|\s)", value)
                if m:
                    size = bigger(m[1])
        if size:
            rule = f"{selector} {{ font-size: {size}; }}"
            for m in reversed(media):
                rule = f"{m} {{ {rule} }}"
            out.append(rule)
    return f"@media (min-width: {DESKTOP_MIN_WIDTH}px) {{\n" + "\n".join(out) + "\n}\n"


# Three-bar menu (Butch 2026-11-09, like a news site's phone menu): the top bar shows only the
# three-bar button; tapping it fills the screen with the navy menu, big links one under another,
# X at the top right. All screens. Without JavaScript the links simply show in the top bar.
CSS += """
header.site .wrap { min-height: 52px; padding-top: 0; padding-bottom: 0; justify-content: flex-start; flex-wrap: nowrap; }
.menu-btn { display: none; width: 44px; height: 44px; margin-left: -8px; padding: 0; place-content: center; cursor: pointer;
            background: transparent; border: 0; color: var(--bar-ink); }
html:not(.menu-js) header.site nav a { color: var(--text); }
.menu-btn svg, .menu-close svg { width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; }
.menu-btn:hover, .menu-btn:focus-visible { color: var(--gold-ink); }
.menu-close:hover, .menu-close:focus-visible { color: var(--gold); }
.menu-close { display: none; }
html.menu-js .menu-btn { display: grid; }
html.menu-js header.site #site-menu { display: none; }
html.menu-js.menu-open header.site #site-menu {
  display: flex; flex-direction: column; align-items: stretch; justify-content: flex-start; gap: 0; flex-wrap: nowrap;
  position: fixed; inset: 0; z-index: 50; margin: 0; width: auto; overflow-y: auto; overscroll-behavior: contain;
  padding: calc(84px + env(safe-area-inset-top, 0px)) max(28px, env(safe-area-inset-right, 0px)) 40px max(28px, env(safe-area-inset-left, 0px));
  background: var(--navy); }
html.menu-open, html.menu-open body { overflow: hidden; }
html.menu-js.menu-open header.site #site-menu a {
  display: block; padding: 13px 0; margin: 0; border: 0; border-radius: 0; text-align: left; white-space: normal;
  font: 700 clamp(1.45rem, 6.6vw, 1.9rem)/1.25 var(--font-display); color: var(--on-navy); letter-spacing: -0.01em; }
html.menu-js.menu-open header.site #site-menu a:hover { color: var(--gold); text-decoration: none; }
html.menu-js.menu-open header.site #site-menu a.active { color: var(--gold); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { padding: 8px 0; font-size: clamp(1.05rem, 4.6vw, 1.25rem); font-weight: 600; color: var(--on-navy-muted); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"] { margin-top: 18px; padding-top: 22px; border-top: 1px solid rgba(238, 243, 255, .16); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"].active,
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"].active,
html.menu-js.menu-open header.site #site-menu a[href="/terms/"].active { color: var(--gold); }
html.menu-js.menu-open .menu-close { display: grid; place-content: center; position: absolute; top: calc(14px + env(safe-area-inset-top, 0px));
  right: max(18px, env(safe-area-inset-right, 0px)); width: 48px; height: 48px; padding: 0; cursor: pointer; background: transparent; border: 0; color: var(--on-navy); }
html.menu-js.menu-open .menu-close svg { width: 34px; height: 34px; stroke-width: 1.6; }
@media (min-width: 1025px) { html.menu-js.menu-open header.site #site-menu { padding-left: max(28px, calc((100vw - 1100px) / 2)); } }
@media (max-width: 640px) { header.site .wrap { min-height: 48px; } }
footer.site .sep { opacity: .6; }
/* About page (from Butch's Google Doc) and Privacy Policy */
.roles { margin: 6px 0 0; font: 600 1.05rem/1.4 var(--font-display); color: var(--violet-ink); text-align: left; }
.plain-list { list-style: none; padding-left: 0; }
.plain-list li { margin: 4px 0; }
.plain-list.edu li { margin: 0 0 12px; }
.stack { display: grid; gap: 10px; margin-top: 10px; }
.stack-row { display: grid; grid-template-columns: 200px 1fr; gap: 8px 14px; align-items: start; }
.stack-label { font-weight: 700; padding-top: 4px; }
.stack .tags { margin: 0; }
@media (max-width: 640px) { .stack-row { grid-template-columns: 1fr; } }
.disclaimer { margin-top: 26px; padding: 16px 18px; border: 1px solid var(--line); border-left: 4px solid var(--gold); background: var(--surface, #fff); }
.disclaimer h3 { margin: 0 0 6px; font-size: 1rem; }
.disclaimer p { margin: 0; font-style: italic; font-size: .94em; }
.disclaimer p + p { margin-top: 8px; }
.rpt-disclaimer p { font-style: normal; }
.policy-meta { text-align: left; }
/* English Exam Vocabulary pages */
.vocab-page .card.word { margin-top: 16px; }
.vocab-page .card.word h2 { margin: 0 0 6px; font-size: 1.45rem; }
.vocab-page .card.word h2::after { display: none; }
.vocab-page .card.word .pos { font: italic 500 .95rem var(--font-body); color: var(--muted); }
.vocab-page .card.word p, .practice p, .practice li { margin: 6px 0; text-align: left; hyphens: manual; }  /* short lines: left-aligned so words are not stretched apart */
.vocab-page .card.word .meaning { font-weight: 600; }
.vocab-page .card.word .source { font-size: .9em; text-align: left; }
.practice > li { margin: 0 0 18px; }
.practice > li > p { margin: 0 0 6px; }
.practice .choices { margin: 0 0 8px; padding-left: 26px; }
.practice .answer summary { cursor: pointer; font-weight: 700; color: var(--blue-ink); }
/* Tappable answers with ✓ / ✗ and a score (Butch 2026-11-10) */
.practice button.choice { all: unset; box-sizing: border-box; display: block; width: 100%; cursor: pointer; padding: 6px 10px; margin: 3px 0; border: 1.5px solid var(--line); background: var(--surface); color: var(--text); font: inherit; line-height: 1.4; }
.practice button.choice:hover:not(:disabled) { border-color: var(--blue-ink); }
.practice button.choice:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
.practice button.choice:disabled { cursor: default; }
.practice button.choice.right { border-color: var(--green-ink); background: color-mix(in srgb, var(--green) 18%, var(--surface)); font-weight: 700; }
.practice button.choice.right::after { content: "  ✓"; color: var(--green-ink); }
.practice button.choice.wrong { border-color: var(--coral-ink); background: color-mix(in srgb, var(--coral) 18%, var(--surface)); }
.practice button.choice.wrong::after { content: "  ✗"; color: var(--coral-ink); font-weight: 700; }
html.quiz-js .practice > li:not(.done) details.answer { display: none; }
html.quiz-js .practice details.answer > summary { display: none; }
.practice .choices li::marker { font-weight: 700; color: var(--muted); }
.quiz-score { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; margin: 4px 0 18px; padding: 12px 14px; background: var(--surface); border-left: 5px solid var(--panel-ink, var(--navy)); }
.quiz-score .score-line { margin: 0; font-weight: 700; }
.quiz-score .quiz-reset { all: unset; box-sizing: border-box; cursor: pointer; padding: 7px 16px; border-radius: 999px; border: 1.5px solid var(--panel-ink, var(--navy)); color: var(--panel-ink, var(--navy)); font-weight: 700; }
.quiz-score .quiz-reset:hover { border-color: var(--gold); }
.quiz-score .quiz-reset:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
.quiz-score .quiz-reset[hidden] { display: none; }
/* Home (2026-11-09): link cards, author box (redesigned 2026-11-10) */
.card.author { margin-top: 14px; }
.card.author .author-top { display: flex; align-items: center; gap: 16px; padding-bottom: 14px; margin-bottom: 14px; border-bottom: 1px solid var(--line); }
.card.author .author-photo { width: 76px; height: 76px; margin: 0; flex: none; }
.card.author .author-top p { margin: 0; text-align: left; }
.card.author .author-roles { margin-top: 4px !important; font: 600 15.2px/1.4 var(--font-display); color: var(--violet-ink); }  /* same style as the About page roles line */
.card.author .author-roles span { display: block; white-space: nowrap; }
.card.author .author-name { font: 700 1.2em/1.2 var(--font-display); color: var(--text); white-space: nowrap; }
.card.author .author-bio { margin: 0 0 14px; }
.card.author .author-links { display: flex; flex-wrap: wrap; gap: 8px; margin: 0; text-align: left; }
.card.author .author-links a { padding: 6px 14px; border: 1px solid var(--line); border-radius: 999px; font-size: 14.5px; font-weight: 600; color: var(--blue-ink); text-decoration: none; }
.card.author .author-links a:hover { border-color: var(--gold); text-decoration: none; }
@media (max-width: 640px) { .card.author .author-photo { width: 60px; height: 60px; } .card.author .author-top { gap: 12px; }
  .card.author .author-name { font-size: min(1.12em, calc((100vw - 120px) / 16.5)); }
  .card.author .author-roles { font-size: min(15.2px, calc((100vw - 120px) / 14.5)); }
  .card.author .author-links a { padding: 5px 12px; font-size: 14px; } }
a.card.focus { display: block; color: inherit; text-decoration: none; }
a.card.focus:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
a.card.focus .go { display: inline-block; margin-top: 10px; font-weight: 700; color: var(--blue-ink); }
/* name + MPA on ONE line beside the photo, the rest below the photo (Butch 2026-11-10) */
.post .byline { margin: 6px 0 0; font-size: 15.6873px; color: var(--muted); }  /* "By ..." under a post title */
.post .byline a { font-weight: 600; }
/* Listen bar under the byline (Butch, 2026-11-12): the phone's own voice reads the post */
.listen { display: flex; align-items: center; gap: 8px; margin: 12px 0 2px; flex-wrap: nowrap; }
.listen[hidden], .listen [hidden] { display: none; }
.listen button { display: inline-flex; align-items: center; justify-content: center; gap: 6px; border: 1.5px solid var(--line); background: var(--surface); color: var(--text); font: 600 15.6873px var(--font-body); border-radius: 999px; cursor: pointer; transition: border-color .15s, background .15s; }
.listen button:hover { border-color: var(--blue-ink); }
.listen button:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
.listen-play { padding: 7px 16px 7px 11px; }
.listen-play svg, .listen-stop svg { width: 20px; height: 20px; fill: var(--blue-ink); stroke: var(--blue-ink); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.listen-play .i-pause { fill: none; display: none; }
.listen[data-state="playing"] .listen-play { border-color: var(--blue-ink); background: color-mix(in srgb, var(--blue) 14%, var(--surface)); }
.listen[data-state="playing"] .i-play { display: none; }
.listen[data-state="playing"] .i-pause { display: block; }
.listen-speed { min-width: 48px; padding: 7px 8px; font-variant-numeric: tabular-nums; }
.listen-stop { width: 38px; height: 38px; padding: 0; }
.listen button { flex-shrink: 0; }
.listen-stop svg { width: 16px; height: 16px; stroke-width: 0; }
.listen-time { font-size: 14.1186px; white-space: nowrap; }
.listen:not([data-state="idle"]) .listen-time { display: none; }  /* while reading: Pause, speed and Stop on one line */
.listen-clock { order: 5; margin-left: auto; font-size: 13.5px; white-space: nowrap; font-variant-numeric: tabular-nums; }
.listen[data-state="idle"] .listen-clock, .listen-clock:empty { display: none; }
.listen-progress { position: absolute; left: 0; right: 0; bottom: 0; height: 4px; background: var(--line); border-radius: 2px; cursor: pointer; display: none; }
.listen-progress::before { content: ""; position: absolute; inset: -10px 0; }  /* bigger area to tap */
.listen-fill { display: block; height: 100%; width: 0; background: var(--blue-ink); border-radius: 2px; }
.listen[data-audio]:not([data-state="idle"]) .listen-progress { display: block; }
.listen[data-audio]:not([data-state="idle"]) { padding-bottom: 14px; gap: 6px; }
/* While reading, the bar stays just under the top bar so Pause and Stop are always in reach */
.listen:not([data-state="idle"]) { position: sticky; top: calc(env(safe-area-inset-top, 0px) + var(--listen-top, 58px)); z-index: 4; background: var(--surface); padding: 6px 0; margin-block: 6px 0; box-shadow: 0 8px 10px -10px rgba(11, 42, 99, .35); }
.post .reading:not(tr):not(.book-box), .notes-page .reading { background: color-mix(in srgb, var(--gold) 18%, transparent); margin-inline: -8px; padding-inline: 8px; transition: background .3s; }  /* the part being read aloud */
.post tr.reading, .post .book-box.reading { background: color-mix(in srgb, var(--gold) 22%, var(--surface)); transition: background .3s; }  /* book table rows and boxes: highlighted in their own shape */
.blog-col h2.post-section { margin-top: 30px; }
.related { display: grid; gap: 10px; margin-top: 12px; }
.related-card { display: flex; flex-direction: column; gap: 6px; padding: 14px 16px; background: var(--surface); border: 1px solid var(--line); color: var(--text); }
.related-card > span { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 14.5667px; }
.related-card b { font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
.related-card:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
@media (min-width: 900px) { .related { grid-template-columns: repeat(3, 1fr); } }
.reasons { padding-left: 1.1em; }
.reasons li { margin: 0 0 8px; }

"""

CSS += """
/* White panels (Butch 2026-11-09): the old navy boxes (Home banner, ALTOS banner, quotes, ALTOS family box)
   are now white like the cards, for uniformity. Their touch of uniqueness: a navy stripe down the left side,
   the faint cover arches in navy, and (Home) the rainbow line along the bottom. */
:root { --panel-ink: var(--navy); }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --panel-ink: #8fbaf5; } }
:root[data-theme="dark"] { --panel-ink: #8fbaf5; }
.hero, .altos-hero, blockquote, .node.mother {
  background: var(--surface); color: var(--text); border: 1px solid var(--line); border-left: 5px solid var(--panel-ink); box-shadow: var(--shadow); }
.altos-hero { background: var(--surface); }
.hero { border-bottom: 3px solid transparent; border-image: none;
        background: linear-gradient(var(--surface), var(--surface)) padding-box, var(--rainbow) bottom / 100% 3px no-repeat border-box;
        border-color: var(--line); border-left-color: var(--panel-ink); border-bottom-color: transparent; }
.hero::before, .altos-hero::before { border-color: color-mix(in srgb, var(--panel-ink) 6%, transparent); }
.hero::after, .altos-hero::after { border-color: color-mix(in srgb, var(--gold) 8%, transparent); }
.hero h1, .altos-hero h1, .hero h3, .node.mother h3, .subtitle, blockquote p { color: var(--panel-ink); }
.hero .lead, .altos-hero .lead, .node.mother p { color: var(--muted); }
.hero .eyebrow, .altos-hero .eyebrow, blockquote footer { color: var(--gold-ink); }
blockquote::before { color: var(--gold-ink); }
.hero .btn.ghost, .altos-hero .btn.ghost { color: var(--panel-ink); border-color: color-mix(in srgb, var(--panel-ink) 35%, transparent); }
.hero .btn.ghost:hover, .altos-hero .btn.ghost:hover { border-color: var(--panel-ink); background: color-mix(in srgb, var(--panel-ink) 5%, transparent); }
.hero .tag, .altos-hero .tag { color: var(--text); background: var(--bg); border-color: var(--line); }
.hero-photo { background: radial-gradient(closest-side, var(--surface) 86%, transparent 87%),
              conic-gradient(var(--gold) 0 72deg, var(--blue) 0 144deg, var(--green) 0 216deg, var(--coral) 0 288deg, var(--violet) 0 360deg); }
.altos-hero .wordmark .l0, .node.mother .wordmark .l0 { color: var(--gold-ink); } .altos-hero .wordmark .l1, .node.mother .wordmark .l1 { color: var(--blue-ink); }
.altos-hero .wordmark .l2, .node.mother .wordmark .l2 { color: var(--green-ink); } .altos-hero .wordmark .l3, .node.mother .wordmark .l3 { color: var(--coral-ink); }
.altos-hero .wordmark .l4, .node.mother .wordmark .l4 { color: var(--violet-ink); }
@media (max-width: 640px) { main .wrap > .hero:first-child { border-top: 0; border-right: 0; } }
"""

CSS += """
/* RPT calculator (Butch 2026-11-09) */
.rpt-guide { margin: 14px 0 0; padding: 10px 14px; background: color-mix(in srgb, var(--gold) 16%, var(--surface)); border-left: 4px solid var(--gold); text-align: left; }
.rpt-guide a { font-weight: 600; }
.rpt-form { margin-top: 22px; gap: 4px; }
.rpt-form fieldset { border: 0; margin: 0; padding: 0 0 14px; min-width: 0; }
.rpt-form fieldset + fieldset { border-top: 1px solid var(--line); padding-top: 14px; }
.rpt-form legend { font: 700 1.05rem var(--font-display); color: var(--text); padding: 0; margin-bottom: 8px; }
.rpt-form .choices { display: flex; flex-wrap: wrap; gap: 6px 18px; }
.rpt-form .choice { display: inline-flex; align-items: center; gap: 6px; cursor: pointer; font-weight: 500; }
.rpt-form .choice input { accent-color: var(--panel-ink); width: 18px; height: 18px; margin: 0; }
.rpt-form .field { margin-top: 10px; }
.rpt-form .field[hidden], .rpt-form .field-pair[hidden] { display: none; }
.rpt-form .field label { display: flex; flex-direction: column; gap: 4px; font-weight: 600; font-size: .93em; }
.rpt-form input[type=number] { font: 500 17px var(--font-body); color: var(--text); background: var(--bg); border: 1.5px solid var(--line);
  border-radius: 8px; padding: 10px 12px; width: 100%; max-width: 320px; box-sizing: border-box; }
.rpt-form input[type=date], .rpt-form select { font: 500 17px var(--font-body); color: var(--text); background: var(--bg); border: 1.5px solid var(--line);
  border-radius: 8px; padding: 9px 12px; width: 100%; max-width: 320px; box-sizing: border-box; min-height: 46px; }
.rpt-form input[type=number]:focus, .rpt-form input[type=date]:focus, .rpt-form select:focus { outline: none; border-color: var(--panel-ink); }
.rpt-form .block-hint { display: block; margin: 10px 0 0; font-size: .86em; max-width: 60ch; }
.rpt-form [hidden] { display: none !important; }
.rpt-form input[readonly] { font: 500 17px var(--font-body); color: var(--text); background: var(--line); border: 1.5px solid var(--line);
  border-radius: 8px; padding: 10px 12px; width: 100%; max-width: 320px; box-sizing: border-box; cursor: default; }
.rpt-form .field-title { margin: 14px 0 0; font-weight: 600; font-size: .93em; }
.rpt-form .quarter-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0 12px; }
.rpt-form .quarter-grid .field { margin-top: 6px; }
.rpt-form .quarter-grid select { padding-left: 10px; padding-right: 4px; }
@media (max-width: 1024px) { .rpt-form .quarter-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.rpt-form .prior-paid { margin-top: 12px; }
.rpt-table.quarters tr.not-now th, .rpt-table.quarters tr.not-now td { color: var(--muted); font-weight: 400; }
.rpt-table.quarters td:nth-child(2) { white-space: normal; text-align: left; color: var(--muted); }
.rpt-form .hint { font-weight: 400; color: var(--muted); text-align: left; }
.field-pair { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 0 18px; }
.rpt-result { margin-top: 18px; border-left: 5px solid var(--panel-ink); }
.rpt-av { margin: 0; color: var(--muted); }
.rpt-av b { color: var(--text); }
.rpt-due-label { margin: 10px 0 0; font-weight: 600; color: var(--muted); }
.rpt-due { margin: 0; font: 800 clamp(1.8rem, 6vw, 2.4rem)/1.15 var(--font-display); color: var(--panel-ink); }
.rpt-result h3 { margin-top: 22px; }
.table-scroll { overflow-x: auto; margin-top: 12px; }
.rpt-table { width: 100%; border-collapse: collapse; font-size: .93em; font-variant-numeric: tabular-nums; }
.rpt-table th, .rpt-table td { padding: 8px 8px; border-bottom: 1px solid var(--line); text-align: right; white-space: nowrap; }
.rpt-table th:first-child { text-align: left; white-space: normal; font-weight: 600; }
.rpt-table thead th { color: var(--muted); font-weight: 600; font-size: .9em; }
.rpt-table tr.total th, .rpt-table tr.total td { font-weight: 800; border-bottom: 0; border-top: 2px solid var(--text); }
.rpt-table small { font-weight: 400; color: var(--muted); }
/* Cedula Calculator (2026-11-30): Individual / Corporation tabs and the reset button */
.ced-tabs { display: flex; gap: 6px; margin-top: 22px; }
.ced-tab { font: 600 1rem var(--font-body); color: var(--panel-ink); background: var(--surface); border: 1.5px solid var(--line);
  border-radius: 999px; padding: 8px 18px; cursor: pointer; }
.ced-tab:hover { border-color: var(--panel-ink); }
.ced-tab.active { background: var(--panel-ink); border-color: var(--panel-ink); color: #fff; }
.ced-tabs + .rpt-form { margin-top: 12px; }
.ced-actions { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.ced-actions .hint { margin: 0; }
.ced-reset, #ced-reset, #tt-reset, #lbt-reset { font: 600 .9rem var(--font-body); color: var(--panel-ink); background: transparent; border: 1.5px solid var(--line);
  border-radius: 999px; padding: 6px 14px; cursor: pointer; margin-left: auto; }
#ced-reset:hover, #tt-reset:hover, #lbt-reset:hover { border-color: var(--panel-ink); }
.rpt-notes li { margin-bottom: 8px; }
.rpt-table.tt-base tr.used th, .rpt-table.tt-base tr.used td { font-weight: 800; color: var(--panel-ink); }
.tt-payer { margin-top: 10px; }
.rpt-steps li { margin-bottom: 8px; }
.rpt-example { margin: 14px 0; }
.rpt-example h3 { margin-top: 0; }
.rpt-example ul { padding-left: 20px; }
h3.rpt-q { margin-bottom: 4px; }
.sources-line { text-align: left; }
/* Business Tax Calculator (2026-12-07): on-time / overdue badge, rule pill, ceilings table, related tools bar */
.lbt-sub { margin: 14px 0 6px; font-weight: 600; }
#r-quarters, #r-deadline, #r-note { text-align: left; hyphens: manual; }
.lbt-badge { display: inline-block; margin-top: 10px; padding: 3px 12px; border-radius: 999px; font: 700 .82rem var(--font-body);
  border: 1.5px solid var(--line); color: var(--muted); }
.lbt-badge.ok { border-color: var(--green-ink); color: var(--green-ink); background: color-mix(in srgb, var(--green) 10%, var(--surface)); }
.lbt-badge.late { border-color: var(--coral-ink); color: var(--coral-ink); background: color-mix(in srgb, var(--coral) 10%, var(--surface)); }
.lbt-rule { display: inline-block; margin: 8px 0 10px; padding: 6px 12px; border-radius: 12px; font-size: .9em; text-align: left;
  background: color-mix(in srgb, var(--panel-ink) 8%, var(--surface)); color: var(--text); }
.rpt-table.lbt-ceilings td { white-space: normal; text-align: left; vertical-align: top; }
.rpt-table.lbt-ceilings thead th { text-align: left; }
.rpt-table.lbt-ceilings th, .rpt-table.lbt-ceilings td { hyphens: none; overflow-wrap: normal; word-break: normal; color: var(--text); }
@media (max-width: 640px) {
  .rpt-table.lbt-ceilings thead { display: none; }
  .rpt-table.lbt-ceilings tr { display: block; padding: 8px 0; border-bottom: 1px solid var(--line); }
  .rpt-table.lbt-ceilings th, .rpt-table.lbt-ceilings td { display: block; border: 0; padding: 2px 4px; white-space: normal; }
  .rpt-table.lbt-ceilings td::before { content: attr(data-label) ": "; font-weight: 600; color: var(--muted); }
}
.lbt-related { margin: 22px 0 8px; padding: 12px 16px; border: 1px solid var(--line); border-radius: var(--radius); }
.lbt-related .eyebrow { margin: 0 0 6px; }
.lbt-tools { display: flex; flex-wrap: wrap; gap: 8px; }
.lbt-tools a, .lbt-tools .here { color: var(--panel-ink); padding: 5px 12px; border-radius: 999px; border: 1.5px solid var(--line); font-weight: 600; font-size: .9rem; text-decoration: none; }
.lbt-tools a:hover { border-color: var(--panel-ink); }
.lbt-tools .here { background: var(--panel-ink); border-color: var(--panel-ink); color: #fff; }
@media (max-width: 640px) { .rpt-table th, .rpt-table td { padding: 7px 4px; } .rpt-table { font-size: .86em; } }
"""

CSS += """
/* Smaller navigation bar (Butch 2026-11-10): 20% smaller, then 10% more; menu is a half-screen navy panel */
header.site .wrap { min-height: 38px; }
@media (max-width: 640px) { header.site .wrap { min-height: 36px; } }
.menu-btn { width: 32px; height: 32px; margin-left: -5px; }
.menu-btn svg { width: 15px; height: 15px; }  /* three bars 25% smaller, 20px -> 15px, all screens (Butch 2026-11-14); tap area stays 32px */
/* Blog category bar same size as the top bar (Butch 2026-11-14): 38px tall (36px phones), 15px three bars, smaller text */
.blog-filters > summary { min-height: 38px; box-sizing: border-box; padding: 0 12px; gap: 8px; font-size: 15.5px; }
.blog-filters label { min-height: 38px; box-sizing: border-box; padding: 0 12px; font-size: 15.5px; }  /* list rows match the bar: one text size (Butch 2026-11-14) */
.blog-filters > summary svg { width: 15px; height: 15px; }
.blog-filters .cat-caret { font-size: .8em; }
@media (max-width: 640px) { .blog-filters > summary, .blog-filters label { min-height: 36px; } }
html.menu-js.menu-open header.site #site-menu { padding-top: calc(22px + env(safe-area-inset-top, 0px));  /* no X button any more (Butch 2026-11-10) */
  inset: 0 auto 0 0; width: 50vw; min-width: 200px; max-width: 100vw; box-sizing: border-box;
  padding-left: max(22px, env(safe-area-inset-left, 0px)); padding-right: 18px; box-shadow: 8px 0 32px rgba(7, 22, 49, .35); }
html.menu-js.menu-open header.site::before { content: ""; position: fixed; inset: 0; z-index: -1; background: rgba(7, 22, 49, .35); }  /* dims the page and the top bar beside the menu */
html.menu-js.menu-open header.site { z-index: 60; }
html.menu-js.menu-open header.site #site-menu a { padding: 5px 0; font-size: clamp(16px, 4vw, 17px); }  /* Home to About: one tidy size, rows closer (Butch 2026-11-14; was 20px text, 9px padding) */
html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { padding: 5px 0; font-size: clamp(.81rem, 3.51vw, .945rem); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"] { margin-top: 13px; padding-top: 16px; }
html.menu-js.menu-open .menu-close svg { width: 25px; height: 25px; }
html.menu-js.menu-open .menu-close { right: 8px; top: calc(8px + env(safe-area-inset-top, 0px)); }
"""

CSS += """
/* No photo except on About (Butch 2026-11-10) */
.hero h1 { grid-column: 1 / -1; }
.about-name { margin: -4px 0 10px; font: 700 clamp(1.2rem, 4.6vw, 1.55rem)/1.25 var(--font-display); color: var(--text); text-align: left; }
"""

CSS += """
/* Home headline twice as big (Butch 2026-11-10) */
/* Butch 2026-11-10: hero title 10% smaller */
.hero h1 { font-size: clamp(2.2185rem, 4.417vw, 2.864rem); line-height: 1.12; text-wrap: balance; }
@media (max-width: 640px) { .hero h1 { font-size: min(2.2185rem, 8.64vw); } }
"""
CSS += """
/* Study Notes (Butch 2026-11-10) */
.notes-page .tip { padding: 10px 14px; background: color-mix(in srgb, var(--gold) 16%, var(--surface)); border-left: 4px solid var(--gold); text-align: left; }
.notes-page .card.example { margin: 22px 0 8px; border-left: 5px solid var(--green-ink); }
.notes-page .card.example h3 { margin: 0 0 6px; }
.notes-page .card.example li, .notes-page ul li { text-align: left; margin: 4px 0; }
.notes-page .level-rows { display: grid; gap: 8px; margin: 10px 0; }
.notes-page .level-row { background: var(--surface); border-left: 4px solid var(--blue-ink); padding: 8px 14px; }
.notes-page .level-row p { margin: 2px 0; text-align: left; }
.notes-page .level-row .row-label { color: var(--blue-ink); }
ol.coming li { margin: 4px 0; text-align: left; }
"""
CSS += """
/* Home banner: no navy stripe on the left (Butch 2026-11-10); plain thin border like the cards. */
.hero { border-left: 1px solid var(--line); }
"""

CSS += """
/* About: name title on ONE line on phones (Butch 2026-11-10); shrinks with the screen width */
@media (max-width: 640px) { .about-hello h1.name-title { white-space: nowrap; font-size: min(1.5rem, calc((100vw - 64px) / 15.6)); } }
"""

CSS += """
/* Menu panel PLAIN WHITE (Butch 2026-11-10; dark mode uses the dark card colour): navy words, gold-ink for the current page */
html.menu-js.menu-open header.site #site-menu { background: var(--surface);
  -webkit-backdrop-filter: none; backdrop-filter: none; }  /* SOLID, not see-through (Butch 2026-11-14) */
/* Panel ends just below Privacy Policy (Butch 2026-11-10: "uncover below privacy"); the page shows below it */
html.menu-js.menu-open header.site #site-menu { inset: 0 auto auto 0; height: auto; max-height: 100dvh; padding-bottom: 22px; }
html.menu-js.menu-open header.site #site-menu { width: max-content; min-width: 0; padding-right: 6px; }
/* Everything hugs (Butch 2026-11-14 "tight also the others"): rows nearly touching, smaller panel edges */
html.menu-js.menu-open header.site #site-menu { padding-top: calc(6px + env(safe-area-inset-top, 0px)); padding-left: max(6px, env(safe-area-inset-left, 0px)); padding-bottom: 6px; }  /* every edge 6px (Butch: "every edge tight") */
html.menu-js.menu-open header.site #site-menu a { padding: 2px 0; }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { padding: 2px 0; }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"] { margin-top: 8px; padding-top: 8px; }  /* panel ends just past "RPT Calculator", the longest link (Butch 2026-11-14) */
html.menu-js.menu-open header.site #site-menu a { color: var(--text); }
html.menu-js.menu-open header.site #site-menu a:hover,
html.menu-js.menu-open header.site #site-menu a.active { color: var(--gold-ink); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { color: var(--muted); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"] { border-top-color: var(--line); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"].active,
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"].active,
html.menu-js.menu-open header.site #site-menu a[href="/terms/"].active { color: var(--gold-ink); }
html.menu-js.menu-open .menu-close { color: var(--text); }
html.menu-js.menu-open .menu-close:hover, html.menu-js.menu-open .menu-close:focus-visible { color: var(--gold-ink); }
"""


CSS += """
/* Home title: "Where public finance meets" on one line, "Python" centred below (Butch 2026-11-14) */
.hero h1 { text-align: center; text-wrap: nowrap; }
.hero h1 .l1, .hero h1 .l2 { display: block; white-space: nowrap; }
@media (max-width: 640px) { .hero h1 { font-size: min(2.2185rem, 7.4vw); } }
"""
CSS += """
/* Home title colours, option 3 (Butch 2026-11-14): gold "public finance", blue "Python" */
.hero h1 .k1 { color: #b98200; }
.hero h1 .k2 { color: var(--blue-ink); }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .hero h1 .k1 { color: var(--gold); } }
:root[data-theme="dark"] .hero h1 .k1 { color: var(--gold); }
"""
CSS += """
/* Home title (Butch 2026-11-20): banner picture removed; "Where public finance" / "meets Python" on two lines,
   twice as big. Phones: as big as still fits on one line each. */
.hero h1 { font-size: clamp(4.437rem, 8.834vw, 5.728rem); line-height: 1.08; }
@media (max-width: 1024px) { .hero h1 { font-size: min(4.437rem, 8.6vw); } }
@media (max-width: 640px) { .hero h1 { font-size: min(4.437rem, 9.3vw); } }
"""
CSS += _desktop_text_rules(CSS, DESKTOP_TEXT_SCALE)

CSS += """
/* Privacy Policy link at the bottom of every page (Butch 2026-11-10): plain, small, no navy footer */
footer.legal { padding: 0 0 28px; text-align: center; font-size: 14px; }
footer.legal a { color: var(--muted); }
footer.legal span { color: var(--muted); }
/* Privacy Policy line centred, "Built in Python" centred on its own line below it, all screens (Butch 2026-11-12) */
footer.legal .wrap { display: grid; grid-template-columns: minmax(0,1fr); justify-items: center; row-gap: 6px; }
footer.legal .built { white-space: nowrap; }
footer.legal .legal-links { white-space: nowrap; }
footer.legal a:hover { color: var(--gold-ink); }
main:has(+ footer.legal) { padding-bottom: 28px; }

/* Home banner picture (Butch 2026-11-13): original artwork, free to use, between the title and the intro. */
.hero-art { grid-column: 1 / -1; grid-row: 2; display: block; width: 100%; max-width: 820px; height: auto; margin: 14px 0 0; }
@media (max-width: 640px) { .hero-art { margin-top: 10px; } }
"""

CSS += """
/* Blog category bar: the chosen category name ("All posts") in gold, same gold as the Home title (Butch 2026-11-14) */
.blog-filters .cat-now, .blog-filters input:checked + label,
.blog-filters .cat-now .count, .blog-filters input:checked + label .count, .blog-filters .cat-caret { color: #b98200; }  /* number gold too (Butch 2026-11-14) */
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .blog-filters .cat-now,
  :root:not([data-theme="light"]) .blog-filters input:checked + label,
  :root:not([data-theme="light"]) .blog-filters .cat-now .count,
  :root:not([data-theme="light"]) .blog-filters input:checked + label .count,
  :root:not([data-theme="light"]) .blog-filters .cat-caret { color: var(--gold); } }
:root[data-theme="dark"] .blog-filters .cat-now, :root[data-theme="dark"] .blog-filters input:checked + label,
:root[data-theme="dark"] .blog-filters .cat-now .count, :root[data-theme="dark"] .blog-filters input:checked + label .count, :root[data-theme="dark"] .blog-filters .cat-caret { color: var(--gold); }
"""

CSS += """
/* Top bar like Butch's picture (2026-11-14): three bars long, medium, short, left-aligned, near-black and a bit bolder;
   plain bar with only a thin light-grey line under it (no shadow). Same bars on the blog's All posts button. */
header.site { box-shadow: 0 1px 0 var(--line); }
.menu-btn { color: var(--text); }
.menu-btn svg { stroke-width: 2.6; }
.blog-filters > summary svg { stroke: var(--text); stroke-width: 2.6; }
"""

CSS += """
/* Menu bars in different ALTOS colours (Butch 2026-11-14): gold, blue, green, like the A, L, T of ALTOS.
   The -ink colours turn brighter in dark mode so the bars stay easy to see. */
.menu-btn svg .b1, .blog-filters > summary svg .b1 { stroke: var(--gold-ink); }
.menu-btn svg .b2, .blog-filters > summary svg .b2 { stroke: var(--blue-ink); }
.menu-btn svg .b3, .blog-filters > summary svg .b3 { stroke: var(--green-ink); }
"""
CSS += """
/* Home on phones (Butch 2026-11-19): the top bar and the banner below it are ONE colour, with no edge lines,
   so the top of the page reads as a single even block instead of two mismatched boxes. */
@media (max-width: 640px) {
  body:has(main .wrap > .hero:first-child) header.site { background: var(--surface); box-shadow: none; }
  main .wrap > .hero:first-child { border-left: 0; }
}
"""
CSS += """
/* No line under the top bar on any page or screen (Butch 2026-11-19): the bar blends into the page. */
header.site { box-shadow: none; }
"""

CSS += """
/* Menu panel words 20% bigger, all screens (Butch 2026-11-20); spacing unchanged */
html.menu-js.menu-open header.site #site-menu a { font-size: calc(clamp(16px, 4vw, 17px) * 1.2); }
html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { font-size: calc(clamp(.81rem, 3.51vw, .945rem) * 1.2); }
@media (min-width: 1025px) {
  html.menu-js.menu-open header.site #site-menu a { font-size: calc(clamp(16px, 4vw, 17px) * 1.025 * 1.2); }
  html.menu-js.menu-open header.site #site-menu a[href="/contact/"],
  html.menu-js.menu-open header.site #site-menu a[href="/privacy/"],
  html.menu-js.menu-open header.site #site-menu a[href="/terms/"] { font-size: calc(clamp(.81rem, 3.51vw, .945rem) * 1.025 * 1.2); }
}
"""

CSS += """
/* Three-bar menu icon 25% bigger, every page and screen (Butch 2026-11-20): 15px -> 18.75px; tap area stays 32px */
.menu-btn svg { width: 18.75px; height: 18.75px; }
"""

CSS += """
/* Home: whole boxes are links (Butch 2026-11-20 "as much as possible clickable"): a.stretch covers its box */
a.stretch::after { content: ""; position: absolute; inset: 0; z-index: 2; }
.altos-hero > div { position: relative; }
.altos-hero a.stretch { position: static; }
ol.principles li { position: relative; transition: border-color .15s, transform .15s; }
ol.principles li a.stretch { color: inherit; text-decoration: none; }
.node .go, .grid .card > .go { display: inline-block; margin-top: 12px; font-size: 14.6227px; font-weight: 700; color: var(--ci, var(--blue-ink)); text-decoration: none; }
.card > .go { margin-top: auto; padding-top: 12px; }
.node.mother .go { color: var(--gold); }
.node:has(a.stretch):hover, .card:has(> a.stretch):hover, ol.principles li:hover, .post-card:hover, .altos-hero:has(a.stretch):hover { border-color: var(--gold); transform: translateY(-2px); }
.node, .card, .altos-hero { transition: border-color .15s, transform .15s; }
blockquote footer a.stretch { color: inherit; text-decoration: none; }
.post-card h2 a::after { content: ""; position: absolute; inset: 0; z-index: 1; }
.motto a { color: inherit; text-decoration: none; }
.motto a:hover, figure.screenshot figcaption a { color: var(--blue-ink); }
.card.author .author-name a { color: inherit; text-decoration: none; }
"""

CSS += """
/* ---- New site structure (Butch 2026-11-23, from his AdSense blueprint) ---- */
/* short disclaimer above the footer links, every page */
footer.legal .disclaimer-line { max-width: 640px; margin: 0 auto 4px; padding: 0 12px; font-size: 13px; line-height: 1.5;
  color: var(--muted); text-align: center !important; text-wrap: balance; }
@media (max-width: 640px) { footer.legal .disclaimer-line { font-size: 12.5px; } }
/* breadcrumb at the top of a post: Blog / series or topic / part */
.crumbs { margin-top: 8px; font-size: 14.5px; }
.crumbs ol { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 2px 0; }
.crumbs li { display: inline; color: var(--muted); }
.crumbs li + li::before { content: "/"; margin: 0 8px; color: var(--muted); opacity: .7; }
.crumbs a { font-weight: 600; color: var(--blue-ink); }
.crumbs span[aria-current] { overflow-wrap: anywhere; }
.blog-col > .crumbs + .post { margin-top: 16px; }
/* "In this article" box, open by default, tap the title to fold it */
.post .toc { margin: 18px 0 8px; padding: 12px 18px; background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--blue-ink); border-radius: var(--radius); }
.post .toc summary { cursor: pointer; font-family: var(--font-display); font-weight: 700; font-size: 16.5px; }
.post .toc ol { margin: 8px 0 2px; padding-left: 22px; }
.post .toc li { margin: 3px 0; text-align: left; line-height: 1.4; }
.post .toc a { color: var(--text); text-decoration: none; }
.post .toc a:hover { color: var(--blue-ink); text-decoration: underline; }
.post h3[id] { scroll-margin-top: 72px; }
@media (max-width: 640px) { .post .toc { padding: 10px 12px; } .post .toc ol { padding-left: 20px; } }
/* Learn series box: every published part, this one marked */
.learn-series .learn-parts { list-style: none; margin: 12px 0 0; padding: 0; display: grid; gap: 6px; }
.learn-series .learn-parts a, .learn-series .learn-parts .here > span { display: flex; flex-direction: column; gap: 2px; padding: 9px 14px; border: 1px solid var(--line); border-radius: var(--radius); background: var(--bg); color: var(--text); }
.learn-series .learn-parts a:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
.learn-series .learn-parts .here > span { border-color: var(--gold-ink); border-left-width: 4px; }
.learn-series .learn-parts .muted { font-size: 14px; }
.learn-series .learn-parts b { font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
/* Home "Start here" cards with one or two links each */
.start-here .card.start { display: flex; flex-direction: column; }
.start-here .card.start .eyebrow { margin: 0 0 4px; }
.start-here .card.start h3 { margin-top: 0; }
.start-here .go-links { margin: auto 0 0; padding-top: 8px; display: flex; flex-wrap: wrap; gap: 4px 16px; text-align: left; }
.start-here .go-links a { font-weight: 600; }
.related.guides { margin-top: 12px; }
/* "Checked Nov 2026" on lesson and module cards */
.badge.checked { --c: var(--green); --ci: var(--green-ink); }
"""

CSS += """
/* ---- The book as web pages (Butch 2026-11-23) ---- */
.book-col .book-head { display: grid; grid-template-columns: 150px minmax(0, 1fr); gap: 22px; align-items: start; margin-top: 16px; }
.book-col .book-head .book-cover { width: 150px; height: auto; border-radius: 6px; box-shadow: var(--shadow); }
.book-col .book-head h1 { margin: 2px 0 6px; }
.book-col .book-head p { margin: 0 0 10px; }
@media (max-width: 640px) { .book-col .book-head { grid-template-columns: 96px minmax(0, 1fr); gap: 14px; } .book-col .book-head .book-cover { width: 96px; } }
.book-part { margin-top: 22px; scroll-margin-top: 72px; }
.book-part h3 { margin: 0; }
.book-part > p { margin: 2px 0 8px; }
.book-toc { list-style: none; margin: 8px 0 0; padding: 0; display: grid; gap: 8px; }
.book-toc a { display: flex; flex-direction: column; gap: 2px; padding: 11px 16px; background: var(--surface); border: 1px solid var(--line); color: var(--text); text-decoration: none; }
.book-toc a:hover { border-color: color-mix(in srgb, var(--blue-ink) 45%, var(--line)); }
.book-toc .muted { font-size: 14px; }
.book-toc b { font-family: var(--font-display); font-weight: 600; line-height: 1.3; }
.book-text { -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; }
.book-text h2 { font-size: 1.18rem; margin: 26px 0 8px; scroll-margin-top: 72px; }
.book-text h2::after { display: none; }
.book-text .book-box { margin: 16px 0; padding: 12px 16px; background: color-mix(in srgb, var(--gold) 10%, var(--surface)); border: 1px solid var(--line); border-left: 4px solid var(--gold-ink); }
.book-text .book-box p { margin: 0; }
.book-text .table-wrap { overflow-x: auto; margin: 14px 0; }
.book-text table { font-size: 14.5px; min-width: 520px; }
.book-text th, .book-text td { text-align: left !important; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); hyphens: auto; }
.book-text th { font-family: var(--font-display); font-weight: 700; background: color-mix(in srgb, var(--navy) 8%, var(--surface)); }
.book-text ul.refs { padding-left: 20px; }
.book-text ul.refs li { text-align: left; margin: 4px 0; }
.book-text ol, .book-text ul { padding-left: 24px; }
.book-text li { margin: 5px 0; }
.book-steps { margin-top: 20px; }
"""

CSS += """
.book-col .book-head p, .book-part > p, .book-col .note { text-align: left !important; }
/* phones: each table row becomes a small card, column name above each value */
@media (max-width: 640px) {
  .book-text table { min-width: 0; border: 0; box-shadow: none; background: transparent; }
  .book-text thead { display: none; }
  .book-text table, .book-text tbody, .book-text tr, .book-text td { display: block; width: 100%; }
  .book-text tr { margin: 0 0 10px; background: var(--surface); border: 1px solid var(--line); }
  .book-text td { border: 0; padding: 6px 12px; }
  .book-text td + td { border-top: 1px dashed var(--line); }
  .book-text td::before { content: attr(data-label); display: block; font: 700 12.5px var(--font-display); letter-spacing: .03em; color: var(--muted); text-transform: uppercase; }
  .book-text td:first-child { font-weight: 600; }
}
"""

CSS += """
.book-text td, .book-text td:last-child { white-space: normal; color: var(--text); font-variant-numeric: normal; overflow-wrap: break-word; }
.book-text td { hyphens: manual; }
.book-text table { box-sizing: border-box; }
@media (max-width: 640px) { .book-text td { box-sizing: border-box; } }
.crumbs li { margin: 0; padding: 0; }
.crumbs a, .crumbs span { padding: 0 !important; font-size: inherit !important; white-space: normal; background: none; border: 0; }
.crumbs ol { align-items: baseline; }
"""

# ---- Layout from Butch's downloaded desktop and phone pattern files (Butch 2026-11-23) ----
CSS += """
:root { --radius: 12px; --orange-ink: #b45309; --orange-soft: #fff7ed; --primary: #1d4ed8; }  /* rounded boxes, as in the pattern */
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --orange-ink: #f5a35c; --orange-soft: rgba(245, 163, 92, .12); --primary: #3b6fe8; } }
:root[data-theme="dark"] { --orange-ink: #f5a35c; --orange-soft: rgba(245, 163, 92, .12); --primary: #3b6fe8; }
.eyebrow { color: var(--orange-ink); }

/* Top bar: name and tagline at the left; the menu in one line on computers, the three bars at the right on phones and tablets */
header.site { background: var(--surface); box-shadow: 0 1px 0 var(--line); }
header.site .wrap { min-height: 72px; flex-wrap: nowrap; gap: 16px; }
.brand-line { display: flex; flex-direction: column; min-width: 0; line-height: 1.2; color: var(--text); padding: 10px 0; }
.brand-line:hover { text-decoration: none; }
.brand-line:hover .bn { color: var(--blue-ink); }
.brand-line .bn { font: 700 1.16rem var(--font-display); letter-spacing: -0.015em; color: var(--text); transition: color .15s; }
.brand-line .bt { font: 400 12.75px var(--font-body); color: var(--muted); margin-top: 3px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.top-nav { display: none; }
html.menu-js .menu-btn { order: 3; margin: 0 -6px 0 auto; width: 40px; height: 40px; }
.menu-btn svg { width: 22px; height: 22px; }
.menu-btn .b2, .menu-btn .b3 { d: path("M3 12h18"); }
.menu-btn .b3 { d: path("M3 18h18"); }
@media (min-width: 1025px) {
  header.site .wrap { min-height: 80px; align-items: stretch; }
  .brand-line { justify-content: center; }
  .top-nav { display: flex; gap: 2px; margin-left: auto; flex-wrap: nowrap; }
  header.site .top-nav a { display: flex; align-items: center; padding: 0 12px; margin-bottom: -1px; color: var(--muted); font-size: 15px; font-weight: 500;
                           border-bottom: 2px solid transparent; white-space: nowrap; }
  header.site .top-nav a:hover { color: var(--text); text-decoration: none; }
  header.site .top-nav a.active { color: var(--orange-ink); border-bottom-color: var(--orange-ink); font-weight: 600; }
  html.menu-js .menu-btn { display: none; }
}

/* Buttons from the pattern: solid blue, and a white outline one */
.btn.blue { background: var(--primary); color: #fff; box-shadow: 0 1px 2px rgba(29, 78, 216, .25); }
.btn.blue:hover { background: #1e40af; }
.btn.outline { background: var(--surface); color: var(--text); border-color: var(--line); }
.btn.outline:hover { border-color: var(--muted); }

/* Home hero: words left, picture right (picture under the words on phones) */
.home-hero { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 56px; align-items: center; padding: 44px 0 12px; }
.home-hero h1 { font-size: clamp(2.3rem, 5.2vw, 3.55rem); line-height: 1.04; letter-spacing: -0.035em; font-weight: 800; margin: 0 0 18px; }
.home-hero h1 .k1 { color: var(--gold-ink); } .home-hero h1 .k2 { color: var(--blue-ink); }
.home-hero .lead { color: var(--muted); max-width: 600px; margin: 0; text-align: justify; hyphens: auto; }
.home-hero .btns { margin-top: 26px; }
.home-art { background: color-mix(in srgb, var(--bg) 60%, var(--surface)); border: 1px solid var(--line); border-radius: 18px; padding: 24px; }
.art-in { display: flex; align-items: center; gap: 14px; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 22px 20px; }
.art-bars { position: relative; display: flex; align-items: flex-end; gap: 9px; height: 96px; padding-top: 30px; }
.art-bars i { display: block; width: 9px; border-radius: 2px; background: var(--line); height: 34px; }
.art-bars i:nth-child(3) { height: 62px; background: #f59e0b; } .art-bars i:nth-child(4) { height: 82px; background: var(--text); }
.art-bars .peso { position: absolute; top: -6px; left: 14px; width: 26px; height: 26px; border-radius: 50%; border: 2px solid #f59e0b; color: var(--orange-ink);
                  font: 700 13px/22px var(--font-body); text-align: center; }
.art-doc { display: grid; gap: 7px; width: 48px; padding: 9px 8px; border: 1px solid var(--line); border-radius: 7px; background: var(--bg); }
.art-doc i { display: block; height: 4px; border-radius: 3px; background: var(--line); }
.art-doc i:first-child { background: #f59e0b; width: 70%; } .art-doc i:last-child { background: var(--primary); width: 55%; margin-left: auto; }
.art-arrow { color: var(--primary); font-weight: 700; }
.art-code { flex: 1; min-width: 0; background: #0f172a; border-radius: 10px; padding: 12px 14px 14px; box-shadow: 0 10px 24px -12px rgba(15, 23, 42, .6); }
.art-code .dots { display: flex; gap: 6px; margin-bottom: 10px; }
.art-code .dots i { width: 9px; height: 9px; border-radius: 50%; background: #f87171; } .art-code .dots i:nth-child(2) { background: #fbbf24; } .art-code .dots i:nth-child(3) { background: #34d399; }
.art-code pre { margin: 0; font: 12px/1.6 ui-monospace, "JetBrains Mono", Menlo, monospace; color: #e2e8f0; white-space: pre; overflow: hidden; background: none; border: 0; padding: 0; box-shadow: none; }
.art-code pre b { color: #60a5fa; font-weight: 400; } .art-code pre em { color: #fcd34d; font-style: normal; } .art-code pre u { color: #6ee7b7; text-decoration: none; }
@media (max-width: 900px) { .home-hero { grid-template-columns: minmax(0, 1fr); gap: 30px; padding-top: 28px; } }
@media (max-width: 640px) {
  .home-hero { padding-top: 18px; }
  .home-hero h1 { font-size: clamp(2rem, 9.6vw, 2.5rem); }
  .home-hero .btns { flex-wrap: nowrap; gap: 10px; } .home-hero .btn { padding: 12px 16px; white-space: nowrap; }
  .home-art { padding: 16px; } .art-in { padding: 18px 12px; gap: 10px; } .art-doc { display: none; }
}

/* Section headings with a small orange label above (Home) */
.kick { margin-top: 52px; }
.kick .eyebrow { margin: 0 0 4px; letter-spacing: .14em; font-weight: 700; }
.kick h2, .kick .section-head h2 { margin-top: 0; }
.kick h2::after { display: none; }
.kick .section-head { margin-top: 0; }
.kick + * { margin-top: 22px !important; }

/* Cards: thin border, softer shadow, rounded */
.card, .post-card, .related-card, .post .toc, .series-box, .side-box { border-radius: var(--radius); }
.card, .post-card { box-shadow: 0 1px 2px rgba(15, 23, 42, .04); }
.related-card { padding: 18px 20px; }
.start-here .card { padding: 28px; }

/* Latest posts on Home: three cards in a row on computers */
.home-posts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; }
.home-posts .post-card { display: flex; flex-direction: column; padding: 22px 24px; }
.home-posts .post-card h2 { font-size: 1.18rem; }
.home-posts .post-card .meta { font-size: 13.5px; }
.home-posts .post-card .teaser { font-size: 15.5px; text-align: left; }
.home-posts .post-card .more { margin-top: auto; padding-top: 14px; font-size: 15px; }
@media (max-width: 1024px) { .home-posts { grid-template-columns: minmax(0, 1fr); gap: 16px; } }

/* Posts and book chapters on computers: the text plus a side column that stays in view */
.read-side, .read-side + * .x { display: none; }
@media (min-width: 1025px) {
  .read-grid { display: grid; grid-template-columns: minmax(0, 1fr) 320px; gap: 36px; align-items: start; }
  .read-grid.side-left { grid-template-columns: 300px minmax(0, 1fr); }
  .read-grid .read-main { max-width: none; margin: 0; min-width: 0; }
  .read-side { display: grid; gap: 18px; position: sticky; top: 100px; max-height: calc(100vh - 120px); overflow: auto; padding-top: 44px; scrollbar-width: thin; }
  .read-grid .narrow-only { display: none; }
  .read-side .series-box { margin: 0; }
}
.side-box { background: var(--surface); border: 1px solid var(--line); padding: 20px 22px; }
.side-box .eyebrow { margin: 0 0 10px; font-weight: 700; letter-spacing: .14em; font-size: 12px; }
.side-box ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; }
.side-toc ol { counter-reset: s; }
.side-toc li { counter-increment: s; }
.side-toc a { display: block; padding: 4px 0; color: var(--text); font-weight: 500; font-size: 14px; line-height: 1.4; }
.side-toc a::before { content: counter(s) ". "; color: var(--muted); }
.side-toc a:hover { color: var(--blue-ink); text-decoration: none; }
.side-author .side-name { margin: 0 0 8px; font: 700 1.05rem var(--font-display); }
.side-author .side-name a { color: var(--text); }
.side-author p { margin: 0 0 10px; font-size: 14px; color: var(--muted); line-height: 1.5; }
.side-author p:last-child { margin: 0; font-size: 14px; }
.side-chapters a, .side-chapters .here > span { display: block; padding: 7px 10px; border-radius: 8px; color: var(--text); font-size: 13.75px; line-height: 1.35; border: 1px solid transparent; }
.side-chapters .muted { display: block; font-size: 11.5px; font-weight: 600; letter-spacing: .02em; }
.side-chapters b { font-weight: 500; }
.side-chapters a:hover { background: var(--bg); text-decoration: none; }
.side-chapters .here > span { background: var(--orange-soft); border-color: color-mix(in srgb, var(--orange-ink) 35%, transparent); color: var(--orange-ink); }
.side-chapters .here b { font-weight: 700; }

/* The book's contents page: navy banner, as in the downloaded book reader */
.book-col .book-head.book-banner { background: radial-gradient(130% 120% at 0% 0%, #1b2f66 0%, #0f1c42 55%, #0a1330 100%); color: #e8eefc;
  border-radius: 18px; padding: 32px; gap: 28px; align-items: center; box-shadow: 0 18px 40px -24px rgba(10, 19, 48, .8); }
.book-banner h1 { color: #fff; }
.book-banner .eyebrow { color: #fbbf24; }
.book-banner .muted { color: #b8c4e0 !important; }
.book-banner p { color: #dbe4f7; }
@media (max-width: 640px) { .book-col .book-head.book-banner { padding: 20px 16px; gap: 14px; border-radius: 14px; } }

/* Footer: the disclaimer in a box with an orange edge, then the copyright and the policy links */
footer.legal { text-align: left; border-top: 1px solid var(--line); padding: 36px 0 30px; margin-top: 24px; font-size: 13.5px; }
footer.legal .wrap { display: block; }
footer.legal .disclaimer-box { margin: 0; padding: 18px 22px; background: color-mix(in srgb, var(--bg) 70%, var(--surface)); border: 1px solid var(--line);
  border-left: 4px solid var(--orange-ink); border-radius: var(--radius); color: var(--muted); line-height: 1.6; text-align: left; }
footer.legal .disclaimer-box b { color: var(--text); }
footer.legal .disclaimer-box a { color: var(--blue-ink); }
footer.legal .foot-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px 20px; margin-top: 20px; }
footer.legal .legal-links { display: flex; flex-wrap: wrap; gap: 6px 18px; white-space: normal; }
footer.legal .built { opacity: .75; }
@media (max-width: 640px) { footer.legal { padding-top: 24px; font-size: 13px; } footer.legal .disclaimer-box { padding: 14px 14px; } footer.legal .foot-row { flex-direction: column; align-items: flex-start; } }
"""
CSS += """
.section-head h2 + .more { margin-top: 0; }
.home-posts .post-card .meta { gap: 4px 8px; }
"""
CSS += """
.side-box .eyebrow a { color: inherit; font: inherit; padding: 0; }
.side-box nav, .read-side nav { display: block; }
.read-side .side-box { padding: 18px 16px; }
.read-side nav a { padding: 7px 10px; font-size: 13.75px; border-bottom: 0; }
.read-side .side-toc a { padding: 4px 0; font-size: 14px; }
.read-side .series-box { padding: 18px 16px; border-left-width: 1px; }
.read-side .series-box .series-name { font-size: 1.05rem; }
.read-side .learn-parts { gap: 6px; }
.read-side .learn-parts a, .read-side .learn-parts .here > span { padding: 8px 10px; font-size: 13.5px; }
.read-side .learn-parts b { font-size: 13.75px; line-height: 1.35; }
.book-toc a, .book-toc li > * { border-radius: 10px; }
"""
CSS += """
footer.legal .foot-row { width: 100%; }
.home-hero h1 { color: var(--text); }
body:has(.home-hero) { --bg: var(--surface); }
body:has(.home-hero) header.site { box-shadow: 0 1px 0 var(--line); }
.top-drop { position: relative; display: flex; }
header.site .drop-btn { display: flex; align-items: center; gap: 4px; padding: 0 12px; margin-bottom: -1px; background: none; border: 0; border-bottom: 2px solid transparent;
  font: 500 15px var(--font-body); color: var(--muted); cursor: pointer; white-space: nowrap; }
.drop-btn svg { width: 15px; height: 15px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; transition: transform .15s; }
.drop-btn:hover { color: var(--text); }
.drop-btn.active { color: var(--orange-ink); border-bottom-color: var(--orange-ink); font-weight: 600; }
.top-drop .drop { display: none; position: absolute; top: calc(100% - 6px); left: 0; min-width: 250px; padding: 8px; background: var(--surface); border: 1px solid var(--line);
  border-radius: 12px; box-shadow: 0 16px 36px -18px rgba(15, 23, 42, .35); z-index: 30; }
.top-drop:hover .drop, .top-drop:focus-within .drop { display: grid; gap: 2px; }
.top-drop:hover .drop-btn svg, .top-drop:focus-within .drop-btn svg { transform: rotate(180deg); }
header.site .top-drop .drop a { display: block; padding: 9px 12px; border: 0; margin: 0; border-radius: 8px; color: var(--text); font-size: 14.5px; font-weight: 500; }
header.site .top-drop .drop a:hover { background: var(--bg); text-decoration: none; }
header.site .top-drop .drop a[aria-current] { color: var(--orange-ink); }
"""
CSS += """
/* the three bars sit at the right now (pattern), so the menu panel opens from the right */
@media (max-width: 1024px) {
  html.menu-js.menu-open header.site #site-menu { inset: 0 0 auto auto; padding-left: 14px; padding-right: max(12px, env(safe-area-inset-right, 0px));
    box-shadow: -8px 0 32px rgba(7, 22, 49, .35); border-radius: 0 0 0 12px; }
}
"""
CSS += """
.card.lesson:not(.mini) .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; }
.card.lesson:not(.mini) .badge.checked { margin-left: auto; background: none; border: 0; padding: 0; color: var(--muted); text-transform: none; letter-spacing: 0; font-weight: 500; font-size: 13px; }
"""
CSS += """
/* Phones, as in the mobile pattern file (Butch 2026-11-23): picture right after the words, then the two buttons full width, one under the other;
   the three bars in a small grey circle */
@media (max-width: 640px) {
  .home-hero { display: flex; flex-direction: column; gap: 0; }
  .home-copy { display: contents; }
  .home-hero .eyebrow { order: 1; } .home-hero h1 { order: 2; } .home-hero .lead { order: 3; }
  .home-art { order: 4; margin-top: 22px; }
  .home-hero .btns { order: 5; flex-direction: column; flex-wrap: nowrap; gap: 10px; margin-top: 22px; }
  .home-hero .btn { display: block; width: 100%; text-align: center; padding: 14px 16px; }
}
@media (max-width: 1024px) {
  html.menu-js .menu-btn { width: 36px; height: 36px; margin-right: 0; border-radius: 50%; border: 1px solid var(--line); background: var(--bg); color: var(--text); }
  .menu-btn svg { width: 17px; height: 17px; }
  .menu-btn svg path { stroke: currentColor !important; }
}
"""
CSS += """
@media (max-width: 640px) { .home-hero { align-items: stretch; text-align: left; } .home-hero .btns { align-items: stretch; } .home-art { align-self: stretch; } }
"""

# ---- Blog post pattern (Butch 2026-11-23, cybersecurity_series_part_2_desktop_blog_preview) ----
CSS += """
.post-top { display: flex; align-items: center; justify-content: space-between; gap: 6px 16px; flex-wrap: wrap; }
.post-top .back-all { font-size: 15.5px; font-weight: 600; white-space: nowrap; }
.post-top .crumbs { margin: 0; font-size: 14px; }
.post-top .crumbs a { color: var(--muted); font-weight: 500; }
.post-top .crumbs li:nth-child(2) a { color: var(--orange-ink); }
.post-top .crumbs [aria-current] { color: var(--text); font-weight: 500; }
.post-top + .post { margin-top: 18px; }
/* post card: rounded, dark-green-blue-violet bar across the top */
.blog-col .post { border-radius: 18px; overflow: hidden; box-shadow: 0 1px 2px rgba(15, 23, 42, .04); padding-top: 44px; }
.blog-col .post::before { left: 0; right: 0; top: 0; height: 5px; border-radius: 0; background: linear-gradient(90deg, #0f172a, #059669 35%, #10b981 50%, #3b82f6 75%, #7c3aed); }
.post h1 { font-weight: 800; letter-spacing: -0.03em; }
.post .byline { margin-top: 10px; }
.post .series-line { margin-top: 2px; }
/* Listen: a panel with the progress line always shown */
.post .listen, .notes-page .listen { border: 1px solid var(--line); border-radius: 14px; background: color-mix(in srgb, var(--bg) 55%, var(--surface)); padding: 12px 14px 22px; margin: 18px 0 4px; position: relative; }
.post .listen .listen-progress, .notes-page .listen .listen-progress { display: block; left: 14px; right: 14px; bottom: 10px; }
.post .listen button, .notes-page .listen button { font-size: 14.5px; }
.post .listen-time, .notes-page .listen-time { margin-left: auto; }
.post .listen:not([data-state="idle"]), .notes-page .listen:not([data-state="idle"]) { position: sticky; padding: 10px 14px 22px; }
.post .lead { color: var(--text); opacity: .88; margin-top: 22px; }
.post hr.lead-rule { border: 0; border-top: 1px solid var(--line); margin: 22px 0 26px; }
/* side column: one card holding In this article, the series and the author */
.side-card { background: var(--surface); border: 1px solid var(--line); border-radius: 18px; padding: 22px; display: grid; gap: 18px; }
.side-card > .side-box { border-radius: 14px; }
.side-card > .side-toc { border: 0; padding: 0; background: none; }
.side-series-head { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 8px; }
.side-series-head .eyebrow { margin: 0; color: var(--violet-ink); font: 700 12px var(--font-body); letter-spacing: .14em; text-transform: uppercase; padding: 0; border: 0; }
.side-series-head .muted { font-size: 12.5px; font-weight: 600; }
.read-side .side-series a, .read-side .side-series .here > span { display: block; padding: 6px 10px; border-radius: 8px; color: var(--muted); font-size: 13.75px; font-weight: 500; line-height: 1.4; border: 1px solid transparent; }
.read-side .side-series a:hover { color: var(--text); background: var(--bg); text-decoration: none; }
.read-side .side-series .here > span { color: var(--violet-ink); font-weight: 700; background: color-mix(in srgb, var(--violet) 14%, var(--surface)); border-color: color-mix(in srgb, var(--violet) 45%, transparent); }
.side-author .side-name { font-size: 1.1rem; line-height: 1.3; }
.side-author p { text-align: justify; hyphens: auto; }
.side-author p:last-child { text-align: left; }
@media (min-width: 1025px) { .read-side { padding-top: 48px; } }
@media (max-width: 640px) {
  .post-top .back-all { font-size: 14.5px; } .post-top .crumbs { font-size: 13px; }
  .blog-col .post { border-radius: 14px; padding-top: 32px; }
  .post .listen, .notes-page .listen { padding: 10px 10px 20px; } .post .listen .listen-progress, .notes-page .listen .listen-progress { left: 10px; right: 10px; }
}
"""
CSS += """
.read-side .side-series-head a.eyebrow { padding: 0; margin: 0; border: 0; color: var(--violet-ink); font: 700 12px var(--font-body); letter-spacing: .14em; line-height: 1.4; }
.side-series-head .muted { white-space: nowrap; }
.post-top { max-width: var(--max); }
.post-top + .read-grid .post { margin-top: 18px; }
.post .lead { text-align: left; hyphens: manual; }
@media (min-width: 1025px) { .read-grid:not(.side-left) .read-side { position: static; max-height: none; overflow: visible; padding-top: 18px; } }
"""
CSS += """
.read-side .side-author .side-name { text-align: left; hyphens: manual; }
.read-side .side-author .eyebrow { color: var(--orange-ink); }
.post .lead { max-width: none; }
"""

# ---- Phone menu from the mobile pattern file (Butch 2026-11-23): round button + page label, floating rounded card ----
CSS += """
.phone-row { display: none; }
@media (max-width: 1024px) {
  header.site .wrap { flex-wrap: wrap; row-gap: 0; min-height: 0; }
  header.site .brand-line { padding: 12px 0 10px; }
  .phone-row { display: flex; align-items: center; gap: 10px; width: 100%; position: relative; padding: 9px 0; border-top: 1px solid var(--line); }
  html.menu-js .menu-btn { order: 0; margin: 0; width: 32px; height: 32px; flex: none; border-radius: 50%; border: 1px solid var(--line);
    background: color-mix(in srgb, var(--bg) 70%, var(--surface)); color: var(--text); display: grid; place-content: center; }
  .menu-btn svg { width: 16px; height: 16px; }
  .menu-btn .i-close { display: none; fill: none; stroke: currentColor; stroke-width: 2.2; stroke-linecap: round; }
  html.menu-open .menu-btn svg:not(.i-close) { display: none; }
  html.menu-open .menu-btn .i-close { display: block; }
  .page-label { color: var(--orange-ink); font: 700 12px/1.3 var(--font-body); letter-spacing: .14em; text-transform: uppercase; }
  .home-hero > .home-copy > .eyebrow, .home-hero > .eyebrow { display: none; }
  html.menu-open, html.menu-open body { overflow: visible; }
  html.menu-js.menu-open header.site::before { content: none; }
  html.menu-js header.site #site-menu { display: none; }
  html.menu-js.menu-open header.site #site-menu {
    display: grid !important; gap: 2px; position: absolute !important; inset: calc(100% - 2px) auto auto 0 !important; width: min(300px, 82vw) !important;
    height: auto; max-height: 72dvh; overflow-y: auto; margin: 0; padding: 8px !important; box-sizing: border-box; flex-direction: column;
    background: var(--surface); border: 1px solid var(--line); border-radius: 16px; box-shadow: 0 18px 40px -16px rgba(15, 23, 42, .4); z-index: 50; }
  html.menu-js.menu-open header.site #site-menu a[href], html.menu-js.menu-open header.site #site-menu summary {
    display: flex; justify-content: space-between; align-items: center; gap: 8px; margin: 0; padding: 10px 14px; border: 1px solid transparent; border-top: 1px solid transparent;
    border-radius: 10px; color: var(--text); font: 600 15.5px/1.3 var(--font-body); white-space: nowrap; cursor: pointer; }
  html.menu-js.menu-open header.site #site-menu a[href]:hover, html.menu-js.menu-open header.site #site-menu summary:hover { background: var(--bg); text-decoration: none; }
  html.menu-js.menu-open header.site #site-menu > a.active { background: #fefce8; border-color: #fde68a; color: var(--orange-ink); }
  html.menu-js.menu-open header.site #site-menu .pm-group a[href] { padding: 8px 14px 8px 28px; font-weight: 500; font-size: 14.5px; }
  html.menu-js.menu-open header.site #site-menu .pm-group a.active, html.menu-js.menu-open header.site #site-menu summary.active { color: var(--orange-ink); }
  .pm-group summary { list-style: none; }
  .pm-group summary::-webkit-details-marker { display: none; }
  .pm-group summary svg { width: 14px; height: 14px; fill: none; stroke: var(--muted); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; transform: rotate(-90deg); transition: transform .15s; }
  .pm-group[open] summary svg { transform: none; }
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) html.menu-js.menu-open header.site #site-menu > a.active { background: rgba(250, 204, 21, .12); border-color: rgba(250, 204, 21, .35); } }
"""
CSS += """
@media (max-width: 1024px) {
  html.menu-js.menu-open header.site #site-menu > *, html.menu-js.menu-open header.site #site-menu .pm-group > * { width: 100%; box-sizing: border-box; margin: 0; }
  html.menu-js.menu-open header.site #site-menu details { padding: 0; border: 0; background: none; display: block; }
}
"""
CSS += """
@media (max-width: 1024px) { html.menu-js.menu-open header.site #site-menu a[href], html.menu-js.menu-open header.site #site-menu summary { width: 100% !important; max-width: none !important; } }
"""
CSS += """
@media (max-width: 1024px) { html.menu-js.menu-open header.site #site-menu { grid-template-columns: minmax(0, 1fr) !important; justify-content: stretch !important; align-items: stretch !important; } }
"""

# ---- The books (ALTOS book, Python for Beginners) are read online only (Butch 2026-11-23, 2026-12-10): no long-press menu, no selecting, no printing ----
CSS += """
.book-text, .book-text * { -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; }
.book-text img { pointer-events: none; }
@media print {
  body:has(.book-col) header.site, body:has(.book-col) main, body:has(.book-col) footer.legal { display: none !important; }
  body:has(.book-col)::before { content: "Printing is turned off for the books on this site. Please read them online at aumahinay.dev."; display: block; padding: 40px; font: 16px/1.5 sans-serif; }
}
"""

# ---- Menu on the same line as "Butch Mahinay" (Butch 2026-11-23) ----
CSS += """
@media (min-width: 1025px) {
  header.site .top-nav a, header.site .drop-btn { padding-bottom: 15px; }  /* links sit level with the name, not the tagline */
}
@media (max-width: 1024px) {
  header.site .wrap { position: relative; flex-wrap: nowrap; align-items: flex-start; }
  .phone-row { display: contents; }
  .phone-row .page-label { display: none; }
  html.menu-js .menu-btn { margin: 10px 0 0 auto; }
  .home-hero > .home-copy > .eyebrow, .home-hero > .eyebrow { display: block; }
  html.menu-js.menu-open header.site #site-menu { inset: calc(100% + 2px) max(10px, env(safe-area-inset-right, 0px)) auto auto !important; }
}
"""
# ---- Blog list cards + footer, from Butch's mock-up (2026-11-23) ----
CSS += """
.post-card { border-radius: 16px; padding: 34px 40px 30px; box-shadow: 0 1px 3px rgba(15, 23, 42, .06), 0 1px 2px rgba(15, 23, 42, .04); }
.post-card h2 { margin-top: 16px; font-weight: 800; letter-spacing: -.01em; text-wrap: pretty; }
.post-card h2 a { color: var(--primary); font-weight: 800; }
.post-card h2 a:hover { color: color-mix(in srgb, var(--primary) 75%, #000); }
.post-card .teaser { margin-top: 14px; line-height: 1.65; }
.post-card .more { margin-top: 18px; color: var(--primary); font-weight: 700; }
.home-posts .post-card { padding: 22px 24px; }
footer.legal { font-size: 14.5px; }
footer.legal .disclaimer-box { padding: 22px 28px; line-height: 1.75; text-align: justify; -webkit-hyphens: auto; hyphens: auto; }
footer.legal .legal-links { gap: 6px 26px; }
footer.legal .legal-links a { font-weight: 400; }
@media (max-width: 640px) {
  .post-card { padding: 22px 20px 20px; }
  footer.legal { font-size: 13.5px; }
  footer.legal .disclaimer-box { padding: 16px 16px; line-height: 1.65; }
}
"""
CSS += """
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .post-card h2 a, :root:not([data-theme="light"]) .post-card .more { color: var(--blue-ink); } }
:root[data-theme="dark"] .post-card h2 a, :root[data-theme="dark"] .post-card .more { color: var(--blue-ink); }
"""
# ---- Phone menu button on the LEFT of "Butch Mahinay" (Butch 2026-11-23) ----
CSS += """
@media (max-width: 1024px) {
  html.menu-js .menu-btn { order: -1; margin: 10px 12px 0 0; }
  html.menu-js.menu-open header.site #site-menu { inset: calc(100% + 2px) auto auto max(10px, env(safe-area-inset-left, 0px)) !important; }
}
"""
# ---- Tight top row: menu button nearly touching "Butch Mahinay" (Butch 2026-11-24) ----
CSS += """
@media (max-width: 1024px) {
  header.site .wrap { gap: 0 6px; padding-left: max(10px, env(safe-area-inset-left, 0px)); padding-right: max(10px, env(safe-area-inset-right, 0px)); }
  html.menu-js .menu-btn { margin: 3px 0 0 0; }
  header.site .brand-line { padding: 8px 0 7px; }
  html.menu-js.menu-open header.site #site-menu { inset: calc(100% + 2px) auto auto max(6px, env(safe-area-inset-left, 0px)) !important; }
}
"""
# ---- One author head everywhere: About page, author card, side box (Butch 2026-11-24) ----
CSS += """
.author-top { display: flex; align-items: center; gap: 16px; padding-bottom: 14px; margin-bottom: 14px; border-bottom: 1px solid var(--line); }
.author-top .author-photo { width: 76px; height: 76px; min-width: 0; max-width: none; margin: 0; flex: none; aspect-ratio: 1 / 1; object-fit: cover; }
.author-top p, .author-top h1 { margin: 0; text-align: left; }
.author-top .author-name { font: 700 1.2em/1.2 var(--font-display); color: var(--text); letter-spacing: 0; }
.author-top .author-name a { color: var(--text); }
.author-top .author-name::after { display: none; }
.author-top .author-roles { margin-top: 4px !important; font: 600 15.2px/1.4 var(--font-display); color: var(--violet-ink); }
.author-top .author-roles span { display: block; }
/* About page: the same head, a little larger, in a card */
main .author-top:has(h1) { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 22px 26px; margin: 4px 0 18px; gap: 22px; }
main .author-top:has(h1) .author-photo { width: 110px; height: 110px; }
main .author-top h1.author-name { font-size: clamp(1.35rem, 2.6vw, 1.9rem); }
main .author-top:has(h1) .author-roles { font-size: clamp(15.2px, 1.6vw, 18px); margin-top: 6px !important; }
/* Side box on computers: smaller photo, name may wrap */
.side-author .author-top { gap: 12px; padding-bottom: 12px; margin-bottom: 12px; }
.side-author .author-top .author-photo { width: 54px; height: 54px; }
.side-author .author-top .author-name { font-size: 1rem; white-space: normal; }
.side-author .author-top .author-roles { font-size: 12.6px; }
@media (max-width: 640px) {
  .author-top { gap: 12px; }
  .author-top .author-photo { width: 60px; height: 60px; }
  main .author-top:has(h1) { padding: 16px 14px; gap: 14px; }
  main .author-top:has(h1) .author-photo { width: 76px; height: 76px; }
  main .author-top h1.author-name { white-space: nowrap; font-size: min(1.25rem, calc((100vw - 150px) / 16.2)); }
  main .author-top:has(h1) .author-roles { font-size: min(15.2px, calc((100vw - 150px) / 17.5)); }
}
"""
# ---- Book About the Author: the same author head, short text (Butch 2026-11-24) ----
CSS += """
.book-text .author-top { margin-top: 16px; }
.book-text .author-top p, .book-text .author-top .author-name { text-align: left !important; hyphens: manual; }
@media (max-width: 640px) {
  .book-text .author-top .author-name { white-space: nowrap; font-size: min(1.2em, calc((100vw - 150px) / 16.2)); }
  .book-text .author-top .author-roles { font-size: min(15.2px, calc((100vw - 150px) / 17.5)); }
}
"""
# ---- Jump-to spots clear the taller computer top bar (Butch 2026-11-24: pages that don't direct properly) ----
CSS += """
@media (min-width: 1025px) {
  #altos, #blog-cats, .post h3[id], .book-part, .book-text h2, .glossary .term { scroll-margin-top: 96px; }
  #english-exam-vocabulary { scroll-margin-top: 104px; }
}
"""

# ---- Light by default, dark only by choice (Butch 2026-11-27) ----
# The site opens light (white) even when the phone or computer is set to dark. A small sun/moon button in the top bar
# switches to dark and remembers the choice. Every dark rule written for the device setting is turned into a
# rule for <html data-theme="dark">, so the button gives exactly the same dark look as before.
import re as _re


def _dark_by_choice(css):
    out, i, head = [], 0, "@media (prefers-color-scheme: dark) {"
    while True:
        j = css.find(head, i)
        if j < 0:
            out.append(css[i:])
            return "".join(out)
        out.append(css[i:j])
        k, depth = j + len(head), 1
        while depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        inner = css[j + len(head):k - 1]
        inner = inner.replace(':root:not([data-theme="light"]) html', 'html[data-theme="dark"]')
        out.append(inner.replace(':root:not([data-theme="light"])', ':root[data-theme="dark"]'))
        i = k


CSS = _dark_by_choice(CSS)
# the sun/moon and search buttons and the search panel; the ALTOS demo pages use them too (altos_demo.py, 2026-12-04)
TOOLS_CSS = """
.theme-btn { flex: none; align-self: center; display: grid; place-content: center; width: 34px; height: 34px; padding: 0; margin-left: auto;
  border-radius: 50%; border: 1px solid var(--line); background: var(--surface); color: var(--text); cursor: pointer; transition: border-color .15s, color .15s; }
.theme-btn:hover, .theme-btn:focus-visible { border-color: var(--gold-ink); color: var(--gold-ink); }
.theme-btn svg { width: 17px; height: 17px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.theme-btn .i-sun { display: none; }
:root[data-theme="dark"] .theme-btn .i-sun { display: block; }
:root[data-theme="dark"] .theme-btn .i-moon { display: none; }
@media (min-width: 1025px) { .theme-btn { margin-left: 6px; } }
/* site search (Butch 2026-12-02): magnifier beside the dark mode button opens a navy and gold search panel */
.search-btn { flex: none; align-self: center; display: grid; place-content: center; width: 34px; height: 34px; padding: 0; margin: 0 8px 0 auto;
  border-radius: 50%; border: 1px solid var(--line); background: var(--surface); color: var(--text); cursor: pointer; transition: border-color .15s, color .15s; }
.search-btn + .theme-btn { margin-left: 0; }
.search-btn:hover, .search-btn:focus-visible { border-color: var(--gold-ink); color: var(--gold-ink); }
.search-btn svg { width: 17px; height: 17px; fill: none; stroke: currentColor; stroke-width: 2.2; stroke-linecap: round; }
@media (min-width: 1025px) { .search-btn { margin-left: 6px; } }
/* search panel 15% smaller, all screens (Butch 2026-12-02) */
#search-panel { position: fixed; inset: 0; z-index: 50; background: rgba(7, 22, 52, .55); display: none; }
#search-panel.open { display: block; }
#search-panel .sp-box { max-width: 612px; margin: 59.5px auto 0; background: var(--bg); border-top: 4px solid var(--gold); border-radius: 10.2px;
  box-shadow: 0 17px 42.5px rgba(0, 0, 0, .35); overflow: hidden; max-height: calc(100dvh - 93.5px); display: flex; flex-direction: column; }
#search-panel .sp-head { display: flex; align-items: center; gap: 8.5px; padding: 10.2px 11.9px; background: var(--navy); }
#search-panel .sp-head svg { width: 18.7px; height: 18.7px; fill: none; stroke: var(--gold); stroke-width: 2.4; stroke-linecap: round; flex: none; }
#search-panel input { flex: 1; min-width: 0; font: inherit; font-size: 0.935rem; padding: 7.65px 10.2px; border-radius: 6.8px; border: 0;
  background: #fff; color: #0d1d3d; color-scheme: light; outline: 2px solid transparent; }
#search-panel input:focus { outline-color: var(--gold); }
#search-panel .sp-close { background: none; border: 0; color: #fff; font: inherit; font-size: 0.765rem; cursor: pointer; padding: 5.1px; }
#search-panel .sp-close:hover, #search-panel .sp-close:focus-visible { color: var(--gold); }
#search-panel .sp-count { padding: 8.5px 13.6px 3.4px; font-size: 0.722rem; color: var(--muted); }
#search-panel .sp-body { overflow: auto; min-height: 0; flex: 1 1 auto; overscroll-behavior: contain; }
#search-panel ul { list-style: none; margin: 0; padding: 3.4px 6.8px 10.2px; }
/* best-answer card (Butch 2026-12-03): the FAQ answer, Glossary meaning or page section that answers the question */
#search-panel #sp-answer:empty { display: none; }
#search-panel .sp-ans { display: block; margin: 6.8px 6.8px 3.4px; padding: 10.2px 11.9px 9.35px; border-radius: 10.2px; text-decoration: none;
  color: var(--text); background: rgba(246, 196, 83, .13); border: 1px solid rgba(246, 196, 83, .7); border-left: 4px solid var(--gold); }
#search-panel .sp-ans:hover, #search-panel .sp-ans:focus-visible { background: rgba(246, 196, 83, .22); }
#search-panel .sp-ans-top { display: flex; align-items: center; gap: 6px; margin-bottom: 3.4px; }
#search-panel .sp-ans-top .sp-k { margin: 0; }
#search-panel .sp-ans-tag { font-size: 0.68rem; font-weight: 800; letter-spacing: .04em; text-transform: uppercase; color: var(--navy); }
:root[data-theme="dark"] #search-panel .sp-ans-tag { color: var(--gold); }
#search-panel .sp-ans-q { display: block; font-weight: 700; font-size: .9em; line-height: 1.3; text-align: left; }
#search-panel .sp-ans-a { display: block; font-size: 0.8rem; line-height: 1.5; margin-top: 4px; text-align: left; }
#search-panel .sp-ans-from { display: block; font-size: 0.7rem; color: var(--muted); margin-top: 5px; text-align: left; }
#search-panel .sp-ans-more { display: inline-block; font-size: 0.75rem; font-weight: 700; color: #12397f; margin-top: 5px; }
:root[data-theme="dark"] #search-panel .sp-ans-more { color: var(--gold); }
#search-panel .sp-ans-note { display: block; font-size: 0.64rem; color: var(--muted); margin-top: 4px; text-align: left; }
#search-panel .sp-sec { font-weight: 700; color: var(--text); }
#search-panel li a { display: block; padding: 8.5px; border-radius: 6.8px; text-decoration: none; color: var(--text); border-bottom: 1px solid var(--line); }
#search-panel li a:hover, #search-panel li a:focus-visible { background: rgba(246, 196, 83, .15); }
#search-panel .sp-k { display: inline-block; font-size: 0.612rem; font-weight: 700; letter-spacing: .03em; text-transform: uppercase;
  padding: 1.7px 6.8px; border-radius: 999px; margin-bottom: 3.4px; color: #fff; background: #50617f; }
#search-panel .k-post { background: #12397f; } #search-panel .k-lesson { background: #2e7d4f; } #search-panel .k-note { background: #6f50b8; }
#search-panel .k-gl { background: #2e7d6b; } #search-panel .k-faq { background: #8a5a00; } #search-panel .k-calc { background: #c4513b; } #search-panel .k-book { background: #9a6500; } #search-panel .k-vocab { background: #2a6fb8; }
#search-panel .sp-t { display: block; font-size: .85em; font-weight: 700; line-height: 1.3; text-align: left; }
#search-panel .sp-d { display: block; font-size: 0.748rem; color: var(--muted); line-height: 1.4; margin-top: 1.7px; text-align: left; }
#search-panel mark { background: rgba(246, 196, 83, .55); color: inherit; padding: 0 1px; border-radius: 1.7px; }
@media (max-width: 640px) {
  .search-btn { width: 32px; height: 32px; margin-right: 6px; }
  #search-panel { background: var(--bg); }
  #search-panel .sp-box { margin: 0; border-radius: 0; max-height: 100dvh; height: 100dvh; box-shadow: none; border-top: 0; }
  #search-panel .sp-head { padding: 8.5px; }
}
"""
CSS += TOOLS_CSS
CSS += """
/* Figures follow the chosen mode (Butch 2026-11-27): in dark mode, white-paper charts and diagrams turn dark
   (colours flipped, then blended onto the navy page). Photos and screenshots stay as they are. */
:root[data-theme="dark"] figure.chart img, :root[data-theme="dark"] figure.diagram img {
  filter: invert(1) hue-rotate(180deg) brightness(1.3) saturate(1.3); mix-blend-mode: screen; box-shadow: none; border-color: transparent; }
"""

# ---- RPT Calculator upgrade (Butch 2026-12-01): Pateros, idle land, renewable energy, RA 12001 cap, earlier years ----
CSS += """
.rpt-form .check-line { display: flex; margin-top: 12px; align-items: flex-start; }
.rpt-form .check-line input { flex: 0 0 auto; margin-top: 3px; }
.rpt-btn { font: 600 .93em var(--font-body); color: var(--panel-ink); background: var(--bg); border: 1.5px solid var(--panel-ink);
  border-radius: 10px; padding: 9px 16px; cursor: pointer; }
.rpt-btn:hover { background: color-mix(in srgb, var(--panel-ink) 8%, var(--bg)); }
.rpt-form .add-year { margin-top: 12px; }
.rpt-form .year-row { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 12px; align-items: end; max-width: 664px;
  padding-bottom: 10px; border-bottom: 1px dashed var(--line); }
.rpt-form .year-row input { width: 100%; box-sizing: border-box; }
.rpt-form .y-remove { font: 600 .86em var(--font-body); color: var(--muted); background: none; border: 1.5px solid var(--line);
  border-radius: 10px; cursor: pointer; }
.rpt-form .y-remove:hover { color: var(--text); border-color: var(--muted); }
.rpt-table [hidden] { display: none; }
.rpt-form .y-remove { grid-column: 1 / -1; justify-self: start; margin-top: 8px; padding: 6px 12px; }
.rpt-form .year-row select { width: 100%; }
@media print {
  body:has(.rpt-result) header.site, body:has(.rpt-result) footer.legal, body:has(.rpt-result) main > *:not(.rpt-result) { display: none !important; }
  .rpt-result { border: 0; box-shadow: none; }
}
"""
CSS += """
.rpt-table.years th:first-child { min-width: 9em; }
.rpt-table.years small { display: inline-block; white-space: normal; line-height: 1.35; }
"""
CSS += """
.rpt-table.stmt th:first-child { min-width: 7.5em; }
.rpt-table.stmt td:nth-child(2) { color: var(--muted); }
.rpt-table.stmt tr.phase th { font-weight: 400; font-style: italic; color: var(--muted); padding-left: 1.2em; }
"""
CSS += """
.rpt-result .hint { display: block; margin: 8px 0 0; font-size: .86em; color: var(--muted); text-align: left; }
@media (max-width: 640px) {
  .rpt-table.stmt { font-size: .8em; }
  .rpt-table.stmt th, .rpt-table.stmt td { padding: 7px 5px; }
  .rpt-table.stmt th:first-child { min-width: 6.2em; }
}
"""
# step 5 as a schedule like a notice of delinquency (Butch 2026-12-01)
CSS += """
.rpt-form .year-head, .rpt-form .year-row { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1.2fr) minmax(0, .9fr) 36px;
  gap: 6px 8px; align-items: center; max-width: 664px; }
.rpt-form .year-head { margin-top: 12px; font-weight: 600; font-size: .86em; color: var(--muted); }
.rpt-form .year-row { padding: 6px 0; border-bottom: 1px dashed var(--line); }
.rpt-form .year-row input, .rpt-form .year-row select { width: 100%; max-width: none; box-sizing: border-box; margin: 0;
  font: 500 16px var(--font-body); padding: 0 8px; height: 42px; }
.rpt-form .year-row input[type=text] { color: var(--text); background: var(--bg); border: 1.5px solid var(--line); border-radius: 8px; }
.rpt-form .year-row input.bad { border-color: #c0392b; }
.rpt-form .y-remove { grid-column: auto; justify-self: center; margin: 0; padding: 0; width: 34px; height: 34px; font-size: 1.2em; line-height: 1; }
@media (max-width: 640px) {
  .rpt-form .year-head, .rpt-form .year-row { grid-template-columns: minmax(0, 1.4fr) minmax(0, 1.05fr) minmax(0, 1fr) 30px; gap: 6px 5px; }
  .rpt-form .year-row input, .rpt-form .year-row select { font-size: 15px; padding: 0 6px; height: 40px; }
  .rpt-form .y-remove { width: 30px; height: 30px; }
}
"""
CSS += """
.rpt-form .year-row select { padding-right: 2px; }
"""
# step 5 with the built-in provincial rates: fixed lines of years, like the notice of delinquency (Butch 2026-12-01)
CSS += """
.rpt-form .bk-head, .rpt-form .bk-row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr) 52px; gap: 0 8px;
  align-items: center; max-width: 520px; }
.rpt-form .bk-head { margin-top: 12px; padding-bottom: 6px; font-weight: 600; font-size: .86em; color: var(--muted); border-bottom: 1.5px solid var(--line); }
.rpt-form .bk-row { padding: 5px 0; border-bottom: 1px dashed var(--line); }
.rpt-form .bk-row label { font-weight: 700; font-variant-numeric: tabular-nums; }
.rpt-form .bk-row label small { display: block; font-weight: 400; font-size: .8em; color: var(--muted); }
.rpt-form .bk-row input { width: 100%; max-width: none; height: 42px; padding: 0 10px; }
.rpt-form .bk-row input::placeholder { color: var(--muted); opacity: .7; }
.rpt-form .bk-now { border-bottom: 0; border-top: 1.5px solid var(--line); margin-top: 2px; }
.rpt-form .bk-now input[readonly] { background: var(--line); }
"""
CSS += """
.rpt-form .bk-old .bk-pen { grid-column: 2; margin-top: 6px; width: 100%; height: 42px; padding: 0 10px; }
"""
CSS += """
.rpt-form .bk-pen-label { margin-top: 6px; font-size: .8em; color: var(--muted); line-height: 1.3; }
"""
CSS += """
.rpt-form input[type=number] { -moz-appearance: textfield; appearance: textfield; }
.rpt-form input[type=number]::-webkit-outer-spin-button, .rpt-form input[type=number]::-webkit-inner-spin-button { -webkit-appearance: none; margin: 0; }
"""
CSS += """
/* S (same) / B (break) beside each fixed year box of the RPT calculator */
.rpt-form .bk-row select.bk-mode { width: 100%; max-width: none; height: 42px; padding: 0 4px; text-align: center; font-weight: 700; }
"""
CSS += """
/* Start Here page (Butch 2026-12-02): numbered steps, each in one ALTOS colour */
.guide { display: grid; gap: 14px; margin-top: 20px; }
.guide-step { --c: var(--gold); --ci: var(--gold-ink); padding: 18px 20px; background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--c); border-radius: var(--radius); }
.guide-step.blue { --c: var(--blue); --ci: var(--blue-ink); }
.guide-step.green { --c: var(--green); --ci: var(--green-ink); }
.guide-step.violet { --c: var(--violet); --ci: var(--violet-ink); }
.guide-step.coral { --c: var(--coral); --ci: var(--coral-ink); }
.guide-step .step-head { display: flex; align-items: center; gap: 12px; }
.guide-step .step-num { flex: none; width: 38px; height: 38px; border-radius: 50%; display: grid; place-items: center; background: var(--navy); color: var(--c); font: 700 1.15rem var(--font-display); }
.guide-step .eyebrow { margin: 0 0 2px; color: var(--ci); }
.guide-step h2 { margin: 0; }
.guide-step h2::after { display: none; }
.guide-step > p { margin: 10px 0 0; }
.guide-step .related { margin-top: 12px; }
.guide-step .related-card .badge { --ci: var(--ci); }
.guide-step .step-more { margin: 10px 0 0; text-align: left; }
@media (max-width: 640px) { .guide-step { padding: 14px 12px; } .guide-step .step-num { width: 32px; height: 32px; font-size: 1rem; } }
"""
CSS += """
/* Tighter top menu (Butch 2026-12-02): eight entries closer together so the tagline under the name shows in full */
@media (min-width: 1025px) {
  .top-nav { gap: 0; }
  header.site .top-nav a, header.site .drop-btn { padding-left: 9px; padding-right: 9px; }
}
@media (min-width: 1025px) and (max-width: 1199px) {
  header.site .top-nav a, header.site .drop-btn { padding-left: 6px; padding-right: 6px; }
}
"""
CSS += """
/* RPT calculator: step 2 special cases (pay only some years, back taxes, no penalty) */
.rpt-form .rpt-special { margin-top: 14px; border-top: 1px dashed var(--line); padding-top: 10px; }
.rpt-form .rpt-special summary { cursor: pointer; font-weight: 700; }
.rpt-form .rpt-special[open] summary { margin-bottom: 8px; }
"""
CSS += """
/* RPT calculator: computation laid out like the province's computation slide */
.rpt-result .comp-head { display: grid; grid-template-columns: 1fr 1fr; gap: 2px 18px; margin: 6px 0 10px; font-size: .92em; }
.rpt-result .comp-head > div { display: flex; gap: 6px; flex-wrap: wrap; }
.rpt-result .comp-head dt { color: var(--muted); margin: 0; }
.rpt-result .comp-head dd { margin: 0; font-weight: 700; }
.rpt-table.comp th:first-child { text-align: left; }
.rpt-table.comp th small { display: block; font-weight: 400; font-style: italic; font-size: .8em; color: var(--muted); }
.rpt-table.comp tfoot td.lbl { text-align: right; font-weight: 700; font-style: italic; }
.rpt-table.comp tfoot td.lbl small { display: block; font-weight: 400; font-size: .8em; color: var(--coral, #c0392b); }
.rpt-table.comp tfoot td { font-weight: 700; font-style: italic; }
.rpt-table.comp tfoot tr.grand-row td.grand { color: var(--coral, #c0392b); font-size: 1.15em; font-style: normal; }
@media (max-width: 640px) { .rpt-result .comp-head { grid-template-columns: 1fr; } }
"""

CSS += """
/* RPT computation table fits a phone screen: no sideways scrolling (2026-12-03) */
.rpt-table.comp th:first-child small { display: block; white-space: normal; }
.rpt-table th .nw { white-space: nowrap; }
@media (max-width: 640px) {
  .rpt-table.stmt.comp { font-size: .74em; }
  .rpt-table.stmt.comp th, .rpt-table.stmt.comp td { padding: 6px 3px; }
  .rpt-table.stmt.comp th:first-child { min-width: 0; white-space: normal; }
  .rpt-table.stmt.comp thead th { white-space: normal; }
  .rpt-table.comp tfoot tr.grand-row td.grand { font-size: 1.05em; }
}
"""

CSS += """
/* Live calculators inside the property tax lessons (Butch 2026-12-03) */
.lesson-page .live-calc { margin-top: 18px; border-left: 5px solid var(--panel-ink); }
.lesson-page .live-calc .rpt-form { margin-top: 0; }
.lesson-page .live-calc .rpt-form .field:first-child { margin-top: 4px; }
.lesson-page .live-calc .rpt-table td { color: var(--text); font-weight: 600; }
.lesson-page .live-calc input[type=text] { font: 500 17px var(--font-body); color: var(--text); background: var(--bg); border: 1.5px solid var(--line);
  border-radius: 8px; padding: 10px 12px; width: 100%; max-width: 320px; box-sizing: border-box; }
.lesson-page .live-calc input[type=text]:focus { outline: none; border-color: var(--panel-ink); }
.lesson-page .live-calc .live-more { margin: 12px 0 0; font-weight: 600; text-align: left; }
"""
# ---- ALTOS Demo Guide page /tools/altos-demo-guide/ (drafted 2026-11-24; class renamed demo-guide so Start Here's .guide is untouched) ----
CSS += """
.guide-note { margin: 18px 0 8px; padding: 12px 16px; background: color-mix(in srgb, var(--gold) 14%, var(--surface)); border-left: 4px solid var(--gold); border-radius: 12px; }
.guide-note p { margin: 0; }
.demo-guide ul { padding-left: 22px; }
.demo-guide ul li { margin: 6px 0; }
.demo-guide figure.guide-shot { margin: 18px 0 6px; }
.demo-guide figure.guide-shot.small { max-width: 440px; margin-left: auto; margin-right: auto; }
.guide-try { margin: 10px 0 0; text-align: left !important; }
.guide-try a { display: inline-block; font-weight: 600; padding: 7px 14px; border: 1.5px solid var(--line); border-radius: 999px; text-decoration: none; }
.guide-try a:hover { border-color: var(--gold); }
.guide-more { margin: 10px 0 0; text-align: left !important; font-size: .94em; color: var(--muted); }
.demo-guide h3 { margin: 20px 0 6px; }
.demo-guide h3 + p { margin-top: 0; }
"""
# ---- "From the counter" box (Butch 2026-12-04): the author's own treasury experience on posts and tools ----
CSS += """
.counter-box { margin: 26px 0; padding: 16px 20px 6px; border-radius: var(--radius); border: 1px solid var(--line); border-left: 4px solid var(--gold); background: color-mix(in srgb, var(--gold) 9%, var(--surface)); }
.counter-box .eyebrow { margin: 0 0 6px; }
.counter-box p { margin: 0 0 10px; }
"""
CSS += """
/* Smaller name, no tagline, in the top bar on all screens (Butch 2026-12-04) */
.brand-line .bn { font-size: 1.09rem; }  /* 9% bigger (Butch 2026-12-04 10pm) */
/* "Numbers with a public purpose" stays on ONE line on phones: the type shrinks with the screen (Butch 2026-12-09) */
@media (max-width: 640px) { .brand-line .bn { white-space: nowrap; font-size: min(1.09rem, 4vw); } }
/* the top bar line in ALTOS gold (Butch 2026-12-09, final after trying lavender): deep gold on the light bar, bright gold in dark mode */
/* now BLACK (Butch 2026-12-09, after gold); near-white in dark mode so it still shows */
/* now the ALTOS letter colors from the book cover, left to right: gold, blue, green, coral, violet (Butch 2026-12-09 6:41pm);
   deeper shades on the light bar so it reads, the cover's bright shades in dark mode */
:root { --tagline-grad: linear-gradient(90deg, #b7791f, #1d58b8 30%, #0b7d55 55%, #c43d33 78%, #6f45c7); }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --tagline-grad: linear-gradient(90deg, #fccc7a, #78c0fb 30%, #44e6ab 55%, #ff8a80 78%, #c9a7ff); } }
:root[data-theme="dark"] { --tagline-grad: linear-gradient(90deg, #fccc7a, #78c0fb 30%, #44e6ab 55%, #ff8a80 78%, #c9a7ff); }
.brand-line .bn, .brand-line:hover .bn { background-image: var(--tagline-grad); -webkit-background-clip: text; background-clip: text;
  color: transparent; -webkit-text-fill-color: transparent; }
/* ...in Plus Jakarta Sans (Butch 2026-12-09 3:52pm, after trying Fraunces) */
.brand-line .bn { font-family: "Plus Jakarta Sans", system-ui, sans-serif; font-weight: 700; letter-spacing: 0; }
/* DOUBLE size (Butch 2026-12-09 noon): 1.09rem -> 2.18rem; on phones as big as fits on one line */
.brand-line .bn { font-size: 2.18rem; line-height: 1.1; }
@media (max-width: 640px) { .brand-line .bn { font-size: min(2.18rem, 5.4vw); } }
@media (min-width: 1025px) { .brand-line .bn { font-size: 1.308rem; } }  /* computers only: 40% smaller (Butch 2026-12-09 6:47pm) */
@media (max-width: 1024px) { html.menu-js .menu-btn { align-self: center; margin-top: 0; } }  /* menu button level with the bigger line */
@media (min-width: 1025px) {
  header.site .wrap { min-height: 64px; }
  header.site .top-nav a, header.site .drop-btn { padding-bottom: 0; }  /* menu sits level with the one-line name */
}
"""
# ---- Streamlined Home (Butch's Doc "Homepage UX & UI Audit & Redesign Plan", 2026-12-08) ----
CSS += """
.tool-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; }
@media (max-width: 1024px) { .tool-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; } }
@media (max-width: 640px) { .tool-grid { grid-template-columns: 1fr; gap: 14px; } }
.tool-grid .card { padding: 20px 22px; }
.tool-grid .card:nth-child(4n+1) { --c: var(--gold); } .tool-grid .card:nth-child(4n+2) { --c: var(--blue); }
.tool-grid .card:nth-child(4n+3) { --c: var(--green); } .tool-grid .card:nth-child(4n+4) { --c: var(--coral); }
.tool-card .eyebrow { margin: 0 0 4px; }
.tool-card h3 { margin: 0; }
.tool-card .go { margin-top: auto; padding-top: 14px; font-weight: 600; color: var(--blue-ink); text-decoration: none; }
.tool-card:hover { border-color: var(--gold); transform: translateY(-2px); }
.start-bar { margin: 18px 0 0; padding: 12px 18px; border-radius: var(--radius); border: 1px solid var(--line); border-left: 4px solid var(--gold);
  background: color-mix(in srgb, var(--gold) 9%, var(--surface)); text-align: left !important; }
.start-bar a { font-weight: 600; white-space: nowrap; }
.grid.two { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }
@media (max-width: 640px) { .grid.two { grid-template-columns: 1fr; gap: 14px; } }
.learn-list { list-style: none; padding: 0; margin: 10px 0 0; }
.learn-list li { border-top: 1px solid var(--line); }
.learn-list li a { display: block; padding: 9px 0; font-weight: 500; text-decoration: none; }
.learn-list li a:hover { color: var(--blue-ink); }
.go-links a { display: inline-block; padding: 6px 0; }  /* bigger tap targets on phones */
.altos-links { margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 2px 22px; text-align: left !important; }
.altos-links a { font-weight: 600; }
ol.principle-strip { list-style: none; counter-reset: p; padding: 0; margin: 12px 0 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px 18px; }
@media (max-width: 640px) { ol.principle-strip { grid-template-columns: 1fr; } }
ol.principle-strip li { counter-increment: p; }
ol.principle-strip a { display: flex; align-items: center; gap: 12px; padding: 8px 12px; border: 1px solid var(--line); border-radius: 12px;
  background: var(--surface); color: inherit; text-decoration: none; font: 600 1rem var(--font-display); }
ol.principle-strip a::before { content: counter(p); flex: none; width: 30px; height: 30px; border-radius: 8px; display: grid; place-content: center;
  font-weight: 700; color: var(--navy-deep); background: var(--c, var(--gold)); }
ol.principle-strip li:nth-child(5n+2) { --c: var(--blue); } ol.principle-strip li:nth-child(5n+3) { --c: var(--green); }
ol.principle-strip li:nth-child(5n+4) { --c: var(--coral); } ol.principle-strip li:nth-child(5n+5) { --c: var(--violet); }
ol.principle-strip a:hover { border-color: var(--gold); }
"""
# ---- Book contents banner made smaller (Butch 2026-12-08: "the navy color so big") ----
CSS += """
.book-col .book-head.book-banner { padding: 22px 26px; gap: 6px 22px; grid-template-columns: 110px minmax(0, 1fr); }
.book-col .book-head.book-banner .book-cover { width: 110px; }
.book-banner h1 { font-size: 1.6rem; line-height: 1.2; margin: 2px 0 4px; }
.book-banner .eyebrow { margin: 0 0 4px; }
.book-banner .banner-foot { grid-column: 1 / -1; }
.book-banner .banner-foot p { margin: 8px 0 12px; }
@media (max-width: 640px) {
  .book-col .book-head.book-banner { padding: 16px 16px 18px; gap: 4px 14px; grid-template-columns: 72px minmax(0, 1fr); }
  .book-col .book-head.book-banner .book-cover { width: 72px; }
  .book-banner h1 { font-size: 1.15rem; }
  .book-banner .eyebrow { font-size: 10.5px; letter-spacing: .08em; }
  .book-banner .muted { font-size: 13px; margin: 0 !important; }
  .book-banner .banner-foot p { font-size: 15px; }
}
"""
# ---- Home book box made smaller (Butch 2026-12-08: "yes shrink it") ----
CSS += """
.card.book { gap: 24px; padding: 22px 26px; }
.card.book .book-cover { width: 140px; }
.card.book h3 { margin-top: 8px; font-size: 1.25rem; }
@media (max-width: 640px) {
  .card.book { grid-template-columns: 76px minmax(0, 1fr); column-gap: 14px; row-gap: 0; padding: 16px 12px; }
  .card.book .book-cover { width: 76px; }
  .card.book h3 { font-size: 1.05rem; }
  .card.book > div:last-child > p:not(.muted) { margin-top: 12px; }
}
"""
# ---- Book contents banner: white like the other boxes, only the cover in color (Butch 2026-12-08) ----
CSS += """
.book-col .book-head.book-banner { background: var(--surface); color: var(--text); border: 1px solid var(--line); box-shadow: var(--shadow); }
.book-banner h1 { color: var(--text); }
.book-banner .eyebrow { color: var(--orange-ink); }
.book-banner .muted { color: var(--muted) !important; }
.book-banner p { color: inherit; }
"""
# ---- Shorter long pages (Butch 2026-12-08): folded Words to know, blog in two columns + Show more, RPT help folded ----
CSS += """
.glossary { align-items: start; }
.glossary .word-term { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; font: 600 1.15rem var(--font-display); color: var(--violet-ink); }
.glossary summary { list-style: none; cursor: pointer; }
.glossary summary::-webkit-details-marker { display: none; }
.glossary .word-means { display: block; margin-top: 6px; text-align: left; }
.glossary summary::after { content: "Show example ▾"; display: inline-block; margin-top: 8px; font-size: 14px; font-weight: 600; color: var(--blue-ink); }
.glossary details[open] > summary::after { content: "Hide example ▴"; }
.glossary .word-body { margin: 4px 0 0; }
.glossary .word-body p { margin: 8px 0 0; text-align: justify; -webkit-hyphens: auto; hyphens: auto; }
.glossary .word-body .word-why b { color: var(--green-ink); }
.glossary .word-body .codebox { margin: 12px 0 0; }
@media (min-width: 900px) { .blog-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .blog-grid .post-card { padding: 22px 24px 20px; } }
.blog-col.js-more:has(#cat-all:checked) .post-card.more-post { display: none; }
.blog-col:not(.js-more) .show-more, .blog-col:not(:has(#cat-all:checked)) .show-more { display: none; }
.show-more { text-align: center !important; margin: 22px 0 0; }
.fill-help { margin: 6px 0 4px; }
.fill-help summary { cursor: pointer; font-size: 14px; font-weight: 600; color: var(--blue-ink); }
"""
CSS += """
@media (min-width: 900px) { .blog-grid .post-card h2 { font-size: 1.3rem; } }
"""
# ---- Book shelf (Butch 2026-12-08): only the cover shows; tapping it opens the details and contents ----
CSS += """
.book-shelf { margin-top: 16px; }
.shelf-book > summary { list-style: none; cursor: pointer; display: inline-flex; flex-direction: column; align-items: center; gap: 8px; }
.shelf-book > summary::-webkit-details-marker { display: none; }
.shelf-book > summary .book-cover { width: 180px; height: auto; border-radius: 4px 10px 10px 4px; box-shadow: 0 18px 36px -18px rgba(11, 42, 99, .6); transition: transform .15s; }
.shelf-book > summary:hover .book-cover { transform: translateY(-3px); }
.shelf-hint { font-size: 13.5px; font-weight: 600; color: var(--blue-ink); }
.shelf-book[open] .shelf-hint { display: none; }
.shelf-info { margin-top: 18px; }
.shelf-info h1 { margin: 4px 0 6px; font-size: 1.6rem; line-height: 1.2; }
.shelf-info p { margin: 0 0 10px; text-align: left !important; }
@media (max-width: 640px) { .shelf-book > summary .book-cover { width: 140px; } .shelf-info h1 { font-size: 1.25rem; } }
"""
# Book shelf cover 15% smaller (Butch 2026-12-08): 180 -> 153px computers, 140 -> 119px phones
CSS += """
.shelf-book > summary .book-cover { width: 153px; }
@media (max-width: 640px) { .shelf-book > summary .book-cover { width: 119px; } }
"""
# ---- Python for Beginners book pages (Butch 2026-12-09): the book's own HTML, in the site's code-box look ----
CSS += """
.book-shelf { display: flex; flex-wrap: wrap; gap: 28px; align-items: flex-start; }
.book-shelf > .shelf-book[open] { flex-basis: 100%; order: -1; }
.pyb pre { margin: 0; padding: 14px 16px; overflow-x: auto; white-space: pre; font: 14.2px/1.6 ui-monospace, "SF Mono", Menlo, Consolas, monospace; tab-size: 4; text-align: left; }
.pyb .code, .pyb .out, .pyb .term, .pyb .data { margin: 18px 0; border-radius: var(--radius); overflow: hidden; border: 1px solid #24527a; box-shadow: var(--shadow); font: inherit; letter-spacing: normal; color: inherit; }
.pyb .code { background: #306998; }  /* code, output and terminal boxes in the cover blue, not near-black (Butch 2026-12-09) */ .pyb .code pre { color: #e8edf7; }
.pyb .out { background: #306998; } .pyb .out pre { color: #cfe8d9; }
.pyb .term { background: #306998; } .pyb .term pre { color: #cfe8d9; }
.pyb .data { background: #306998; } .pyb .data pre { color: #f6e3b0; }
.pyb .fn { padding: 7px 14px; background: #12397f; color: #eef3ff; font: 600 13px ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
.pyb .code .fn::before { content: "\\25CF  "; color: #ffd43b; }
.pyb .out .fn { background: #24527a; color: #b9c8e6; } .pyb .out .fn::before { content: ">>> "; color: #ffd43b; }
.pyb .term .fn, .pyb .data .fn { color: #b9c8e6; text-transform: uppercase; letter-spacing: .06em; font-family: var(--font-body); font-size: 12px; }
.pyb .k, .pyb .kn, .pyb .kc, .pyb .kd, .pyb .kr, .pyb .ow { color: #ead9ff; font-weight: 600; }
.pyb .s, .pyb .s1, .pyb .s2, .pyb .sa, .pyb .sb, .pyb .sc, .pyb .dl, .pyb .se, .pyb .sh, .pyb .si, .pyb .sx, .pyb .sr, .pyb .ss { color: #3ddc97; }
.pyb .sd, .pyb .c, .pyb .c1, .pyb .cm, .pyb .ch, .pyb .cs, .pyb .cp { color: #d5e0f2; font-style: italic; }
.pyb .m, .pyb .mi, .pyb .mf, .pyb .mh, .pyb .mo, .pyb .il { color: #ffb27a; }
.pyb .nb, .pyb .bp { color: #c4e2ff; } .pyb .nf, .pyb .nc, .pyb .fm, .pyb .nd { color: #ffd43b; }
.pyb .n, .pyb .o, .pyb .p, .pyb .w { color: inherit; font-weight: inherit; }
.pyb .ln { margin: 14px 0; padding-left: 16px; border-left: 3px solid var(--blue); }
.pyb .ln pre { display: block; width: fit-content; max-width: 100%; padding: 3px 8px; border-radius: 6px; font-weight: 600; font-size: .86em; color: var(--violet-ink); background: color-mix(in srgb, var(--violet) 12%, transparent); }
.pyb .ln p { margin: 6px 0 0; }
.pyb .box { margin: 18px 0; padding: 14px 18px; border-radius: var(--radius); border-left: 4px solid var(--blue); background: color-mix(in srgb, var(--blue) 8%, var(--surface)); }
.pyb .box.green { border-left-color: #e0b400; background: color-mix(in srgb, #ffd43b 14%, var(--surface)); }
.pyb .box.summary { border-left-color: var(--green); background: color-mix(in srgb, var(--green) 9%, var(--surface)); }
.pyb .box .tag { display: block; padding: 0; margin: 0 0 6px; border: 0; background: none; border-radius: 0; font-size: 12px; font-weight: 700; letter-spacing: .12em; color: var(--blue-ink); }
.pyb .box.green .tag { color: var(--gold-ink); } .pyb .box.summary .tag { color: var(--green-ink); }
.pyb .box p, .pyb .box li { margin: 4px 0; }
.pyb .box ul, .pyb .box ol { margin: 4px 0; padding-left: 22px; }
.pyb .ans { font-size: .92em; color: var(--muted); }
.pyb details.pyb-ans { margin-top: 10px; }
.pyb details.pyb-ans > summary { display: inline-block; cursor: pointer; padding: 6px 14px; border-radius: 10px; border: 1.5px solid var(--green); color: var(--green-ink); background: var(--surface); font-weight: 600; }
.pyb table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: .92em; display: block; overflow-x: auto; }
.pyb th, .pyb td { text-align: left !important; padding: 6px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
.pyb th { background: color-mix(in srgb, var(--blue) 10%, var(--surface)); }
.pyb code { font: .9em ui-monospace, "SF Mono", Menlo, Consolas, monospace; background: color-mix(in srgb, var(--blue) 9%, transparent); padding: 0 4px; border-radius: 4px; }
.pyb h3 { margin-top: 28px; } .pyb h4 { margin: 22px 0 6px; }
.pyb .q { font-style: italic; }
.pyb .sig { font-style: italic; text-align: right; }
.pyb img { max-width: 100%; height: auto; }
@media (max-width: 640px) { .pyb pre { font-size: 12.6px; padding: 12px; } }
"""
CSS += """
.py-side .side-chapters { list-style: none; padding-left: 0; }
"""
CSS += """
.pyb .refs li { margin: 6px 0; text-align: left !important; overflow-wrap: anywhere; }
"""
