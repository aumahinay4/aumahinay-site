"""Real Property Tax (RPT) calculator: /tools/rpt-calculator/ (Butch 2026-11-09).

Computes the basic RPT and the Special Education Fund (SEF) tax, the discount or the interest by
date of payment (quarter by quarter), and how the money is shared among the province, municipality
and barangay (or city and barangays) and the school boards.

National rules, Republic Act No. 7160 (Local Government Code of 1991):
- Sec. 218: assessed value = market value x assessment level (levels set by ordinance).
- Sec. 233: basic RPT rate, province up to 1%, city or Metro Manila municipality up to 2%.
- Sec. 235: additional 1% for the Special Education Fund.
- Sec. 250: may be paid in four quarterly installments, due March 31, June 30, Sept. 30, Dec. 31.
- Sec. 251: discount of up to 20% for advance or prompt payment, as set by ordinance.
- Sec. 255: interest of 2% a month on unpaid tax, for at most 36 months (72%).
- Sec. 271: basic RPT including interest: province 35%, municipality 40%, barangay 25%;
            city 70%, barangays 30% (half to the barangay where the property is, half shared
            equally by all barangays of the city).
- Sec. 272: SEF to the local school boards; in provinces, split equally between the
            provincial and municipal school boards.
- Sec. 236: optional additional tax on idle lands, up to 5% of assessed value (province, city or Metro Manila municipality).
- Sec. 271(c): Metro Manila municipality: MMDA 35%, municipality 35%, barangays 30% (15% + 15%).
- Sec. 273: idle land tax to the general fund of the province or city; in a Metro Manila municipality, half to the
            MMDA and half to the municipality. Sec. 251's discount covers only the basic tax and the SEF.
RA 12001 (2024), Sec. 29: first-year increase after a new schedule of market values capped at 6%.
RA 9513 (2008), Sec. 15(c): realty taxes on a registered renewable energy developer's equipment, machinery and civil
works capped at 1.5% of original cost less depreciation; the built-in code's Sec. 41 sets basic 1% and SEF 0.5%.
Upgrade of 2026-12-01 from Butch's Doc "RPT Calculator Provincial, City Metro Manila & Multi-Year Delinquency Upgrades".

Quezon Province, Provincial Ordinance No. 2022-010 (Revised Revenue Code of 2022), from Butch's Drive:
- Sec. 25 assessment levels; Sec. 39 basic 1%; Sec. 40 SEF 1%; Sec. 43 four equal installments;
- Sec. 44 discounts: 10% if paid on or before the deadlines; 15% if paid in full on or before
  September 30 for one year in advance; 20% for two or more years in advance (followed as written; Butch
  2026-12-03. The Dec 2026 seminar gave the year after next only 15%); only for properties
  without any delinquency;
- Sec. 45 sharing 35/40/25 and SEF split equally; Sec. 47 interest 2% a month "on the unpaid amount
  or a fraction thereof", at most 36 months, counted for each quarter from its own deadline (Butch chose this
  2026-11-28 over copying office receipts, which charged one block rate, e.g. 20% on Q1-Q3 paid Nov 3, 2026).
  Built-in rates follow the Provincial Treasurer's Order of Payment (Butch 2026-12-02, final): interest from January
  of the tax year, a quarter on time keeps its 10% even when late quarters or earlier years are settled in the same
  payment, quarters and penalties cut to the centavo, and next year can be paid in advance in the same payment.
"""

import json

import tags as t
from counter import counter_box
from related_tools import tax_tools_bar
from tags import Raw

RPT_URL = "/tools/rpt-calculator/"
RPT_CHECKED = "December 2026"
RPT_GUIDE_URL = "/blog/how-to-use-the-rpt-calculator/"  # step-by-step guide post (Butch 2026-11-11)

# Built-in provincial revenue code of 2022, Sec. 25 (levels in %; building brackets: [up to market value, level])
PROV_LEVELS = {
    "land": {"Residential": 5, "Agricultural": 15, "Commercial": 17, "Industrial": 30},
    "building": {
        "Residential": [[175000, 0], [300000, 5], [500000, 10], [750000, 15], [1000000, 20], [2000000, 25],
                        [5000000, 30], [10000000, 35], [None, 40]],
        "Agricultural": [[300000, 20], [500000, 25], [750000, 30], [1000000, 35], [2000000, 40], [None, 45]],
        "Commercial or industrial": [[300000, 25], [500000, 30], [750000, 35], [1000000, 40], [2000000, 45],
                                     [5000000, 50], [10000000, 55], [None, 60]],
    },
    "machinery": {"Agricultural": 40, "Residential": 50, "Commercial": 80, "Industrial": 80},
    "special": {"Cultural": 15, "Scientific": 15, "Hospital": 15, "Local water district": 10,
                "Government water or power corporation": 10},
}

