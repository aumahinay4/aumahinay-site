"""Small live calculators shown inside the property tax lessons (Butch 2026-12-03: "show the calculator itself").

Each one does only what that lesson's Python code does, with the same rules and the same rounding, so a reader
can type their own numbers and compare with the script's output. Money is worked out in whole centavos
(integers) so JavaScript's floating-point numbers cannot add or lose a centavo.

A lesson uses one with ("live", "<name>") in its body. The link at the bottom opens the full RPT Calculator.
"""

# Land classes and levels: the same LAND_LEVELS as tutorials/11-property-tax-one-year/property_tax.py
LEVELS_JS = '{"Residential": 5, "Agricultural": 15, "Commercial": 17, "Industrial": 30}'

COMMON_JS = r"""
  var cents = function (v) {  // "1,250,000.50" -> 125000050 centavos, or null
    var s = String(v).replace(/[,\s₱]/g, '');
    if (!/^\d+(\.\d{0,2})?$/.test(s)) return null;
    var p = s.split('.'); return parseInt(p[0], 10) * 100 + parseInt(((p[1] || '') + '00').slice(0, 2), 10);
  };
  var peso = function (c) {
    return '₱' + (c / 100).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  };
  var onePercent = function (c) { return Math.floor((c + 50) / 100); };  // 1%, rounded half up to the centavo
"""

