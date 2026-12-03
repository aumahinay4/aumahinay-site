/* Site search with a best-answer card (Butch 2026-12-03).
   Runs only in the reader's browser on /search-index.json (built from the site's own published pages).
   Free: no AI service, no key, nothing typed is saved or sent anywhere.
   It understands question-style searches ("how is amilyar computed?"): it drops filler words in English and
   Filipino, knows common Filipino/English names for the same thing (amilyar = real property tax, cedula =
   community tax), matches word endings (computed, computation) and fixes small typos (amilyr -> amilyar).
   The best FAQ answer, Glossary meaning or page section is shown on top, word for word from the site. */
(function () {
  var P = document.getElementById("search-panel"), B = document.getElementById("search-btn");
  if (!P || !B) return;
  var I = document.getElementById("sp-in"), L = document.getElementById("sp-list"), C = document.getElementById("sp-count"),
      A = document.getElementById("sp-answer"), X = null, HINT = C.textContent, VOCAB = null;

  // filler words that carry no meaning in a search (English and Filipino)
  var STOP = {};
  ("a an the is are was were be been being am do does did done how what whats when where why who whom whose which can could " +
   "should would will shall may might must i im me my mine we our ours you your yours he she it its they them their this that " +
   "these those of to in on at by for from with about as into onto and or but if then than so not no yes there here much many " +
   "any some get gets got have has had out up just also very more most need needs want know tell please explain mean means " +
   "meaning definition define give show find example examples difference between ang ng nang mga sa si ni kay na ba po ko ako " +
   "ikaw ka mo ninyo natin namin kami tayo sila siya ito iyan iyon yan yun yung iyong paano pano papaano ano anong anu kailan " +
   "kelan saan magkano bakit sino alin ilan para kung may mayroon meron dapat pag kapag at o din rin lang lamang naman ho gaano " +
   "pa ung nga bang ilang gusto sana malaman alamin makita pwede puwede maaari ba't").split(" ").forEach(function (w) { STOP[w] = 1; });

  // other names readers use for the same thing; each list is searched as one idea
  var SYN = {}, GROUPS = [
    ["real property tax", "rpt", "amilyar", "amilyaro", "property tax"],
    ["community tax", "ctc", "cedula", "sedula", "residence certificate"],
    ["tax", "taxes", "buwis", "tax"],
    ["pay", "paid", "payment", "bayad", "magbayad", "bayaran", "nagbayad", "binayaran", "babayaran", "pagbabayad"],
    ["receipt", "resibo", "official receipt"],
    ["penalt", "multa", "interest", "surcharge"],
    ["late", "huli", "delay", "overdue", "delinquen", "atraso"],
    ["discount", "diskwento", "diskuwento"],
    ["business", "negosyo", "tindahan", "store"],
    ["land", "lupa", "lot", "real property"],
    ["house", "bahay", "building", "real property"],
    ["comput", "calculat", "kwenta", "kuwenta", "kompyut", "estimat"],
    ["salar", "sweldo", "sahod", "compensation"],
    ["income", "kita", "revenue"],
    ["money", "pera", "fund"],
    ["treasur", "ingat yaman", "ingatyaman", "tesorero", "tesorera"],
    ["local government", "lgu", "munisipyo", "municipal", "city", "province", "lungsod", "bayan"],
    ["national tax allotment", "nta", "ira", "internal revenue allotment"],
    ["due", "deadline", "takdang", "within the first", "on or before"],
    ["share", "shared", "napupunta", "napunta", "mapupunta", "hatian", "distribut", "goes to"],
    ["percent", "porsyento", "porsiyento", "rate"],
    ["fee", "charge", "singil", "bayarin"],
    ["deposit", "deposito"],
    ["owe", "utang", "delinquen", "unpaid", "balance"],
    ["neighbor", "neighbour", "kapitbahay"],
    ["permit", "mayor s permit", "business permit", "lisensya", "license"],
    ["notice", "abiso"],
    ["auction", "subasta"],
    ["barangay", "brgy"],
    ["exempt", "exemption", "libre", "free"],
    ["class", "income class", "klase"]
  ];
  GROUPS.forEach(function (g) { g.forEach(function (w) {
    var k = norm(w).trim(), ks = k.split(" ").map(stem).join(" ");
    SYN[k] = (SYN[k] || []).concat(g);
    if (ks !== k) SYN[ks] = (SYN[ks] || []).concat(g);
  }); });

  function norm(s) {
    return " " + s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’']/g, " ").replace(/%/g, " percent ").replace(/[^a-z0-9]+/g, " ") + " ";
  }
  function stem(w) {
    if (w.length <= 3 || /\d/.test(w)) return w;
    var r = w;
    if (w.length > 5) r = w.replace(/(ations?|ings?|edly|ies|ed|e|y)$/, "");
    if (r === w) r = /(ss|us|is)$/.test(w) ? w : w.replace(/(?:(s|x|z|ch|sh)es|([^s])s)$/, "$1$2");
    return r.length >= 3 ? r : w;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  function has(text, alt) { return text.indexOf(" " + alt + (alt.length <= 3 ? " " : "")) >= 0; }

  // small typos: the closest word on the site, one or two letters off
  function near(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var p = [], c, i, j;
    for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) {
      c = [i]; var low = i;
      for (j = 1; j <= b.length; j++) {
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (c[j] < low) low = c[j];
      }
      if (low > max) return max + 1;
      p = c;
    }
    return p[b.length];
  }
  function fix(w) {
    var max = w.length >= 8 ? 2 : 1, best = null, bd = max + 1, bn = 0;
    for (var v in SYN) if (v.indexOf(" ") < 0) { var d = near(w, v, max); if (d < bd) { bd = d; best = v; bn = 1e9; } }
    for (var v2 in VOCAB) {
      if (v2[0] !== w[0] && v2[1] !== w[1]) continue;
      var d2 = near(w, v2, max);
      if (d2 < bd || (d2 === bd && VOCAB[v2] > bn)) { bd = d2; best = v2; bn = VOCAB[v2]; }
    }
    return bd <= max ? best : null;
  }

  function prep(j) {
    VOCAB = {};
    j.forEach(function (e) {
      e.T = norm(e.t); e.D = norm(e.d || ""); e.Pn = norm(e.p || ""); e.Bn = norm(e.b || "");
      e.page = e.u.split("#")[0];
      (e.T + e.D + e.Bn).split(" ").forEach(function (w) { if (w.length > 3) VOCAB[w] = (VOCAB[w] || 0) + 1; });
    });
    return j;
  }

  // turn the reader's words into ideas to look for
  function ideas(q) {
    var words = norm(q).trim().split(" ").filter(Boolean), keep = words.filter(function (w) { return !STOP[w]; }), out = [], fixed = [];
    if (!keep.length) return {list: words.map(function (w) { return {w: w, alts: [w]}; }), fixed: [], filler: true};
    for (var i = 0; i < keep.length; i++) {
      var w = keep[i], three = i + 2 < keep.length ? w + " " + keep[i + 1] + " " + keep[i + 2] : null,
          two = i + 1 < keep.length ? w + " " + keep[i + 1] : null;
      if (three && SYN[three]) { out.push({w: three, alts: SYN[three].map(function (a) { return norm(a).trim(); })}); i += 2; continue; }
      if (two && SYN[two]) { out.push({w: two, alts: SYN[two].map(function (a) { return norm(a).trim(); })}); i++; continue; }
      var alts = [w], s = stem(w);
      if (s !== w) alts.push(s);
      (SYN[w] || SYN[s] || []).forEach(function (a) { alts.push(norm(a).trim()); });
      if (!SYN[w] && !SYN[s] && !VOCAB[w] && !Object.keys(VOCAB).some(function (v) { return v.indexOf(s) === 0; })) {
        // a word the site never uses: fix a small typo, or else leave the word out
        var f = w.length >= 4 ? fix(w) : null;
        if (!f) continue;
        fixed.push([w, f]); alts = [f, stem(f)].concat((SYN[f] || []).map(function (a) { return norm(a).trim(); }));
      }
      out.push({w: w, alts: alts});
    }
    return {list: out, fixed: fixed};
  }

  // how well one page, section, FAQ or glossary entry answers the ideas
  function score(e, qs, idf) {
    var s = 0, hit = 0, inTitle = 0;
    for (var i = 0; i < qs.length; i++) {
      var w = 0, a = qs[i].alts;
      for (var k = 0; k < a.length && w < 3; k++) {
        var x = a[k];
        if (has(e.T, x)) w = 3;
        else if (w < 2 && has(e.D, x)) w = 2;
        else if (w < 1.5 && has(e.Pn, x)) w = 1.5;
        else if (w < 1 && has(e.Bn, x)) w = 1;
      }
      if (w) { hit++; s += w * idf[i]; if (w === 3) inTitle++; }
    }
    return {s: s, cov: qs.length ? hit / qs.length : 0, title: inTitle};
  }

  function marker(qs) {
    var parts = [];
    qs.forEach(function (q) { q.alts.forEach(function (a) { if (a.length > 1) parts.push(a.replace(/ /g, "[^a-z0-9]+")); }); });
    if (!parts.length) return null;
    parts.sort(function (x, y) { return y.length - x.length; });
    return new RegExp("\\b(" + parts.join("|") + ")[a-z]*", "ig");
  }
  function mark(s, re) { s = esc(s); return re ? s.replace(re, "<mark>$&</mark>") : s; }

  // the one or two sentences of a section that answer the question best
  function excerpt(e, qs) {
    var sent = (e.b || "").match(/[^.!?]+[.!?]+(\s|$)|[^.!?]+$/g) || [e.b || ""], best = 0, bi = 0;
    sent.forEach(function (x, i) {
      var n = norm(x), c = 0;
      qs.forEach(function (q) { if (q.alts.some(function (a) { return has(n, a); })) c++; });
      if (c > best) { best = c; bi = i; }
    });
    var out = sent[bi].trim(), j = bi + 1;
    while (j < sent.length && out.length < 220) out += " " + sent[j++].trim();
    if (out.length > 380) out = out.slice(0, 370).replace(/\s+\S*$/, "") + "…";
    return out;
  }

  function run() {
    var raw = I.value.trim();
    if (!raw) { L.innerHTML = ""; A.innerHTML = ""; C.textContent = HINT; return; }
    if (!X) { C.textContent = "Loading…"; return; }
    var got = ideas(raw), qs = got.list, N = X.length;
    if (!qs.length) { L.innerHTML = ""; A.innerHTML = ""; C.textContent = "No matches. Try other words, like RPT, cedula or RCD."; return; }
    var idf = qs.map(function (q) {
      var df = 0;
      X.forEach(function (e) { var t = e.T + e.D + e.Bn; if (q.alts.some(function (a) { return has(t, a); })) df++; });
      return Math.log(1 + N / (1 + df));
    });
    var question = /\?\s*$/.test(raw) || /^(how|what|when|where|why|who|which|can|do|does|is|are|should|must|paano|pano|ano|anong|kailan|saan|magkano|bakit|sino|ilan|gaano)\b/i.test(raw);
    // "what is RCD?" asks for a meaning (Glossary); "how much is the cedula?" asks for an answer (FAQ)
    var define = qs.length <= 3 && /^(what is|whats|what s|what are|ano ang|ano ba ang|anong|ano yung|meaning|define|definition)\b/i.test(norm(raw).trim());
    // the kind of question: an FAQ that asks the same kind ("kailan" = "when") fits best
    var n0 = norm(raw), kind = null;
    [[/^ (how much|magkano|gaano)/, "how much"], [/^ (when|kailan|kelan)/, "when"], [/^ (how|paano|pano|papaano)/, "how"],
     [/^ (what|ano|anong)/, "what"], [/^ (where|saan)/, "where"], [/^ (why|bakit)/, "why"], [/^ (who|sino)/, "who"],
     [/^ (can|pwede|puwede|maaari)/, "can"]].some(function (k) { if (k[0].test(n0)) { kind = " " + k[1] + " "; return true; } });
    var pages = {}, best = null, bestV = 0;
    X.forEach(function (e) {
      var r = score(e, qs, idf);
      if (!r.cov) return;
      var v = r.s * r.cov * r.cov;
      // best-answer card: an FAQ answer, a glossary meaning or one section of a page
      if (!got.filler && (e.c === "faq" || e.c === "gl" || e.s) && e.u.indexOf("#") > 0 && r.title && r.cov >= (qs.length <= 2 ? 1 : 0.6)) {
        var cv = v * (e.c === "faq" ? (question ? 1.6 : 1.1) : e.c === "gl" ? (define || (!question && qs.length <= 2) ? 1.4 : 1.0) : 1.0);
        if (kind && e.T.indexOf(kind) === 0) cv *= 1.35;
        if (e.c === "gl" && (define || !question) && r.title === qs.length && e.T.trim().split(" ").length <= qs.length + 4) cv *= 1.3;
        if (cv > bestV) { bestV = cv; best = {e: e, r: r}; }
      }
      // result list: one line per page; a page's best section can lift it and is where its link goes
      if (r.cov < (qs.length <= 2 ? 1 : 0.5)) return;
      var key = e.s ? e.page : e.u, cur = pages[key];
      if (e.s) v *= 0.9;
      if (!cur) pages[key] = cur = {e: e.s ? null : e, v: 0, sec: null};
      if (!e.s && !cur.e) cur.e = e;
      if (v > cur.v) { cur.v = v; cur.sec = e.s ? e : null; }
    });
    var re = marker(qs), list = [];
    for (var k in pages) {
      var p = pages[k];
      if (!p.e) { var s0 = p.sec; p.e = {u: s0.page, t: s0.p, d: "", k: s0.k, c: s0.c}; }
      if (best && !best.e.s && best.e.u === p.e.u) continue;
      list.push(p);
    }
    list.sort(function (a, b) { return b.v - a.v; });

    var fixNote = got.fixed.length ? "Showing results for " + got.fixed.map(function (f) { return "“" + f[1] + "”"; }).join(", ") + ". " : "";
    var total = list.length + (best ? 1 : 0);
    C.textContent = fixNote + (total ? total + (total === 1 ? " match" : " matches") : "No matches. Try other words, like RPT, cedula or RCD.");

    if (best) {
      var e = best.e, text, from = "", more;
      if (e.c === "faq") { text = e.d; more = "See the full answer"; }
      else if (e.c === "gl") { text = e.d; more = "Open in the Glossary"; }
      else { text = excerpt(e, qs); from = e.p; more = "Read this part"; }
      A.innerHTML = '<a class="sp-ans" href="' + esc(e.u) + '"><span class="sp-ans-top"><span class="sp-ans-tag">Best answer</span>' +
        '<span class="sp-k k-' + e.c + '">' + esc(e.c === "faq" ? "FAQ" : e.k) + "</span></span>" +
        '<span class="sp-ans-q">' + mark(e.t, re) + "</span>" +
        '<span class="sp-ans-a">' + mark(text, re) + "</span>" +
        (from ? '<span class="sp-ans-from">From: ' + esc(from) + "</span>" : "") +
        '<span class="sp-ans-more">' + more + " →</span>" +
        '<span class="sp-ans-note">Taken word for word from this site. For learning only, not legal advice.</span></a>';
    } else A.innerHTML = "";

    L.innerHTML = list.slice(0, 40).map(function (p) {
      var e = p.e, s = p.sec;
      return '<li><a href="' + esc(s ? s.u : e.u) + '"><span class="sp-k k-' + e.c + '">' + esc(e.k) + '</span><span class="sp-t">' + mark(e.t, re) +
             '</span><span class="sp-d">' + (s ? '<span class="sp-sec">' + mark(s.t, re) + "</span> · " + mark(excerpt(s, qs), re) : mark(e.d, re)) + "</span></a></li>";
    }).join("");
  }

  function open() {
    P.classList.add("open"); document.documentElement.style.overflow = "hidden"; I.focus();
    if (!X) fetch("/search-index.json").then(function (r) { return r.json(); }).then(function (j) { X = prep(j); run(); })
      .catch(function () { C.textContent = "Search could not load. Please try again."; });
  }
  function close() { P.classList.remove("open"); document.documentElement.style.overflow = ""; B.focus(); }
  B.addEventListener("click", open);
  P.querySelector(".sp-close").addEventListener("click", close);
  P.addEventListener("click", function (e) { if (e.target === P) close(); });
  // a link to a part of the page the reader is already on: close the panel so the page can scroll to it
  P.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("a"); if (a && a.pathname === location.pathname) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && P.classList.contains("open")) close(); });
  var timer;
  I.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 120); });
})();