RPT_SCRIPT = r"""
(function () {
  var f = document.getElementById('rpt');
  if (!f) return;
  var LEVELS = __LEVELS__;
  var $ = function (id) { return document.getElementById(id); };
  var peso = function (n) { return (n < 0 ? '−' : '') + '₱' + Math.abs(n).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var r2 = function (n) { return Math.round((n + Number.EPSILON) * 100) / 100; };
  var num = function (id) { var v = parseFloat(String($(id).value).replace(/,/g, '')); return isFinite(v) && v > 0 ? v : 0; };
  var MONTHS_LONG = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var DUE = [[2, 31], [5, 30], [8, 30], [11, 31]];  // March 31, June 30, September 30, December 31

  // today's date in the Philippines, as the default payment date
  var ph = new Date(Date.now() + 8 * 3600 * 1000);
  var today = ph.toISOString().slice(0, 10);
  if (!$('paydate').value) $('paydate').value = today;
  $('todaydate').value = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
    'November', 'December'][ph.getUTCMonth()] + ' ' + ph.getUTCDate() + ', ' + ph.getUTCFullYear();
  if (!$('taxyear').value) $('taxyear').value = ph.getUTCFullYear();

  function fillClasses() {
    var kind = $('kind').value, sel = $('klass'), keep = sel.value;
    sel.innerHTML = '';
    Object.keys(LEVELS[kind]).forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = k; sel.appendChild(o); });
    if (LEVELS[kind][keep] !== undefined) sel.value = keep;
  }
  function provLevel(mv) {
    var v = LEVELS[$('kind').value][$('klass').value];
    if (typeof v === 'number') return v;
    for (var i = 0; i < v.length; i++) if (v[i][0] === null || mv <= v[i][0]) return v[i][1];
    return 0;
  }
  var lastLgu = null, lastLevelKey = null;
  // years of the built-in province's general revisions, as listed on its notice of delinquency (Butch 2026-12-01),
  // then one line for each year from 2020; 2020 and 2021 phase in 35% and 70% of the increase
  var BRACKETS = [[1985, 1991], [1992, 1993], [1994, 1996], [1997, 2002], [2003, 2019]];
  var PHASE = { 2020: 35, 2021: 70 };
  var bkYear = null;
  function buildBrackets(year) {
    if (year === bkYear) return;
    bkYear = year;
    var keep = {}, keepMode = {};
    Array.prototype.forEach.call(document.querySelectorAll('#bk-list .bk-av'), function (i) { keep[i.dataset.y1 + '-' + i.dataset.y2] = i.value; });
    Array.prototype.forEach.call(document.querySelectorAll('#bk-list .bk-mode'), function (m) { keepMode[m.dataset.k] = m.value; });
    var rows = BRACKETS.filter(function (b) { return b[1] < year; });
    for (var y = 2020; y < year; y++) rows.push([y, y]);
    var list = $('bk-list'); list.innerHTML = '';
    rows.forEach(function (r, i) {
      var row = document.createElement('div'); row.className = 'bk-row';
      var lab = document.createElement('label'); lab.htmlFor = 'bk' + i;
      lab.textContent = r[0] === r[1] ? String(r[0]) : r[0] + '-' + r[1];
      if (PHASE[r[0]] && r[0] === r[1]) { var sm = document.createElement('small'); sm.textContent = PHASE[r[0]] + '% of the increase'; lab.appendChild(sm); }
      var inp = document.createElement('input');
      inp.type = 'number'; inp.id = 'bk' + i; inp.className = 'bk-av'; inp.step = 'any'; inp.min = '0'; inp.inputMode = 'decimal';
      inp.placeholder = 'amount'; inp.dataset.y1 = r[0]; inp.dataset.y2 = r[1];
      inp.value = keep[r[0] + '-' + r[1]] || '';
      // S = same: a blank box follows the amount above it; B = break: the amounts above stop here, so a blank box
      // and the blank boxes after it are not owed (Butch 2026-12-01: to see only 1985-1991, type 580 and pick B)
      var sel = document.createElement('select'); sel.className = 'bk-mode'; sel.dataset.k = r[0] + '-' + r[1];
      sel.setAttribute('aria-label', 'Same or break, ' + lab.firstChild.textContent);
      [['s', 'S'], ['b', 'B']].forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
      sel.value = keepMode[r[0] + '-' + r[1]] || 's';
      row.appendChild(lab); row.appendChild(inp); row.appendChild(sel);
      if (r[1] < 1992) {  // before RA 7160 took effect: PD 464 rules
        var sm2 = document.createElement('small'); sm2.textContent = 'PD 464: 2% a month, up to 24%'; lab.appendChild(sm2);
      }
      list.appendChild(row);
    });
    $('bk-now-label').textContent = year + ' (this year)';
  }

  // the amount each fixed line carries: a typed amount, or with S the amount above it; B breaks the chain, so
  // after a typed amount with B (or at a blank B box) nothing is carried down until a new amount is typed
  function bkChain() {
    var above = 0, out = [];
    Array.prototype.forEach.call(document.querySelectorAll('#bk-list .bk-row'), function (row) {
      var inp = row.querySelector('.bk-av'), brk = row.querySelector('.bk-mode').value === 'b';
      var typed = parseFloat(String(inp.value).replace(/,/g, '')) || 0;
      if (typed > 0) above = typed; else if (brk) above = 0;
      out.push({ inp: inp, av: above });
      if (brk) above = 0;
    });
    return { rows: out, last: above };
  }

  var rolledNote = '';
  function calc() {
    // a payment is never ₱0.00 (Butch 2026-11-12): when all four quarters of the tax year are paid, the next payment
    // is for the following year, so move to it and start its quarters as "Unpaid"
    if ([1, 2, 3, 4].every(function (q) { return $('qs' + q).value === 'paid'; })) {
      var y0 = Math.floor(num('taxyear')) || ph.getUTCFullYear();
      $('taxyear').value = y0 + 1;
      [1, 2, 3, 4].forEach(function (q) { $('qs' + q).value = 'now'; });
      rolledNote = 'Tax year ' + y0 + ' is fully paid, so this shows the next payment: tax year ' + (y0 + 1) + '.';
    }
    var lgu = f.lgu.value, city = lgu === 'city', mm = lgu === 'mm', qz = lgu === 'prov', upTo2 = city || mm;
    if (lgu !== lastLgu) {
      $('basic-rate').value = upTo2 ? '2' : '1';
      $('idle-rate').value = upTo2 ? '5' : '3';  // built-in provincial code Sec. 52: 3%; RA 7160 Sec. 236 ceiling: 5%
      lastLgu = lgu;
    }
    $('brgy-count-row').hidden = !upTo2;
    $('brgy-count-label').firstChild.textContent = mm ? 'Number of barangays in the municipality (optional)' : 'Number of barangays in the city (optional)';
    var idleOn = $('idle').checked, reOn = $('re').checked, capOn = $('cap6').checked;
    $('idle-row').hidden = !idleOn; $('prev-row').hidden = !capOn;
    var useMv = f.basis.value === 'mv';
    $('mv-rows').hidden = !useMv; $('av-row').hidden = useMv;
    $('prov-class').hidden = !(useMv && qz);
    var mv = num('mv');
    if (useMv && qz) {
      var key = $('kind').value + '|' + $('klass').value + '|' + mv;
      if (key !== lastLevelKey) { $('level').value = provLevel(mv); lastLevelKey = key; }
    }
    var av = useMv ? r2(mv * Math.min(num('level'), 100) / 100) : num('av');
    // built-in rates: this year's box in step 2 wins; left blank, it follows the amount above it, like every other
    // box (Butch 2026-12-01); with nothing typed in step 2, the assessed value in step 3 is used
    var avFrom = '';
    if (qz) {
      buildBrackets(Math.floor(num('taxyear')) || ph.getUTCFullYear());
      var lastAbove = bkChain().last;
      var nowTyped = parseFloat($('bk-now').value) || 0;
      if (nowTyped > 0) { av = nowTyped; avFrom = 'step5'; }
      else if (lastAbove > 0) { av = lastAbove; avFrom = 'above'; }
      $('bk-now').placeholder = lastAbove > 0 ? 'same, ' + lastAbove.toLocaleString('en-PH') : 'from step 3';
      // step 3 shows the same assessed value as this year in step 2 (Butch 2026-12-01)
      var avBox = $('av');
      if (avFrom) { if (document.activeElement !== avBox) avBox.value = av; avBox.dataset.synced = '1'; }
      else if (avBox.dataset.synced) { avBox.value = ''; delete avBox.dataset.synced; if (!useMv) av = 0; }
    } else if ($('av').dataset.synced) { delete $('av').dataset.synced; }
    // step 2 "Pay only these years": a To year before the tax year leaves this year out (seminar exercise 3:
    // 1996-2008 only); Butch 2026-12-03
    var yFrom = Math.floor(num('yr-from')) || 0, yTo = Math.floor(num('yr-to')) || 0;
    var thisOut = yTo > 0 && yTo < (Math.floor(num('taxyear')) || ph.getUTCFullYear());
    if (thisOut) av = 0;
    var bRate = Math.min(num('basic-rate'), upTo2 ? 2 : 1), sRate = Math.min(num('sef-rate'), 1);
    // renewable energy equipment (built-in provincial code Sec. 41, under RA 9513 Sec. 15(c)): basic 1%, SEF 0.5%
    if (reOn) { bRate = Math.min(bRate, 1); sRate = Math.min(sRate, 0.5); }
    var iRate = idleOn ? Math.min(num('idle-rate'), 5) : 0;
    var rates = { b: bRate, s: sRate, i: iRate };
    var basic = r2(av * bRate / 100), sef = r2(av * sRate / 100), idle = r2(av * iRate / 100);
    // RA 12001 Sec. 29: in the first year of a new schedule of market values, the increase is at most 6%
    var capNote = '';
    if (capOn && num('prev-tax') > 0) {
      var cap = r2(num('prev-tax') * 1.06), full = r2(basic + sef);
      if (full > cap) {
        var fct = cap / full;
        basic = r2(basic * fct); sef = r2(cap - basic);
        capNote = 'RA 12001 cap: this year\'s basic tax and SEF are held to ' + peso(cap) + ' (last year\'s ' + peso(num('prev-tax')) +
          ' plus 6%) instead of ' + peso(full) + ', so you save ' + peso(r2(full - cap)) + ' for the year.';
      } else capNote = 'RA 12001 cap: this year\'s basic tax and SEF (' + peso(full) + ') are within 6% of last year\'s, so the cap does not change them.';
    }

    // payment date and tax year
    $('disc-row').hidden = qz; $('prov-disc').hidden = !qz;
    var year = Math.floor(num('taxyear')) || ph.getUTCFullYear();
    var pd = ($('paydate').value || today).split('-').map(Number);  // [y, m, d]
    var payIdx = pd[0] * 12 + (pd[1] - 1);
    var payNum = pd[0] * 10000 + pd[1] * 100 + pd[2];
    // each quarter is one fourth of the year's tax, rounded so that any number of quarters adds up to the rounded
    // fraction of the year, as on the official receipt: ₱56.30 a year -> Q1 to Q3 ₱42.23, Q4 ₱14.07
    // (worked in whole centavos, so 5,630 × 3 / 4 = 4,222.5 rounds up to 4,223 instead of slipping to 4,222)
    var part = function (tot, q) { var c = Math.round(tot * 100); return (Math.round(c * (q + 1) / 4) - Math.round(c * q / 4)) / 100; };
    // built-in provincial rates, as on the Provincial Treasurer's RPT Order of Payment (Butch 2026-12-02, final):
    // Q1-Q3 are each a quarter of the year cut to the centavo and Q4 takes the rest (₱400.30 a year: 100.07 x 3 =
    // 300.21, Q4 100.09), and a discount is cut, not rounded, to the centavo (10% of 100.09 = 10.009 -> 10.00);
    // penalties stay rounded, as on both the order (24% of 300.21 = 72.05) and the notice (72% of 793.80 = 571.54)
    var cut = function (n) { var sg = n < 0 ? -1 : 1; return sg * Math.floor(Math.abs(n) * 100 + 1e-6) / 100; };
    var rd = qz ? cut : r2;
    if (qz) part = function (tot, q) { var c = Math.round(tot * 100), qc = Math.floor(c / 4); return (q < 3 ? qc : c - 3 * qc) / 100; };
    var priorClear = $('prior-paid').checked;
    var quarters = [], anyLate = false, unpaidLate = [], lateNow = [], fullYear = true, anyNow = false, amnestyNow = [];
    // RA 12001 Sec. 30 amnesty: interest and penalties on real property tax left unpaid before the Act took effect
    // (July 5, 2024) are waived when paid within two years (to July 5, 2026); the tax itself is still paid.
    // Shown on a tax clearance: 2024 Q1-Q2 paid Mar 11, 2025 with no penalty.
    var amnestyPay = payNum >= 20240705 && payNum <= 20260705;
    var dueOf = function (k) { return year * 10000 + (DUE[k][0] + 1) * 100 + DUE[k][1]; };
    var amnestyQ = function (k, y) { return amnestyPay && (y || year) * 10000 + (DUE[k][0] + 1) * 100 + DUE[k][1] < 20240705; };
    // months of interest for quarter k of year y paid on the target date, at most 36 (Sec. 255):
    // - rates you type in: 2% for each month or part of a month after that quarter's own deadline;
    // - built-in provincial rates, EARLIER years: counted from January of their year, the month of payment included,
    //   as on a municipal treasurer's Notice of Delinquency (Butch 2026-12-01): paid Dec 1, 2026, 2025 carries 48%,
    //   2024 and older 72%
    var LATE_RULE = qz ? 'january' : 'quarter';
    // built-in provincial rates: every late quarter, this year's too, counts from January of its year with the month of
    // payment included, as on the notice of delinquency and the provincial Order of Payment (Butch 2026-12-02, final:
    // paid Dec 2, 2026, Q1-Q3 are 12 months late, 24%); rates you type in count from each quarter's own deadline
    var monthsLate = function (y, k, own) {
      var start = (own || LATE_RULE === 'quarter') ? y * 12 + DUE[k][0] : y * 12 - 1;
      return Math.min(Math.max(payIdx - start, 1), 36);
    };
    for (var q = 0; q < 4; q++) {
      var dueNum = year * 10000 + (DUE[q][0] + 1) * 100 + DUE[q][1];
      var b = part(basic, q), s = part(sef, q), il = part(idle, q);
      var st = $('qs' + (q + 1)).value;  // now = paying now, paid = paid already, later = not paying now
      var past = payNum > dueNum, months = 0, amnesty = false;
      if (st === 'later') fullYear = false;
      if (st === 'now') anyNow = true;
      if (st === 'now' && past && amnestyQ(q)) { amnesty = true; amnestyNow.push('Q' + (q + 1)); }
      else if (st === 'now' && past) {  // late: every month or part of a month after the due date counts, up to 36
        months = monthsLate(year, q);
        anyLate = true; lateNow.push('Q' + (q + 1));
      }
      if (st === 'later' && past) unpaidLate.push('Q' + (q + 1));
      quarters.push({ q: q + 1, due: MONTHS[DUE[q][0]] + ' ' + DUE[q][1], b: b, s: s, i: il, months: months, st: st, past: past, amnesty: amnesty });
    }
    // discount: only for quarters paid now on or before their due date, and only when the property has no
    // delinquency: no unpaid earlier year and no quarter of this year past due, even when it is settled in this same
    // payment (built-in code Sec. 44, last line: "only ... to properties without any delinquency"; Butch 2026-12-01
    // chose this over the office practice on the notice and the Nov 3 receipt, which gave Q4 the 10%)
    // earlier years listed in step 2 are delinquent too, even when they are paid in this same payment
    // (Sec. 44, "without any delinquency"; Butch 2026-12-01)
    var owedEarlier = qz ? bkChain().rows.some(function (c) { return c.av > 0 && +c.inp.dataset.y1 < year; })
      : Array.prototype.some.call(document.querySelectorAll('#years-list .year-row'), function (row) {
          var mt = String(row.querySelector('.y-years').value).match(/^\s*(\d{4})/);
          return mt && +mt[1] < year && +mt[1] >= 1974 && Array.prototype.some.call(document.querySelectorAll('#years-list .y-av'), function (i) { return parseFloat(i.value) > 0; });
        });
    // built-in provincial rates (Butch 2026-12-02, final, from the Order of Payment): late quarters and earlier years
    // settled in this same payment do not take away the discount on a quarter still on time; rates you type in keep
    // the strict reading of "without any delinquency"
    var delinquent = !priorClear || unpaidLate.length > 0 || (!qz && (owedEarlier || anyLate));
    // discount for a year paid ahead, with the built-in provincial rates (Sec. 44, Butch 2026-12-03): the coming
    // year earns 10%, or 15% when the whole year is paid by September 30; two or more years ahead earn 20%
    function provDisc(ty, full) {
      var ahead = ty - pd[0];
      if (ahead >= 2) return 20;
      if (ahead === 1 && full && (pd[1] < 9 || (pd[1] === 9 && pd[2] <= 30))) return 15;
      return 10;
    }
    var disc = 0, discNote = '';
    if (!delinquent) {
      if (qz) {
        disc = provDisc(year, fullYear);
        discNote = disc === 20 ? 'paid two or more years ahead' : disc === 15 ? 'whole year paid on or before September 30, one year in advance' : 'paid on or before the quarterly deadlines';
      } else { disc = Math.min(num('disc'), 20); discNote = 'paid on time'; }
    }
    var tb = 0, ts = 0, ti = 0, bInt = 0, sInt = 0, iInt = 0, bDisc = 0, sDisc = 0;
    var qbody = $('q-body'); qbody.innerHTML = '';
    var addRow = function (body, cells, cls) {
      var tr = document.createElement('tr');
      if (cls) tr.className = cls;
      cells.forEach(function (c, i) {
        var td = document.createElement(i === 0 ? 'th' : 'td'); td.textContent = c; if (i === 0) td.scope = 'row'; tr.appendChild(td); });
      body.appendChild(tr);
    };
    quarters.forEach(function (x) {
      var cells, tax = r2(x.b + x.s + x.i);
      if (x.st !== 'now') {
        var lbl = x.st === 'paid' ? 'paid' : x.past ? 'unpaid, late' : 'not now';
        cells = ['Q' + x.q + ', due ' + x.due, lbl, peso(tax), '—', '—'];
      } else {
        var bAdj, sAdj, iAdj = 0, label;
        // keep centavos unrounded until the totals, so 15% of ₱500 is exactly ₱75 (not ₱75.04 from rounding each part)
        if (x.amnesty) { bAdj = 0; sAdj = 0; label = 'amnesty, no interest'; }
        else if (x.months) {
          bAdj = x.b * x.months * 2 / 100; sAdj = x.s * x.months * 2 / 100; iAdj = x.i * x.months * 2 / 100;
          label = x.months + ' mo late +' + (x.months * 2) + '%';
        }
        // the discount is only for the basic tax and the SEF (Sec. 251), never for the idle land tax
        else { bAdj = -x.b * disc / 100; sAdj = -x.s * disc / 100; label = disc ? 'on time −' + disc + '%' : 'on time, no discount'; }
        tb = r2(tb + x.b); ts = r2(ts + x.s); ti = r2(ti + x.i);
        // each quarter shows its share of the fund totals, so the quarters add up to the rounded totals exactly
        var qa;
        if (bAdj > 0) {
          var p0 = r2(bInt) + r2(sInt) + r2(iInt);
          bInt += bAdj; sInt += sAdj; iInt += iAdj;
          qa = r2(r2(bInt) + r2(sInt) + r2(iInt) - p0);
        } else {
          var d0 = rd(bDisc) + rd(sDisc);
          bDisc -= bAdj; sDisc -= sAdj;
          qa = -r2(rd(bDisc) + rd(sDisc) - d0) || 0;
        }
        cells = ['Q' + x.q + ', due ' + x.due, label, peso(tax), peso(qa), peso(r2(tax + qa))];
      }
      addRow(qbody, cells, x.st !== 'now' ? 'not-now' : '');
    });
    // as on official receipts (AF 56 and a tax clearance, 2026-11-28): each fund's interest and each fund's discount is
    // worked on its own and rounded once, e.g. 16% of ₱200.15 = ₱32.02 basic and ₱32.02 SEF
    var tbAdj = r2(r2(bInt) - rd(bDisc)), tsAdj = r2(r2(sInt) - rd(sDisc)), tiAdj = r2(iInt);
    var bDue = r2(tb + tbAdj), sDue = r2(ts + tsAdj), iDue = r2(ti + tiAdj);

    // earlier unpaid years (optional): each year's four quarters, all late, with interest up to 36 months (Sec. 255)
    var yrs = [], yNote = [], pre92 = false;
    // read the schedule: "2003-2019" or "2020" in Years; a blank assessed value means the line above; a phase-in
    // line taxes the value of the line above plus 35% or 70% of the increase (2020: 16,540 + 35% of 2,660 = 17,471)
    var lines = [];
    // built-in provincial rates: twelve fixed lines with the years of the province's general revisions, as on its
    // notice of delinquency; only the assessed values are typed (blank = nothing owed for those years)
    $('bk-part').hidden = !qz; $('free-part').hidden = qz;
    if (qz) {
      buildBrackets(year);
      // a blank box follows the amount written above it, as on the notice (Butch 2026-12-01); boxes above the
      // first amount stay out (those years are paid)
      bkChain().rows.forEach(function (c) {
        var inp = c.inp, a1 = +inp.dataset.y1, a2 = +inp.dataset.y2, above = c.av;
        inp.placeholder = above ? 'same, ' + above.toLocaleString('en-PH') : 'amount';
        lines.push({ y: a1, y2: a2, av: above, ph: PHASE[a1] && a1 === a2 ? PHASE[a1] : 100, fixed: true });
      });
    }
    if (!qz) Array.prototype.forEach.call(document.querySelectorAll('#years-list .year-row'), function (row) {
      var mt = String(row.querySelector('.y-years').value).match(/^\s*(\d{4})\s*(?:(?:-|–|—|to)\s*(\d{4}))?\s*$/i);
      row.querySelector('.y-years').classList.toggle('bad', !!row.querySelector('.y-years').value.trim() && !mt);
      if (!mt) return;
      var a1 = +mt[1], a2 = mt[2] ? +mt[2] : a1;
      if (a2 < a1) { var tmp = a1; a1 = a2; a2 = tmp; }
      lines.push({ y: a1, y2: a2, av: parseFloat(String(row.querySelector('.y-av').value).replace(/,/g, '')) || 0,
                   ph: parseFloat(row.querySelector('.y-phase').value) || 100 });
    });
    lines.sort(function (a, b) { return a.y - b.y; });
    // the value before the revision is the last different assessed value above, so 2020 (35%) and 2021 (70%)
    // at ₱19,200 both phase in from ₱16,540
    // newly declared property (Sec. 29 of the built-in code, RA 7160 Sec. 222): back taxes carry no interest if paid by
    // the end of the quarter after the notice of assessment was received; otherwise 2% a month from the month it was
    // received, the month of payment included, up to 72% (seminar exercise 5: received Sep 23, 2024, paid Dec 3,
    // 2026 = 28 months, 56%)
    var btTo = Math.floor(num('bt-to')) || 0, btMonths = null, btD = ($('bt-date').value || '').split('-').map(Number);
    if (btTo && btD.length === 3 && btD[0] > 1900) {
      var btQEnd = btD[0] * 12 + Math.floor((btD[1] - 1) / 3) * 3 + 5;  // last month of the quarter after receipt
      btMonths = payIdx <= btQEnd ? 0 : Math.min(payIdx - (btD[0] * 12 + btD[1] - 1) + 1, 36);
    }
    // no penalty at all on the years in step 2, e.g. land placed under CARP with a title issued to the Republic of the
    // Philippines (seminar exercise 6): only the tax is collected
    var noPen = $('no-pen').checked;
    var prevAv = 0, baseAv = 0;
    lines.forEach(function (ln) {
      if (ln.fixed && !(ln.av > 0)) return;  // a blank fixed line: those years are paid
      var y = ln.y, y2 = ln.y2, yav = ln.av > 0 ? ln.av : prevAv;
      if (yav !== prevAv) baseAv = prevAv;
      var old = baseAv;
      prevAv = yav;
      if (yFrom) y = Math.max(y, yFrom);
      if (yTo) y2 = Math.min(y2, yTo);
      if (y > y2) return;  // outside the years being paid
      if (!(y >= 1974) || !(yav > 0)) return;
      if (y2 >= year) { yNote.push(y2 > y ? y + '-' + y2 : y); return; }
      if (y < 1992) pre92 = true;
      var ph_ = ln.ph;
      var shown = yav;
      if (ph_ < 100 && old > 0 && yav > old) yav = r2(old + (yav - old) * ph_ / 100);
      // a phased-in year is worked as two lines, as on the notice of delinquency: the tax on the old value, and
      // the tax on the part of the increase, each with its own interest rounded per fund
      // a year in step 2 that is not over on the payment date (tax year 2027 with 2026 in step 2, paid Dec 2, 2026):
      // its late quarters get interest and its quarters not yet due are on time, as on the Order of Payment
      // ("2026 (1-3)" +24%, "2026 (4)" -10%); Butch 2026-12-02
      var dueK = function (k) { return y * 10000 + (DUE[k][0] + 1) * 100 + DUE[k][1]; };
      if (y === y2 && dueK(3) >= payNum) {
        var yb_ = r2(yav * bRate / 100), ys_ = r2(yav * sRate / 100), yi_ = r2(yav * iRate / 100);
        var lateK = [0, 1, 2, 3].filter(function (k) { return dueK(k) < payNum; });
        var onK = [0, 1, 2, 3].filter(function (k) { return dueK(k) >= payNum; });
        var ordQ = ['1st', '2nd', '3rd', '4th'];
        var qLab = function (ks) { return y + ', ' + ordQ[ks[0]] + (ks.length > 1 ? '-' + ordQ[ks[ks.length - 1]] : '') + ' qtr'; };
        var onDisc = qz ? 10 : 0;
        [lateK, onK].forEach(function (ks, gi) {
          if (!ks.length) return;
          var gb = 0, gs = 0, gi_ = 0, bA = 0, sA = 0, iA = 0, m = gi ? 0 : monthsLate(y, ks[0]);
          ks.forEach(function (k) {
            var qb = part(yb_, k), qs = part(ys_, k), qi = part(yi_, k);
            gb = r2(gb + qb); gs = r2(gs + qs); gi_ = r2(gi_ + qi);
            if (!gi) { var mk = monthsLate(y, k); bA += qb * mk * 2 / 100; sA += qs * mk * 2 / 100; iA += qi * mk * 2 / 100; }
            else { bA -= qb * onDisc / 100; sA -= qs * onDisc / 100; }
          });
          bA = gi ? rd(bA) : r2(bA); sA = gi ? rd(sA) : r2(sA); iA = r2(iA);
          var lab = ks.length === 4 ? String(y) : y + ' (' + ordQ[ks[0]] + (ks.length > 1 ? '-' + ordQ[ks[ks.length - 1]] : '') + ')';
          yrs.push({ y: y + gi / 10, label: lab, n: 1, av: yav, shown: yav, ph: 100,
                     pieces: [{ av: yav, b: gb, s: gs, i: gi_, bI: bA, sI: sA, iI: iA }],
                     b: gb, s: gs, i: gi_, bI: bA, sI: sA, iI: iA, rate: gi ? (onDisc ? 'on time -' + onDisc + '%' : 'on time') : 'interest ' + (m * 2) + '%',
                     note: gi ? '' : noPen ? 'no penalty' : m >= 36 ? 'maximum penalty' : m ? m + ' mos. delayed' : '' });
        });
        return;
      }
      var pieces = yav !== shown ? [old, r2(yav - old)] : [yav];
      var yb = 0, ys = 0, yi = 0, ybI = 0, ysI = 0, yiI = 0, pcts = [], amn = 0, qLabels = [], plist = [];
      pieces.forEach(function (pv, pi) {
        var pb = r2(pv * bRate / 100), ps = r2(pv * sRate / 100), pil = r2(pv * iRate / 100), bI = 0, sI = 0, iI = 0;
        var tB = 0, tS = 0, tI = 0;
        for (var yy = y; yy <= y2; yy++) {
          yb = r2(yb + pb); ys = r2(ys + ps); yi = r2(yi + pil);
          tB = r2(tB + pb); tS = r2(tS + ps); tI = r2(tI + pil);
          for (var k = 0; k < 4; k++) {
            if (amnestyQ(k, yy)) { if (!pi) amn++; continue; }
            var m = noPen ? 0 : btTo && yy <= btTo && btMonths !== null ? btMonths : monthsLate(yy, k);
            // years before 1992 fell under PD 464 (Real Property Tax Code), Sec. 66: 2% a month, at most 24%
            if (yy < 1992) m = Math.min(m, 12);
            bI += part(pb, k) * m * 2 / 100; sI += part(ps, k) * m * 2 / 100; iI += part(pil, k) * m * 2 / 100;
            if (!pi) { pcts.push(m * 2); if (y2 === y) qLabels.push('Q' + (k + 1) + ' ' + (m * 2) + '%'); }
          }
        }
        ybI = r2(ybI + r2(bI)); ysI = r2(ysI + r2(sI)); yiI = r2(yiI + r2(iI));
        plist.push({ av: pv, b: tB, s: tS, i: tI, bI: r2(bI), sI: r2(sI), iI: r2(iI) });
      });
      var n = y2 - y + 1, rate;
      var lo = Math.min.apply(null, pcts), hi = Math.max.apply(null, pcts);
      if (!pcts.length) rate = 'amnesty, no interest';
      else if (lo === hi) rate = 'interest ' + hi + '%' + (hi === 72 ? ' (36-month cap)' : hi === 24 && y2 < 1992 ? ' (PD 464 cap)' : '') + (amn ? ' on the quarters outside the amnesty' : '');
      else if (n === 1) rate = (amn ? 'Q1-Q' + amn + ' amnesty; ' : '') + qLabels.join(', ');
      else rate = 'interest from ' + lo + '% to ' + hi + '%';
      if (yav !== shown) rate = 'phase-in ' + ph_ + '% of the increase; ' + rate;
      yrs.push({ y: y, label: n > 1 ? y + '-' + y2 : String(y), n: n, av: yav, shown: shown, ph: ph_, pieces: plist, b: yb, s: ys, i: yi, bI: ybI, sI: ysI, iI: yiI, rate: rate, pcts: pcts, bt: !!(btTo && y2 <= btTo && btMonths !== null && !noPen) });
    });
    yrs.sort(function (a, b) { return a.y - b.y; });
    // Statement of account, laid out like a treasurer's notice of delinquency: one line per year or range of years,
    // a separate line for the phased-in part of an increase, then this year's unpaid quarters grouped by their rate
    // laid out like the province's computation slide (Butch 2026-12-03): the basic tax per line, its (discount) or
    // penalty and total, then BASIC, SEF and the total tax due; each line keeps its funds apart
    var st = [], tot = { b: 0, s: 0, i: 0, pb: 0, ps: 0, pi: 0 }, avSeen = [], yMin = 0, yMax = 0;
    var stLine = function (years, y1, y2, avNum, b, s_, i_, pb, ps, pi_, note) {
      st.push({ years: years, y1: y1, y2: y2, b: b, pb: pb, note: note || '' });
      tot.b = r2(tot.b + b); tot.s = r2(tot.s + s_); tot.i = r2(tot.i + i_);
      tot.pb = r2(tot.pb + pb); tot.ps = r2(tot.ps + ps); tot.pi = r2(tot.pi + pi_);
      if (avNum && !avSeen.some(function (a) { return a[1] === avNum; })) avSeen.push([y1, avNum]);
      if (!yMin || y1 < yMin) yMin = y1;
      if (y2 > yMax) yMax = y2;
    };
    var penNote = function (pcts, old) {
      if (noPen) return 'no penalty';
      if (!pcts.length) return 'amnesty, no penalty';
      var lo = Math.min.apply(null, pcts), hi = Math.max.apply(null, pcts);
      if (hi === 0) return '';
      if (lo === 72 || (old && lo === 24)) return 'maximum penalty' + (old ? ' (PD 464)' : '');
      return lo === hi ? (hi / 2) + ' mos. delayed' : (lo / 2) + '-' + (hi / 2) + ' mos. delayed';
    };
    yrs.forEach(function (r) {
      bDue = r2(bDue + r.b + r.bI); sDue = r2(sDue + r.s + r.sI); iDue = r2(iDue + r.i + r.iI);
      r.pieces.forEach(function (pc, pi) {
        var yl = r.pieces.length > 1 ? r.label + (pi ? ' (' + r.ph + '% of increase)' : ' (old AV)') : r.label + (r.bt ? ' BT' : '');
        var y1 = Math.floor(r.y);
        stLine(yl, y1, y1 + r.n - 1, pi || r.y % 1 ? 0 : r.shown, pc.b, pc.s, pc.i, pc.bI, pc.sI, pc.iI,
               r.note !== undefined ? r.note : penNote(r.pcts || [], r.y < 1992));
      });
    });
    // this year: quarters paid now, grouped when they carry the same rate (e.g. "Q1-Q3" at 24% and "Q4" at -10%)
    var groups = [];
    quarters.forEach(function (x) {
      if (x.st !== 'now' || !(av > 0)) return;  // no assessed value for this year (e.g. B picked above): no lines
      var key = x.amnesty ? 'a' : x.months ? 'm' + x.months : 'd';
      var g = groups.length && groups[groups.length - 1].key === key ? groups[groups.length - 1] : null;
      if (!g) { g = { key: key, q1: x.q, q2: x.q, b: 0, s: 0, i: 0, bA: 0, sA: 0, iA: 0 }; groups.push(g); }
      g.q2 = x.q; g.b = r2(g.b + x.b); g.s = r2(g.s + x.s); g.i = r2(g.i + x.i);
      if (x.amnesty) return;
      if (x.months) { g.bA += x.b * x.months * 2 / 100; g.sA += x.s * x.months * 2 / 100; g.iA += x.i * x.months * 2 / 100; }
      else { g.bA -= x.b * disc / 100; g.sA -= x.s * disc / 100; }
    });
    var ord = ['1st', '2nd', '3rd', '4th'];
    groups.forEach(function (g, gi) {
      var ql = g.q1 === 1 && g.q2 === 4 ? '' : g.q1 === g.q2 ? ', ' + ord[g.q1 - 1] + ' qtr' : ', ' + ord[g.q1 - 1] + '-' + ord[g.q2 - 1] + ' qtr';
      var m_ = +String(g.key).slice(1);
      stLine(year + (ql ? ' (' + ql.slice(2).replace(' qtr', '') + ')' : ''), year, year, gi ? 0 : av, g.b, g.s, g.i,
             g.bA > 0 ? r2(g.bA) : rd(g.bA), g.sA > 0 ? r2(g.sA) : rd(g.sA), r2(g.iA),
             g.key === 'a' ? 'amnesty, no penalty' : g.key[0] === 'm' ? (m_ >= 36 ? 'maximum penalty' : m_ + ' mos. delayed') : '');
    });
    // next year paid in advance in this same payment (Order of Payment: 2027 at -10% on Dec 2, 2026); built-in
    // rates: 15% for the whole year by September 30, otherwise 10% (Butch 2026-11-12); typed rates: the discount above
    var advOn = $('adv-next').checked && av > 0 && !thisOut, advDisc = 0;
    $('adv-next-year').textContent = String(year + 1);
    if (advOn) {
      advDisc = qz ? provDisc(year + 1, true) : Math.min(num('disc'), 20);
      var nb = r2(av * bRate / 100), ns = r2(av * sRate / 100), ni = r2(av * iRate / 100);
      var nbD = rd(nb * advDisc / 100), nsD = rd(ns * advDisc / 100);
      stLine(String(year + 1), year + 1, year + 1, av, nb, ns, ni, -nbD, -nsD, 0, '');
      bDue = r2(bDue + nb - nbD); sDue = r2(sDue + ns - nsD); iDue = r2(iDue + ni);
    }
    var sbody = $('stmt-body'); sbody.innerHTML = '';
    var money = function (n) { var t = Math.abs(n).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); return n < 0 ? '(' + t + ')' : t; };
    var mkRow = function (body, cells, cls) {
      var tr = document.createElement('tr'); if (cls) tr.className = cls;
      cells.forEach(function (c) {
        var td = document.createElement(c.th ? 'th' : 'td'); if (c.th) td.scope = 'row';
        if (c.span) td.colSpan = c.span; if (c.cls) td.className = c.cls;
        if (c.th) String(c.t).split(' ').forEach(function (w, k) {  // words never break at a hyphen ("2022-2024")
          if (k) td.appendChild(document.createTextNode(' '));
          var sp = document.createElement('span'); sp.className = 'nw'; sp.textContent = w; td.appendChild(sp);
        }); else td.textContent = c.t;
        if (c.small) { var sm = document.createElement('small'); sm.textContent = c.small; td.appendChild(sm); }
        tr.appendChild(td);
      });
      body.appendChild(tr);
    };
    // consecutive years with the same tax and the same penalty share one line, as on the slide ("2022 - 2024")
    var merged = [];
    st.forEach(function (l) {
      var pv = merged[merged.length - 1], plain = /^\d{4}(-\d{4})?( BT)?$/;
      var per = function (x) { return r2(x.b / (x.y2 - x.y1 + 1)); }, perP = function (x) { return r2(x.pb / (x.y2 - x.y1 + 1)); };
      if (pv && l.note && pv.note === l.note && plain.test(pv.years) && plain.test(l.years) && pv.y2 + 1 === l.y1 &&
          /BT$/.test(pv.years) === /BT$/.test(l.years) && per(pv) === per(l) && perP(pv) === perP(l)) {
        pv.y2 = l.y2; pv.b = r2(pv.b + l.b); pv.pb = r2(pv.pb + l.pb);
        pv.years = pv.y1 + '-' + pv.y2 + (/BT$/.test(l.years) ? ' BT' : '');
      } else merged.push({ years: l.years, y1: l.y1, y2: l.y2, b: l.b, pb: l.pb, note: l.note });
    });
    merged.forEach(function (l) {
      mkRow(sbody, [{ t: l.years, th: true, small: l.note }, { t: money(l.b) }, { t: l.pb ? money(l.pb) : '' }, { t: money(r2(l.b + l.pb)) }],
            /increase\)$/.test(l.years) ? 'phase' : '');
    });
    var sfoot = $('stmt-foot'); sfoot.innerHTML = '';
    var basicT = r2(tot.b + tot.pb), sefT = r2(tot.s + tot.ps), idleT = r2(tot.i + tot.pi), allT = r2(basicT + sefT + idleT);
    mkRow(sfoot, [{ t: 'BASIC', span: 3, cls: 'lbl' }, { t: money(basicT) }]);
    mkRow(sfoot, [{ t: 'SEF', span: 3, cls: 'lbl' }, { t: money(sefT) }]);
    if (idleOn) mkRow(sfoot, [{ t: 'IDLE LAND TAX', span: 3, cls: 'lbl' }, { t: money(idleT) }]);
    var period = yMin === yMax ? String(yMin) : yMin + ' - ' + yMax;
    var anyPen = st.some(function (l) { return l.pb > 0; });
    var lastDay = new Date(Date.UTC(pd[0], pd[1], 0)).getUTCDate();
    mkRow(sfoot, [{ t: 'TOTAL TAX DUE FOR ' + period, span: 3, cls: 'lbl', small: anyPen ? 'Valid on or before ' + MONTHS[pd[1] - 1] + ' ' + lastDay + ', ' + pd[0] : '' },
                  { t: money(allT), cls: 'grand' }], 'grand-row');
    // the heading lines of the slide
    var discs = [];
    if (st.some(function (l) { return l.pb < 0 && l.years.indexOf(String(year + 1)) !== 0; }) && disc) discs.push(disc + '%' + (qz ? (disc === 10 ? ' prompt payment' : disc === 15 ? ' 1 year advance' : ' advance') : ''));
    if (advOn && advDisc) discs.push(advDisc + '%' + (qz ? (advDisc === 10 ? ' prompt payment' : advDisc === 15 ? ' 1 year advance' : ' advance') : ''));
    var uniq = discs.filter(function (d, k) { return discs.indexOf(d) === k; });
    $('c-date').textContent = MONTHS_LONG[pd[1] - 1] + ' ' + pd[2] + ', ' + pd[0];
    $('c-period').textContent = period;
    $('c-disc').textContent = uniq.length ? uniq.join(' | ') : 'none';
    $('c-av').textContent = avSeen.length > 1 ? avSeen.map(function (a) { return a[0] + ': ' + money(a[1]); }).join(', ') : avSeen.length ? money(avSeen[0][1]) : '';
    $('c-rate').textContent = 'Basic ' + bRate + '% | SEF ' + sRate + '%' + (idleOn ? ' | Idle land ' + iRate + '%' : '');
    $('c-pen').textContent = noPen && yrs.length ? 'none on the earlier years' : '2% per month (72% maximum)';
    $('c-taxhead').textContent = 'Tax due (at ' + bRate + '%)';
    $('stmt-out').hidden = !st.length;
    var onTimeNow = quarters.some(function (x) { return x.st === 'now' && !x.past; });
    var adjLabel = anyLate ? (disc && onTimeNow ? 'Interest less discount' : 'Interest') : disc ? 'Discount (' + disc + '%, ' + discNote + ')' : 'Discount';
    var notes = [];
    if (rolledNote) notes.push(rolledNote);
    if (capNote) notes.push(capNote);
    if (avFrom === 'above') notes.push('This year\'s assessed value, ' + peso(av) + ', follows the last amount in step 2, the same as in step 3.');
    if (pre92) notes.push('Years before 1992 fell under the old Real Property Tax Code (PD 464), before RA 7160 took effect: its penalty is 2% a month, up to 24% of the tax (Sec. 66), so the calculator charges those years at most 24%.');
    if (yNote.length) notes.push('Earlier years must come before tax year ' + year + ', so ' + yNote.join(', ') + (yNote.length > 1 ? ' are' : ' is') + ' left out.');
    var nYrs = yrs.filter(function (r) { return r.y % 1 === 0; }).length;
    if (yrs.length) notes.push('The amount to pay includes ' + nYrs + ' earlier year' + (nYrs > 1 ? 's' : '') + ' (see "Statement of account" below). The treasurer applies a payment to the oldest year first (Sec. 250).');
    if (idleOn) notes.push('The idle land tax of ' + iRate + '% is added. It gets interest when late, but no discount, because the discount is only for the basic tax and the SEF (Sec. 251).');
    if (unpaidLate.length) notes.push(unpaidLate.join(', ') + ' of this year ' + (unpaidLate.length > 1 ? 'are' : 'is') + ' past due and unpaid. The treasurer applies any payment to the oldest unpaid tax first (Sec. 250), so this payment would go there first.');
    if (amnestyNow.length) notes.push(amnestyNow.join(', ') + ' of ' + year + (amnestyNow.length > 1 ? ' were' : ' was') + ' unpaid before RA 12001 took effect on July 5, 2024, and this payment is within the two-year amnesty, so ' + (amnestyNow.length > 1 ? 'they carry' : 'it carries') + ' no interest (Sec. 30). The tax itself is still paid.');
    if (anyLate) notes.push('Interest is added because ' + lateNow.join(', ') + (lateNow.length > 1 ? ' are' : ' is') + ' marked "Unpaid" and past the due date: 2% for each month or part of a month ' +
      (qz ? 'from January of the tax year, the month of payment included, as on the treasurer\'s order of payment.' : 'after each quarter\'s deadline, the month of payment included.') + ' If you already paid ' + (lateNow.length > 1 ? 'them' : 'it') + ', set ' + (lateNow.length > 1 ? 'them' : 'it') + ' to "Paid" in step 5.');
    if (onTimeNow && delinquent) {
      var isAre = function (l) { return l.join(', ') + (l.length > 1 ? ' are' : ' is'); };
      var why = owedEarlier ? 'earlier years in step 2 are still unpaid, even if paid together now' : !priorClear ? 'an earlier year is unpaid' : anyLate ? isAre(lateNow) + ' paid late' : isAre(unpaidLate) + ' unpaid';
      notes.push('No discount, because ' + why + '. The discount is only for properties without any delinquency.');
    }
    if (thisOut) notes.push('Only the years ' + (yFrom ? yFrom + ' to ' : 'up to ') + yTo + ' are paid, so tax year ' + year + ' is left out.');
    if (btTo && btMonths !== null) notes.push('Back taxes up to ' + btTo + ': ' + (btMonths ? 'interest of 2% a month from the month the notice of assessment was received, ' + btMonths + ' months, ' + (btMonths * 2) + '%' : 'no interest, because they are paid by the end of the quarter after the notice of assessment was received') + ' (Sec. 222).');
    if (noPen && yrs.length) notes.push('No penalty is charged on the years in step 2, as for land under CARP titled to the Republic; only the tax is collected.');
    if (advOn) notes.push('Next year, ' + (year + 1) + ', is paid in advance in this payment, with a ' + advDisc + '% discount (see "Statement of account").');
    if (!(av > 0) && !yrs.length) notes = ['Type the assessed value in step 3 (or in step 2 for the years due) to see the tax.'];
    $('out-note').textContent = notes.join(' ');

    $('out-av').textContent = peso(av);
    Array.prototype.forEach.call(document.querySelectorAll('.idle-col'), function (c) { c.hidden = !idleOn; });
    $('t-basic').textContent = peso(tb); $('t-sef').textContent = peso(ts); $('t-idle').textContent = peso(ti); $('t-tax').textContent = peso(r2(tb + ts + ti));
    $('t-adj-label').textContent = adjLabel;
    $('t-badj').textContent = peso(tbAdj); $('t-sadj').textContent = peso(tsAdj); $('t-iadj').textContent = peso(tiAdj); $('t-adj').textContent = peso(r2(tbAdj + tsAdj + tiAdj));
    var tbd = r2(tb + tbAdj), tsd = r2(ts + tsAdj), tid = r2(ti + tiAdj);
    $('t-bdue').textContent = peso(tbd); $('t-sdue').textContent = peso(tsd); $('t-idue').textContent = peso(tid); $('t-due').textContent = peso(r2(tbd + tsd + tid));
    $('out-due').textContent = peso(r2(bDue + sDue + iDue));
    $('out-when').textContent = 'Tax year ' + year + ' (whole year ' + peso(r2(basic + sef + idle)) + '), target date of payment ' + MONTHS[pd[1] - 1] + ' ' + pd[2] + ', ' + pd[0];

    var rows = [], sum = 0;
    function add(who, base, pct, note) { var a = r2(base * pct / 100); sum = r2(sum + a); rows.push([who, pct + '%', a, note || '']); }
    var n = Math.floor(num('brgy-count'));
    var allBrgys = function (where) {
      var pool = r2(bDue * 15 / 100);
      add('All barangays of the ' + where + ', shared equally', bDue, 15, n > 0 ? peso(r2(pool / n)) + ' each for ' + n + ' barangays' : 'enter the number of barangays to see each one');
    };
    // Sec. 271 (basic tax with its interest), Sec. 272 (SEF) and Sec. 273 (idle land tax)
    if (city) {
      add('City general fund', bDue, 70);
      add('Barangay where the property is', bDue, 15, 'half of the 30% barangay share');
      allBrgys('city');
      rows.push(['City school board', '100%', sDue, 'all of the SEF']); sum = r2(sum + sDue);
      if (idleOn) { rows.push(['City general fund (idle land tax)', '100%', iDue, 'Sec. 273']); sum = r2(sum + iDue); }
    } else if (mm) {
      add('Metro Manila Development Authority', bDue, 35);
      add('Municipality general fund', bDue, 35);
      add('Barangay where the property is', bDue, 15, 'half of the 30% barangay share');
      allBrgys('municipality');
      rows.push(['Municipal school board', '100%', sDue, 'all of the SEF']); sum = r2(sum + sDue);
      if (idleOn) { add('Metro Manila Development Authority (idle land tax)', iDue, 50); add('Municipality general fund (idle land tax)', iDue, 50); }
    } else {
      add('Province general fund', bDue, 35);
      add('Municipality general fund', bDue, 40);
      add('Barangay where the property is', bDue, 25);
      add('Provincial school board (SEF)', sDue, 50);
      add('Municipal school board (SEF)', sDue, 50);
      if (idleOn) { rows.push(['Province general fund (idle land tax)', '100%', iDue, 'Sec. 273']); sum = r2(sum + iDue); }
    }
    // keep the total exact: put any one-centavo rounding difference on the largest share
    var total = r2(bDue + sDue + iDue), diff = r2(total - sum);
    if (diff !== 0) { var big = 0; rows.forEach(function (r, i) { if (r[2] > rows[big][2]) big = i; }); rows[big][2] = r2(rows[big][2] + diff); }
    var body = $('share-body'); body.innerHTML = '';
    rows.forEach(function (r) {
      var tr = document.createElement('tr');
      [r[0], r[1], peso(r[2])].forEach(function (c, i) { var td = document.createElement(i === 0 ? 'th' : 'td'); td.textContent = c; if (i === 0) td.scope = 'row'; tr.appendChild(td); });
      if (r[3]) { var small = document.createElement('small'); small.textContent = r[3]; tr.firstChild.appendChild(document.createElement('br')); tr.firstChild.appendChild(small); }
      body.appendChild(tr);
    });
    $('share-total').textContent = peso(total);
  }
  var yearCount = 0;
  function addYear() {
    var tpl = $('year-tpl').content.firstElementChild.cloneNode(true);
    yearCount++;
    tpl.querySelectorAll('input, select').forEach(function (inp) { inp.id = inp.className.replace('y-', 'y') + yearCount; inp.name = inp.id; });
    $('years-list').appendChild(tpl);
    $('year-head').hidden = false;
    tpl.querySelector('.y-years').focus();
    calc();
  }
  $('add-year').addEventListener('click', addYear);
  $('years-list').addEventListener('click', function (e) {
    var b = e.target.closest('.y-remove'); if (!b) return;
    b.closest('.year-row').remove();
    $('year-head').hidden = !document.querySelector('#years-list .year-row'); calc();
  });
  $('kind').addEventListener('change', function () { fillClasses(); lastLevelKey = null; });
  $('klass').addEventListener('change', function () { lastLevelKey = null; });
  function onEdit(e) {  // the "fully paid, next year" note stays until the year or a quarter is changed again
    var t = e.target;
    if (t.id === 'taxyear' || (/^qs/.test(t.id) && t.value === 'paid')) rolledNote = '';
    // built-in rates: step 3's assessed value and this year's box in step 2 are the same amount, both ways
    if (t.id === 'av' && !$('bk-part').hidden) $('bk-now').value = t.value;
    calc();
  }
  // a typed amount must not change when the mouse wheel scrolls over the box (Butch 2026-12-01): stop the wheel
  // from stepping a number box and let the page scroll instead; the up and down arrows are hidden in the CSS
  f.addEventListener('wheel', function (e) {
    if (e.target.type === 'number' && document.activeElement === e.target) e.target.blur();
  }, { passive: true });
  f.addEventListener('keydown', function (e) {
    if (e.target.type === 'number' && (e.key === 'ArrowUp' || e.key === 'ArrowDown')) e.preventDefault();
  });
  f.addEventListener('input', onEdit);
  f.addEventListener('change', onEdit);
  f.addEventListener('submit', function (e) { e.preventDefault(); calc(); });
  fillClasses();
  calc();
})();
""".replace("__LEVELS__", json.dumps(PROV_LEVELS))