LIVE = {
    # Lesson 11: market value x level = assessed value; 1% basic + 1% SEF
    "one-year": {
        "form": """
<div class="field"><label>Market value (₱)<input type="text" inputmode="decimal" id="lv-mv" value="480000" autocomplete="off"></label></div>
<div class="field"><label>Class of land<select id="lv-class"></select></label></div>
""",
        "table": '<table class="rpt-table"><tbody id="lv-out"></tbody></table>',
        "script": r"""
(function () {
  var LEVELS = __LEVELS__;
__COMMON__
  var $ = function (id) { return document.getElementById(id); };
  Object.keys(LEVELS).forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = k + ' (' + LEVELS[k] + '%)'; $('lv-class').appendChild(o); });
  function calc() {
    var mv = cents($('lv-mv').value), out = $('lv-out');
    out.innerHTML = '';
    var rows = mv === null ? [['Type a market value, such as 480000', '']] : (function () {
      var av = Math.floor((mv * LEVELS[$('lv-class').value] + 50) / 100);  // x level%, half up
      var basic = onePercent(av), sef = onePercent(av);
      return [['Assessed value', peso(av)], ['Basic tax (1%)', peso(basic)], ['SEF tax (1%)', peso(sef)], ['Total for the year', peso(basic + sef)]];
    })();
    rows.forEach(function (r, i) {
      var tr = document.createElement('tr'); if (i === 3) tr.className = 'total';
      var th = document.createElement('th'); th.scope = 'row'; th.textContent = r[0];
      var td = document.createElement('td'); td.textContent = r[1];
      tr.appendChild(th); tr.appendChild(td); out.appendChild(tr);
    });
  }
  $('lv-mv').addEventListener('input', calc); $('lv-class').addEventListener('change', calc); calc();
})();
""",
    },
    # Lesson 12: split each fund into four quarters (Q1-Q3 cut down, Q4 the rest); late if paid after the due date
    "quarters": {
        "form": """
<div class="field-pair">
<div class="field"><label>Assessed value (₱)<input type="text" inputmode="decimal" id="lv-av" value="393813.50" autocomplete="off"></label></div>
<div class="field"><label>Tax year<input type="number" id="lv-year" value="2027" min="1992" max="2100" step="1"></label></div>
<div class="field"><label>Paid on<input type="date" id="lv-paid" value="2027-08-10"></label></div>
</div>
""",
        "table": '<table class="rpt-table"><thead><tr><th scope="col">Qtr</th><th scope="col">Due</th>'
                 '<th scope="col">Basic (₱)</th><th scope="col">SEF (₱)</th><th scope="col">Status</th></tr></thead><tbody id="lv-out"></tbody></table>',
        "script": r"""
(function () {
__COMMON__
  var $ = function (id) { return document.getElementById(id); };
  var DUE = [[3, 31], [6, 30], [9, 30], [12, 31]];
  var MONTHS = ['Mar', 'Jun', 'Sep', 'Dec'];
  var amount = function (c) { return (c / 100).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var split = function (c) { var q = Math.floor(c / 4); return [q, q, q, c - 3 * q]; };
  function calc() {
    var av = cents($('lv-av').value), year = parseInt($('lv-year').value, 10), paid = $('lv-paid').value, out = $('lv-out');
    out.innerHTML = '';
    var add = function (cells, cls) {
      var tr = document.createElement('tr'); if (cls) tr.className = cls;
      cells.forEach(function (c, i) { var el = document.createElement(i ? 'td' : 'th'); if (!i) el.scope = 'row'; el.textContent = c; tr.appendChild(el); });
      out.appendChild(tr);
    };
    if (av === null || !(year >= 1992 && year <= 2100) || !/^\d{4}-\d{2}-\d{2}$/.test(paid)) { add(['Type an assessed value, a year and a date', '', '', '', '']); return; }
    var basic = onePercent(av), sef = onePercent(av), b = split(basic), s = split(sef);
    DUE.forEach(function (d, k) {
      var due = year + '-' + ('0' + d[0]).slice(-2) + '-' + d[1];  // ISO dates compare correctly as text
      add(['Q' + (k + 1), MONTHS[k] + ' ' + d[1], amount(b[k]), amount(s[k]), paid > due ? 'late' : 'on time']);
    });
    add(['Year', '', amount(basic), amount(sef), ''], 'total');
  }
  ['lv-av', 'lv-year', 'lv-paid'].forEach(function (id) { $(id).addEventListener('input', calc); });
  calc();
})();
""",
    },
    # Lesson 13: late quarters + 2% x month of payment (rounded); on-time quarters - 10% (cut down)
    "this-year": {
        "form": """
<div class="field-pair">
<div class="field"><label>Assessed value (₱)<input type="text" inputmode="decimal" id="lv-av" value="393813.50" autocomplete="off"></label></div>
<div class="field"><label>Tax year<input type="number" id="lv-year" value="2027" min="1992" max="2100" step="1"></label></div>
<div class="field"><label>Paid on<input type="date" id="lv-paid" value="2027-08-10"></label></div>
</div>
""",
        "table": '<table class="rpt-table"><thead><tr><th scope="col"></th><th scope="col">Basic</th><th scope="col">SEF</th>'
                 '<th scope="col">Total</th></tr></thead><tbody id="lv-out"></tbody></table>'
                 '<p class="live-note" id="lv-note"></p>',
        "script": r"""
(function () {
__COMMON__
  var $ = function (id) { return document.getElementById(id); };
  var DUE = [[3, 31], [6, 30], [9, 30], [12, 31]];
  var amount = function (c) { return (c / 100).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var split = function (c) { var q = Math.floor(c / 4); return [q, q, q, c - 3 * q]; };
  function calc() {
    var av = cents($('lv-av').value), year = parseInt($('lv-year').value, 10), paid = $('lv-paid').value, out = $('lv-out');
    out.innerHTML = ''; $('lv-note').textContent = '';
    var add = function (cells, cls) {
      var tr = document.createElement('tr'); if (cls) tr.className = cls;
      cells.forEach(function (c, i) { var el = document.createElement(i ? 'td' : 'th'); if (!i) el.scope = 'row'; el.textContent = c; tr.appendChild(el); });
      out.appendChild(tr);
    };
    if (av === null || !(year >= 1992 && year <= 2100) || !/^\d{4}-\d{2}-\d{2}$/.test(paid)) { add(['Type an assessed value, a year and a date', '', '', '']); return; }
    if (+paid.slice(0, 4) !== year) { add(['Pick a payment date in ' + year + ', the tax year', '', '', '']); return; }
    var rate = 2 * +paid.slice(5, 7), cols = [];
    [onePercent(av), onePercent(av)].forEach(function (yearly) {  // basic, then SEF
      var parts = split(yearly), late = 0, on = 0;
      DUE.forEach(function (d, k) {
        var due = year + '-' + ('0' + d[0]).slice(-2) + '-' + d[1];
        if (paid > due) late += parts[k]; else on += parts[k];
      });
      var interest = late ? Math.floor((late * rate + 50) / 100) : 0;   // rounded half up
      var discount = Math.floor(on * 10 / 100);                           // cut down
      cols.push([late, interest, on, discount, late + interest + on - discount]);
    });
    var labels = ['Late quarters', 'Interest (' + (cols[0][0] ? rate : 0) + '%)', 'On-time quarters', 'Discount (10%)', 'To pay'];
    labels.forEach(function (lab, r) {
      var b_ = cols[0][r], s_ = cols[1][r], sign = r === 3 && b_ ? '−' : '';
      add([lab, sign + amount(b_), sign + amount(s_), r === 4 ? peso(b_ + s_) : sign + amount(b_ + s_)], r === 4 ? 'total' : '');
    });
    $('lv-note').textContent = cols[0][0] ? 'Paid in month ' + rate / 2 + ', so each late quarter carries ' + rate / 2 + ' x 2% = ' + rate + '%.'
                                          : 'Every quarter is paid on time, so the whole year gets the 10% discount.';
  }
  ['lv-av', 'lv-year', 'lv-paid'].forEach(function (id) { $(id).addEventListener('input', calc); });
  calc();
})();
""",
    },
}


def live_parts(name):
    """The form HTML, the result table HTML and the script for one live calculator."""
    w = LIVE[name]
    script = w["script"].replace("__LEVELS__", LEVELS_JS).replace("__COMMON__", COMMON_JS)
    return w["form"], w["table"], script