def _field(label, control, hint=None, row_id=None, hidden=False, label_id=None):
    return t.div(t.label(label, control, t.small(hint, class_="hint") if hint else None, id=label_id),
                 class_="field", id=row_id, hidden=hidden)


def _check(id_, label, checked=False):
    return t.label(t.input(type="checkbox", id=id_, name=id_, checked=checked), " ", label, class_="choice check-line")


def _year_template():
    """One line of the earlier-years schedule, laid out like a line of a notice of delinquency; copied by the script
    each time "Add a line" is pressed."""
    return t.template(t.div(
        t.input(type="text", class_="y-years", placeholder="e.g. 2003-2019", aria_label="Years"),
        t.input(type="number", class_="y-av", step="any", min="0", inputmode="decimal", placeholder="same",
                aria_label="Assessed value"),
        t.select(t.option("Full", value="100"), t.option("35%", value="35"),
                 t.option("70%", value="70"), class_="y-phase", aria_label="Phase-in"),
        t.button("×", type="button", class_="y-remove", aria_label="Remove this line"),
        class_="year-row"), id="year-tpl")


def _num(id_, value="", step="any", minimum="0", maximum=None, placeholder=None):
    return t.input(type="number", id=id_, name=id_, value=value, step=step, min=minimum, max=maximum,
                   inputmode="decimal", placeholder=placeholder)


def _radio(name, value, label, checked=False):
    return t.label(t.input(type="radio", name=name, value=value, checked=checked), " ", label, class_="choice")


def _quarter_select(q):
    return t.select(t.option("Unpaid", value="now"), t.option("Paid", value="paid"), id="qs%d" % q, name="qs%d" % q)


def _guide_link():
    """Box under the intro pointing to the how-to post; shown only once that post is live."""
    from pages import post_is_live  # imported here: pages.py imports this module
    if not post_is_live(RPT_GUIDE_URL):
        return ""
    return t.p(t.b("New to the calculator? "), "Read the step-by-step guide with worked examples: ",
               t.a("How to Use the RPT Calculator", href=RPT_GUIDE_URL), ".", class_="rpt-guide")


def _example(title, setup, lines, result):
    """One worked example: what was typed in, what the calculator shows, and the lesson."""
    return t.div(
        t.h3(title),
        t.p(t.b("What you type: "), setup),
        t.ul([t.li(x) for x in lines], class_="rpt-steps"),
        t.p(t.b("Result: "), result),
        class_="card rpt-example",
    )


def _explanations():
    """How the calculator works, how to read its results, and worked examples (Butch 2026-11-24: "make more
    explanations to get useful information"). The step-by-step how-to post and the Study Notes on real property
    tax are linked, not repeated. Every example below was run in the calculator before publishing."""
    return [
        t.h2("How the calculator works it out"),
        t.p("The calculator works in five steps. Knowing them helps you check your own tax bill."),
        t.ol(
            t.li(t.b("Assessed value. "), "Real property tax is charged on the assessed value, not on what the property "
                 "would sell for. Assessed value is the market value times the assessment level that the local ordinance "
                 "sets for the property's class and actual use (Sec. 218). If you know the assessed value from your tax "
                 "declaration, the calculator uses it as it is."),
            t.li(t.b("Basic tax and SEF. "), "The basic tax is the assessed value times the basic rate: up to 1% when the "
                 "province levies it (for property in a municipality), or up to 2% in a city or a Metro Manila municipality "
                 "(Sec. 233). The Special Education Fund (SEF) tax is another 1% of the assessed value (Sec. 235). So at the "
                 "highest rates, a property in a municipality pays 2% of its assessed value a year, and one in a city pays 3%."),
            t.li(t.b("Four equal quarters. "), "The year's tax may be paid without interest in four equal installments, "
                 "due on or before March 31, June 30, September 30 and December 31 (Sec. 250). The calculator divides "
                 "the basic tax and the SEF by four; if the amount does not divide evenly, the centavos are rounded "
                 "so that the quarters add up to the year's tax. With the built-in provincial rates it works as on the "
                 "treasurer's order of payment: Q1 to Q3 are cut to the centavo and Q4 takes the rest, so ₱400.30 a year "
                 "is ₱100.07 for each of Q1 to Q3 and ₱100.09 for Q4."),
            t.li(t.b("Discount or interest, quarter by quarter. "), "Each quarter marked \"Unpaid\" is compared with the "
                 "target date of payment. Paid on or before its due date, it can earn the discount for prompt or advance "
                 "payment, which the law caps at 20% of the annual tax (Sec. 251). Paid after its due date, it earns interest of 2% "
                 "for each month or part of a month, for at most 36 months, or 72% in all (Sec. 255). With rates you type "
                 "in, each quarter's months are counted from its own deadline: paid in November, Q1 is eight months late (16%), "
                 "Q2 five months (10%) and Q3 two months (4%). With the built-in provincial rates, the calculator counts as "
                 "the treasurer's order of payment and notice of delinquency do: from January of the tax year, with the "
                 "month of payment included. Paid on December 2, Q1 to Q3 are 12 months late and all carry 24%, last "
                 "year's tax 48%, and older years 72%."),
            t.li(t.b("No discount while anything is left unpaid. "), "With the built-in provincial rates, a quarter paid on "
                 "time keeps its 10% discount even when late quarters or earlier years are settled in the same payment, as "
                 "on the treasurer's order of payment: paid on December 2 with late Q1 to Q3, Q4 still gets 10%. Next year "
                 "can be paid in advance in the same payment, at 10% (15% if paid by September 30). The discount is cut, "
                 "not rounded, to the centavo, so 10% of ₱100.09 is ₱10.00. With rates you type in, the calculator follows "
                 "the strict reading of \"without any delinquency\": a late quarter or an earlier year in the same payment "
                 "takes the discount away."),
            class_="rpt-steps",
        ),
        t.p("As on official receipts, the basic tax and the SEF are worked out separately: each one's interest and each "
            "one's discount is rounded to the centavo once, and the result is then shared out as shown in \"Who gets what\"."),
        t.p(t.b("RA 12001 amnesty. "), "Interest and penalties on real property tax left unpaid before July 5, 2024, "
            "when the Real Property Valuation and Assessment Reform Act took effect, were waived if paid by July 5, 2026 "
            "(Sec. 30). The tax itself still had to be paid. If your target date falls in that window, the calculator "
            "shows those quarters with no interest, so you can check an old receipt or tax clearance. The amnesty did "
            "not cover property already sold at auction, under a compromise agreement, or in a pending court case."),
        t.h2("Reading your results"),
        t.ul(
            t.li(t.b("Amount to pay. "), "The big figure is what you would bring to the treasurer's office on the target "
                 "date: the tax for every quarter marked \"Unpaid\", less any discount or plus any interest. Quarters "
                 "marked \"Paid\" are left out."),
            t.li(t.b("The line under the assessed value. "), "It shows the tax year, the tax for the whole year before any "
                 "discount or interest, and the target date, so you can see at a glance which case you are looking at."),
            t.li(t.b("Notes in the result box. "), "When a quarter is past due, a short note says which one and why there "
                 "is interest or no discount. If the note names a quarter you have already paid, set it to \"Paid\"."),
            t.li(t.b("Quarter by quarter. "), "Each row shows one installment and its status. \"On time −10%\" means it earns "
                 "a 10% discount. \"2 mo late +4%\" means the quarter is two months late (a part of a month counts as a whole "
                 "month), so 4% is added. "
                 "\"On time, no discount\" means the quarter is not yet due, but another quarter is overdue."),
            t.li(t.b("Basic RPT and SEF columns. "), "The summary table keeps the two taxes apart because they go to "
                 "different funds. The basic tax and its interest go to the general funds of the local governments; the "
                 "SEF goes to the school boards."),
            t.li(t.b("Who gets what. "), "This table splits the amount you pay among the local governments and school "
                 "boards, as explained in \"How the tax is shared\" below."),
            class_="plain-list rpt-notes",
        ),
        t.h2("Worked examples"),
        t.p("These three cases use rates you type in yourself, so they work for any local government. The step-by-step "
            "guide has more examples with the built-in provincial rates."),
        _example(
            "1. A lot in a city, paid in full early",
            "A city with 20 barangays. Assessed value ₱80,000. Basic rate 2%, SEF 1%, discount 10%. Tax year 2027, "
            "target date February 15, 2027, all four quarters \"Unpaid\".",
            ["Basic tax: ₱80,000 × 2% = ₱1,600. SEF: ₱80,000 × 1% = ₱800. Tax for the year: ₱2,400, or ₱600 a quarter.",
             "Every quarter is paid before its due date, so each one earns 10%: ₱60 off each, ₱240 in all.",
             "Who gets what: the basic tax after discount is ₱1,440. The city gets 70% (₱1,008), the barangay where the "
             "lot is gets 15% (₱216), and the other 15% (₱216) is shared by all 20 barangays, ₱10.80 each. The city "
             "school board gets the whole SEF after discount, ₱720."],
            "₱2,160 to pay, ₱240 less than the full tax."),
        _example(
            "2. Two quarters left, one of them late",
            "A municipality, with rates you type in. Assessed value ₱40,000. Basic rate 1%, SEF 1%, discount 10%. "
            "Tax year 2026, Q1 and Q2 \"Paid\", Q3 and Q4 \"Unpaid\", target date November 5, 2026.",
            ["Tax for the year: ₱400 basic + ₱400 SEF = ₱800, or ₱200 a quarter.",
             "Q3 was due September 30. October and part of November count as two months: 2 × 2% = 4%, or ₱8 interest.",
             "Q4 is not due until December 31, but because Q3 is overdue, Q4 gets no discount. It stays at ₱200.",
             "Had the same two quarters been paid on September 25, both would have been on time: ₱180 each, or ₱360."],
            "₱408 to pay. Paying six weeks earlier would have saved ₱48."),
        _example(
            "3. An old year and the 36-month cap",
            "A municipality, with rates you type in. Assessed value ₱40,000. Basic rate 1%, SEF 1%. Tax year 2023, "
            "all four quarters \"Unpaid\", target date November 24, 2026. All the other years are paid, so the box "
            "for earlier years stays ticked.",
            ["Each quarter's tax is ₱200, and all four are late.",
             "Q1, Q2 and Q3 of 2023 are 44, 41 and 38 months late, but interest stops at 36 months: 72%, or ₱144 each.",
             "Q4 was due December 31, 2023, so it is 35 months late: 70%, or ₱140.",
             "Interest: ₱144 × 3 + ₱140 = ₱572 on a tax of ₱800."],
            "₱1,372 to pay. The interest has stopped growing, but the tax itself stays a lien on the property until paid."),
    ]


def _faq():
    """Short answers to questions taxpayers ask about the calculator's figures."""
    qa = [
        ("Why is the calculator's amount different from my official receipt?",
         "Usually for one of four reasons: your local ordinance uses a different rate, discount or assessment level; the "
         "assessed value on your tax declaration has changed; part of your payment went to an older unpaid year first; "
         "or your bill includes something the calculator leaves out, such as a special levy for public works. Your "
         "treasurer's office can show you how its figure was computed."),
        ("I am paying before the deadline. Why is there no discount?",
         "Check the quarters in step 5 and the box for earlier years. If an earlier year is unpaid, the calculator "
         "treats the property as delinquent and gives no discount. With rates you type in, a past-due quarter of this "
         "year or an earlier year paid now does the same; with the built-in provincial rates, it does not. "
         "Mark the quarters you have paid as \"Paid\" and tick the box if earlier years are settled."),
        ("I paid last year's tax late. Do I lose this year's discount?",
         "In the calculator, not by itself. Once last year is fully paid, including its interest, the property has no unpaid "
         "earlier year, so leave the box for earlier years ticked."),
        ("Does interest keep growing forever?",
         "No. The law stops it at 36 months, so the most interest on any unpaid amount is 72% (Sec. 255). The unpaid tax "
         "itself remains a lien on the property until paid (Sec. 257), and the local government may collect it through the remedies the law allows."),
        ("Can I pay only one quarter at a time?",
         "Yes. The law allows four equal installments (Sec. 250). The \"Quarter by quarter\" table shows what each "
         "quarter costs on your target date, so you can read off the one you are paying now."),
        ("Where do I find the rates for my local government?",
         "In the revenue code of the province (for a municipality) or of the city, passed by its sanggunian. The "
         "treasurer's or assessor's office can tell you the current assessment levels, basic rate and discount."),
    ]
    out = [t.h2("Questions people ask")]
    for q, a in qa:
        out += [t.h3(q, class_="rpt-q"), t.p(a)]
    return out


def _read_more():
    """Links to the site's longer pieces on real property tax, shown only once each is live, so this page does not
    repeat them."""
    from pages import post_is_live, live_notes  # imported here: pages.py imports this module
    links = []
    if post_is_live(RPT_GUIDE_URL):
        links.append(t.li(t.a("How to Use the RPT Calculator", href=RPT_GUIDE_URL),
                          " walks through the calculator step by step, using the built-in provincial rates."))
    notes = {n["slug"]: n for n in live_notes()}
    for slug, what in [("real-property-tax-basics", " explains valuation, assessment levels, exemptions and appeals."),
                       ("paying-real-property-tax", " explains due dates, discounts, interest, and what happens when the tax stays unpaid.")]:
        if slug in notes:
            links.append(t.li(t.a("Study Note: " + notes[slug]["title"], href="/study-notes/%s/" % slug), what))
    try:
        import altos_guide  # noqa: F401  the ALTOS Demo Guide page, once it is added
        links.append(t.li(t.a("ALTOS Demo Guide", href="/tools/altos-demo-guide/"),
                          " shows how a treasury system computes the same tax at the counter."))
    except ImportError:
        pass
    if not links:
        return ""
    return t.div(t.h2("Read more"), t.ul(links, class_="plain-list rpt-notes"))


def rpt_page():
    law = "https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html"
    return {
        "title": "RPT Calculator", "active": RPT_URL, "url": RPT_URL, "og_type": "website",
        "seo_title": "Real Property Tax (Amilyar) Calculator, Philippines · Butch Mahinay",
        "description": "Free real property tax (amilyar) calculator for the Philippines: basic tax, SEF, discount or "
                       "interest by date of payment, earlier unpaid years, idle land tax, and each share for the local governments.",
        "body": [
            t.p("Free tool", class_="eyebrow"),
            t.h1("Real Property Tax Calculator"),
            t.p("Work out the yearly real property tax (amilyar) on a piece of land or a building, then see where "
                "every peso goes: the province, the municipality, the barangay and the school boards. "
                "Covers municipalities, cities and Metro Manila, earlier unpaid years and the idle land tax. "
                "Based on the Local Government Code of 1991 (RA 7160), with the rules of a provincial "
                "revenue code built in.", class_="lead"),
            _guide_link(),
            t.form(
                t.fieldset(
                    t.legend("1. Where is the property?"),
                    t.div(_radio("lgu", "prov", "In a municipality (built-in provincial rates)", True),
                          _radio("lgu", "mun", "In a municipality (type your own rates)"),
                          _radio("lgu", "city", "In a city"),
                          _radio("lgu", "mm", "In Metro Manila"), class_="choices"),
                    _field("Number of barangays in the city (optional)", _num("brgy-count", step="1", placeholder="e.g. 33"),
                           "Used to show each barangay's equal share.", row_id="brgy-count-row", hidden=True,
                           label_id="brgy-count-label"),
                ),
                t.fieldset(
                    t.legend("2. Years for which tax is due"),
                    t.div(
                        # one short line, the rest folded (Butch 2026-12-08: boxes come sooner on phones)
                        t.p("Starting from the oldest unpaid year, type the assessed value on the tax declaration. "
                            "A blank box copies the amount above it.", class_="hint block-hint"),
                        t.details(t.summary("How to fill this in"),
                        t.p("A blank box follows the amount written above it, as on a notice of delinquency, so type a "
                            "new amount only where the assessed value changed. Boxes above the first amount are paid "
                            "years and are left out. The years follow the general revisions of the "
                            "built-in provincial rates, as on its notice of delinquency: in 2020 and 2021 only 35% and "
                            "70% of the increase over the 2003-2019 value is taxed. Years before 1992 fell under the old "
                            "Real Property Tax Code (PD 464, Sec. 66): their penalty is 2% a month, up to 24%. "
                            "This year's box, left blank, also follows the amount above it. Beside each box, S (same) lets the next "
                            "blank boxes copy the amount; B (break) stops the copying there, so to see only 1985-1991, type "
                            "its amount and pick B.",
                            class_="hint block-hint"), class_="fill-help"),
                        t.div(t.span("Years for which tax is due"), t.span("Assessed value (₱)"), t.span("S / B"), class_="bk-head"),
                        t.div(id="bk-list"),
                        t.div(t.label("", id="bk-now-label", for_="bk-now"),
                              t.input(type="number", id="bk-now", step="any", min="0", inputmode="decimal"),
                              class_="bk-row bk-now"),
                        id="bk-part",
                    ),
                    t.div(
                    t.p("Type them the way a notice of delinquency lists them: one line for each year, or for a range of "
                        "years with the same assessed value (for example 2003-2019), and a new line each time the "
                        "assessed value changed. Leave the assessed value blank (\"same\") to use the line above. If the year "
                        "was a phase-in after a general revision, pick 35% or 70% of the increase: the increase is "
                        "counted from the assessed value before it changed. This year comes from steps 3 and 5.",
                        class_="hint block-hint"),
                    t.div(t.span("Years"), t.span("Assessed value (₱)"), t.span("Phase-in"), t.span(""),
                          class_="year-head", id="year-head", hidden=True),
                    t.div(id="years-list"),
                    t.button("+ Add a line", type="button", id="add-year", class_="rpt-btn add-year"),
                    _year_template(),
                    id="free-part", hidden=True,
                    ),
                    t.details(
                        t.summary("Special cases (optional)"),
                        t.p("Pay only some of the years:", class_="field-title"),
                        t.div(_field("From year", _num("yr-from", step="1", minimum="1974", maximum="2100", placeholder="e.g. 1996")),
                              _field("To year", _num("yr-to", step="1", minimum="1974", maximum="2100", placeholder="e.g. 2008")),
                              class_="field-pair"),
                        t.p("Newly declared property with back taxes:", class_="field-title"),
                        t.div(_field("Back taxes up to year", _num("bt-to", step="1", minimum="1974", maximum="2100", placeholder="e.g. 2024")),
                              _field("Notice of assessment received", t.input(type="date", id="bt-date", name="bt-date")),
                              class_="field-pair"),
                        _check("no-pen", "No penalty on the years above (e.g. land under CARP titled to the Republic)"),
                        class_="rpt-special",
                    ),
                ),
                t.fieldset(
                    t.legend("3. Assessed value"),
                    t.div(_radio("basis", "av", "I know the assessed value", True),
                          _radio("basis", "mv", "Compute it from the market value"), class_="choices"),
                    _field("Assessed value (₱)", _num("av", placeholder="e.g. 100000"),
                           "Shown on the tax declaration. With the built-in rates, it is the same as this year's box in step 2: change either one and the other follows.", row_id="av-row"),
                    t.div(
                        t.div(
                            _field("Property", t.select(t.option("Land", value="land"), t.option("Building", value="building"),
                                                        t.option("Machinery", value="machinery"),
                                                        t.option("Special class", value="special"), id="kind", name="kind")),
                            _field("Class or use", t.select(id="klass", name="klass"),
                                   "Fills in the assessment level from the built-in provincial revenue code."),
                            id="prov-class", class_="field-pair",
                        ),
                        t.div(
                            _field("Market value (₱)", _num("mv", "500000")),
                            _field("Assessment level (%)", _num("level", "5", maximum="100"),
                                   "Set by ordinance for each class of property; you can change it."),
                            class_="field-pair",
                        ),
                        id="mv-rows", hidden=True,
                    ),
                    _check("cap6", "First year of a new schedule of market values (RA 12001 6% cap)"),
                    _field("Last year's basic tax + SEF for the whole year (₱)", _num("prev-tax", placeholder="e.g. 1800"),
                           "From last year's receipt or tax bill. This year's basic tax and SEF are held to last year's "
                           "plus 6% (RA 12001 Sec. 29).", row_id="prev-row", hidden=True),
                ),
                t.fieldset(
                    t.legend("4. Tax rates"),
                    t.div(
                        _field("Basic RPT rate (%)", _num("basic-rate", "1", maximum="2"),
                               "Up to 1% in a province, up to 2% in a city or a Metro Manila municipality."),
                        _field("SEF rate (%)", _num("sef-rate", "1", maximum="1"),
                               "Special Education Fund, 1%."),
                        class_="field-pair",
                    ),
                    _check("idle", "Idle land: add the tax on idle lands"),
                    _field("Idle land tax rate (%)", _num("idle-rate", "3", maximum="5"),
                           "Up to 5% of the assessed value (Sec. 236); 3% under the built-in provincial rates. Only for "
                           "land the assessor has listed as idle.", row_id="idle-row", hidden=True),
                    _check("re", "Renewable energy equipment or machinery of a DOE-registered developer"),
                    t.p("Sets the basic tax at no more than 1% and the SEF at 0.5%, as in the built-in provincial "
                        "rates under RA 9513. The law caps all realty taxes on such property at 1.5% of its original "
                        "cost less depreciation, so enter that net book value as the assessed value.",
                        class_="hint block-hint"),
                ),
                t.fieldset(
                    t.legend("5. When is it paid?"),
                    t.div(
                        _field("Today's date", t.input(type="text", id="todaydate", readonly=True, tabindex="-1"),
                               "Fixed: today in the Philippines."),
                        _field("Tax year", _num("taxyear", step="1", minimum="1992", maximum="2100")),
                        class_="field-pair",
                    ),
                    _field("Target date of payment", t.input(type="date", id="paydate", name="paydate"),
                           "Starts as today. Change it to see what you would pay on another day."),
                    t.p("Which quarters of this tax year are already paid?", class_="field-title"),
                    t.div(*[_field("Q%d, due %s" % (i + 1, d), _quarter_select(i + 1))
                            for i, d in enumerate(["Mar 31", "Jun 30", "Sep 30", "Dec 31"])],
                          class_="quarter-grid"),
                    t.label(t.input(type="checkbox", id="prior-paid", name="prior-paid", checked=True), " ",
                            "Taxes of earlier years are fully paid, or listed in step 2", class_="choice prior-paid"),
                    t.label(t.input(type="checkbox", id="adv-next", name="adv-next"), " ",
                            "Also pay next year (", t.span("", id="adv-next-year"), ") in advance in this payment",
                            class_="choice prior-paid"),
                    _field("Discount for paying on time (%)", _num("disc", "10", maximum="20"),
                           "Set by your local ordinance, up to 20%.", row_id="disc-row", hidden=True),
                    t.p("Built-in provincial rates. Discount, worked out from the date: 10% if paid on or before the "
                        "installment deadlines, 15% if the whole year is paid on or before September 30 of the year before, "
                        "and 20% for two or more years ahead. The discount is for quarters paid now on or before their due "
                        "date, even when late quarters or earlier years are settled in the same payment, as on the treasurer's "
                        "order of payment, but not while an earlier year or quarter is left unpaid. Next year paid in "
                        "advance gets 10% (15% if paid by September 30).",
                        id="prov-disc", class_="hint block-hint"),
                    t.p("The year's tax is split into four equal quarters, due March 31, June 30, September 30 and "
                        "December 31. A quarter paid after its due date earns interest of 2% for each month or part of "
                        "a month, up to 36 months: with the built-in provincial rates, counted from January of the tax "
                        "year with the month of payment included, as on the treasurer's order of payment; with rates you "
                        "type in, after each quarter's own deadline. Mark the quarters already paid as \"Paid\"; every quarter "
                        "marked \"Unpaid\" is added to the amount to pay: a discount if paid on time, interest if late.", class_="hint block-hint"),
                ),
                id="rpt", class_="card rpt-form", novalidate=True, autocomplete="off",  # no restored choices from an earlier visit (Butch 2026-11-28)
            ),
            t.div(
                t.p("Assessed value ", t.b("—", id="out-av"), class_="rpt-av"),
                t.p("—", id="out-when", class_="rpt-av"),
                t.p("Amount to pay", class_="rpt-due-label"),
                t.p("—", id="out-due", class_="rpt-due"),
                t.p("", id="out-note", class_="rpt-av"),
                t.div(
                    t.table(
                        t.thead(t.tr(t.th(""), t.th("Basic RPT"), t.th("SEF"), t.th("Idle land", class_="idle-col", hidden=True), t.th("Total"))),
                        t.tbody(
                            t.tr(t.th("Tax for the unpaid quarters", scope="row"), t.td(id="t-basic"), t.td(id="t-sef"),
                                 t.td(id="t-idle", class_="idle-col", hidden=True), t.td(id="t-tax")),
                            t.tr(t.th("Discount or interest", scope="row", id="t-adj-label"), t.td(id="t-badj"), t.td(id="t-sadj"),
                                 t.td(id="t-iadj", class_="idle-col", hidden=True), t.td(id="t-adj")),
                            t.tr(t.th("To pay", scope="row"), t.td(id="t-bdue"), t.td(id="t-sdue"),
                                 t.td(id="t-idue", class_="idle-col", hidden=True), t.td(id="t-due"), class_="total"),
                        ),
                        class_="rpt-table",
                    ),
                    class_="table-scroll",
                ),
                t.h3("Quarter by quarter"),
                t.div(
                    t.table(
                        t.thead(t.tr(t.th("Quarter"), t.th("Status"), t.th("Tax"), t.th("+/−"), t.th("To pay"))),
                        t.tbody(id="q-body"),
                        class_="rpt-table quarters",
                    ),
                    class_="table-scroll",
                ),
                t.div(
                    t.h3("Computation"),
                    t.dl(
                        t.div(t.dt("Date of payment:"), t.dd(id="c-date")),
                        t.div(t.dt("Assessed value:"), t.dd(id="c-av")),
                        t.div(t.dt("Period covered:"), t.dd(id="c-period")),
                        t.div(t.dt("Tax rate:"), t.dd(id="c-rate")),
                        t.div(t.dt("Discount rate:"), t.dd(id="c-disc")),
                        t.div(t.dt("Penalty:"), t.dd(id="c-pen")),
                        class_="comp-head",
                    ),
                    t.div(
                        t.table(
                            t.thead(t.tr(t.th("Period covered"), t.th("Tax due", id="c-taxhead"), t.th("(Discount) / Penalty"),
                                         t.th("Total"))),
                            t.tbody(id="stmt-body"),
                            t.tfoot(id="stmt-foot"),
                            class_="rpt-table stmt comp",
                        ),
                        class_="table-scroll",
                    ),
                    t.p("Presentation of tax: the basic tax line by line; the SEF is worked the same way and shown as one "
                        "total. A discount is shown in parentheses.", class_="hint"),
                    id="stmt-out", hidden=True,
                ),
                t.h3("Who gets what"),
                t.div(
                    t.table(
                        t.thead(t.tr(t.th("Share"), t.th("Rate"), t.th("Amount"))),
                        t.tbody(id="share-body"),
                        t.tfoot(t.tr(t.th("Total", scope="row"), t.td(""), t.td(id="share-total"), class_="total")),
                        class_="rpt-table share",
                    ),
                    class_="table-scroll",
                ),
                class_="card rpt-result", aria_live="polite",
            ),
            # Butch's wording, from his Google Doc "aumahinay.dev Educational & Tax Disclaimers", part 1 (2026-11-20):
            # right under the calculator, in a callout box
            t.div(
                t.h3("Educational & Estimation Disclaimer"),
                t.p("The Real Property Tax (RPT) Calculator on aumahinay.dev is provided strictly for educational, informational, "
                    "and general estimation purposes only. While the computation logic reflects standard principles under the "
                    "Local Government Code of 1991 (Republic Act No. 7160) and the Real Property Valuation and Assessment Reform "
                    "Act (Republic Act No. 12001), actual tax liabilities vary based on your local government unit's (LGU) "
                    "prevailing Revenue Code, Schedule of Fair Market Values (SMV), assessment levels, Special Education Fund "
                    "(SEF) rates, idle land levies, prompt-payment discounts, and accrued delinquency penalties."),
                t.p("Output generated by this tool does not constitute an official tax assessment, billing statement, or legal "
                    "opinion. Always verify your exact real property tax dues directly with your local Municipal, City, or "
                    "Provincial Treasurer's Office and Assessor's Office before making any payment or financial decision."),
                class_="disclaimer rpt-disclaimer",
            ),
            tax_tools_bar(RPT_URL),
            *_explanations(),
            t.h2("How the tax is shared"),
            t.p("The basic real property tax, including any interest, is divided by law. In a municipality, the "
                "province gets 35%, the municipality 40% and the barangay where the property is 25%. In a city, the "
                "city gets 70% and the barangays 30%: half of that goes to the barangay where the property is, and the "
                "other half is shared equally by all the barangays of the city. In a Metro Manila municipality, the Metro Manila Development "
                "Authority gets 35%, the municipality 35% and the barangays 30%, split the same way (Sec. 271)."),
            t.p("The Special Education Fund tax goes to the local school boards. In a province, it is split equally "
                "between the provincial and municipal school boards; in a city, the city school board keeps all of it, "
                "and in a Metro Manila municipality the municipal school board does (Sec. 272)."),
            t.p("The idle land tax goes to the general fund of the province, for land in a municipality, or of the city. "
                "In a Metro Manila municipality, it is shared equally by the Metro Manila Development Authority and the municipality (Sec. 273)."),
            counter_box([
                "Many taxpayers who come to our counter do not know that they can get a discount for paying early. "
                "If you can pay the whole year, or each quarter, on or before the deadline, ask your treasurer's "
                "office how much the discount is in your local government.",
                "Some taxpayers also forget to bring their previous official receipt or the documents of the property, "
                "and that can slow down the transaction. And if you are paying for a property that is not your own, "
                "our office asks for a special power of attorney (SPA) from the owner, because of data privacy. Bring "
                "your last official receipt, the tax declaration details and, if needed, the SPA."]),
            t.h2("Good to know"),
            t.ul(
                t.li(t.b("Older unpaid taxes first. "), "Payments are applied first to unpaid taxes, interest and penalties of "
                     "earlier years, and only then to the current year (Sec. 250). If you owe more than one year, add the "
                     "earlier years in step 2 to see them all in one statement, oldest first."),
                t.li(t.b("Idle land. "), "A province, a city or a Metro Manila municipality may add a tax of up to 5% of "
                     "the assessed value on idle land (Sec. 236); the built-in provincial rates use 3%. It is charged only after "
                     "the assessor lists the land as idle. Late payment earns the same interest, but the discount for "
                     "prompt payment covers only the basic tax and the SEF (Sec. 251)."),
                t.li(t.b("Renewable energy. "), "Realty taxes on the equipment, machinery and civil works of a renewable "
                     "energy developer registered with the Department of Energy may not exceed 1.5% of their original cost less "
                     "depreciation (RA 9513, Sec. 15(c)). The built-in provincial rates split this into 1% basic tax and 0.5% SEF."),
                t.li(t.b("New property values. "), "Under the Real Property Valuation and Assessment Reform Act (RA 12001, 2024), "
                     "the increase in each real property tax in the first year of a new schedule of market values is capped at 6% "
                     "(Sec. 29). Tick the box in step 3 to apply it. A local government may also cap later years by ordinance."),
                t.li(t.b("Phase-in after a general revision. "), "Some local governments raise new assessed values in steps "
                     "over two or three years by ordinance. Use the assessed value on each year's tax declaration."),
                t.li(t.b("Not included. "), "Special levies for public works (Sec. 240) and fees are not covered here."),
                class_="plain-list rpt-notes",
            ),
            *_faq(),
            _read_more(),
            t.p("Sources: ", t.a("Local Government Code of 1991 (RA 7160)", href=law, rel="noopener"), ", Secs. 218, 233, 235, "
                "236, 250, 251, 255, 257, 271, 272 and 273; ",
                t.a("RA 12001", href="https://lawphil.net/statutes/repacts/ra2024/ra_12001_2024.html", rel="noopener"),
                ", Secs. 29 and 30; RA 9513, Sec. 15(c); PD 464 (Real Property Tax Code of 1974), Sec. 66, for years before 1992; built-in provincial rates from a provincial Revised Revenue Code of 2022, "
                "Secs. 25, 39, 40, 41, 43, 44, 45, 47 and 52; discount, rounding and amnesty checked against an official "
                "receipt (AF 56) and a tax clearance from the Provincial Treasurer's Office; interest, discount and "
                "phase-in checked against a municipal treasurer's notice of delinquency. Last checked " + RPT_CHECKED + ".", class_="muted note sources-line"),
            t.p("Figures are worked out in your browser and nothing you type is sent or saved.", class_="muted note"),
            t.script(Raw(RPT_SCRIPT)),
        ],
    }
