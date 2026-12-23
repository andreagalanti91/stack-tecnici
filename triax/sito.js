/* Triax: dal diametro del ferro alla macchina giusta */
(function () {
  'use strict';
  var root = document.querySelector('[data-scelta]'); if (!root) return;
  var M = JSON.parse(root.querySelector('[data-macchine]').textContent);
  var $ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var s = { op: 'taglio', acc: 1, d: 32 }, bar = root.querySelector('[data-barra]'), range = root.querySelector('[data-diam]');
  var out = root.querySelector('[data-esito]'), pic = root.querySelector('[data-foto]'), big = root.querySelector('[data-num]'), last = '';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function best(kind) { return M.filter(function (m) { return m.t === kind && Math.min.apply(null, m.v.map(function (r) { return r[s.acc]; })) >= s.d; })[0]; }
  function verbo(m) {
    return m.v.length > 1 ? 'taglia fino a ' + m.v[0][s.acc] + ' mm e piega fino a ' + m.v[1][s.acc] + ' mm'
      : (m.t === 'piega' ? 'piega fino a ' : 'taglia fino a ') + m.v[0][s.acc] + ' mm';
  }
  function draw() {
    var kinds = { taglio: ['mecc', 'idr'], piega: ['piega'], tutto: ['comb'] }[s.op];
    var max = Math.max.apply(null, M.filter(function (m) { return kinds.indexOf(m.t) > -1; }).map(function (m) { return Math.min.apply(null, m.v.map(function (r) { return r[s.acc]; })); }));
    range.max = max; if (s.d > max) s.d = max;
    range.value = s.d; range.setAttribute('aria-valuetext', s.d + ' millimetri');
    range.style.setProperty('--p', (s.d - 6) / (max - 6) * 100 + '%');
    big.textContent = s.d; bar.style.setProperty('--d', s.d);
    root.querySelector('[data-max]').textContent = 'fino a ' + max;
    var found = kinds.map(best).filter(Boolean);
    out.innerHTML = found.map(function (m) {
      return '<div class="m"><h2>' + m.n + '</h2><p>' + m.k + ', ' + verbo(m) + '.</p><p class="d">' + m.hp + ' HP, ' + m.kg + ' kg</p><a href="#contatti" data-oggetto="Vorrei un preventivo per la ' + m.n + '. Devo lavorare ferro da ' + s.d + ' mm, acciaio ' + ['R55', 'R65', 'R85'][s.acc] + '.">Chiedete il prezzo</a></div>';
    }).join('');
    var f = found[0].f;
    if (f !== last) {
      last = f;
      pic.src = 'img/' + f + '.webp'; pic.alt = found[0].k + ' Triax';
      if (!reduce && pic.animate) pic.animate([{ opacity: 0, transform: 'translateX(26px)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.2,.8,.2,1)' });
    }
    $('[data-op]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.op === s.op); });
    $('[data-acc]').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.acc === s.acc); });
  }
  $('[data-op]').forEach(function (b) { b.addEventListener('click', function () { s.op = b.dataset.op; draw(); }); });
  $('[data-acc]').forEach(function (b) { b.addEventListener('click', function () { s.acc = +b.dataset.acc; draw(); }); });
  range.addEventListener('input', function () { s.d = +range.value; draw(); });
  $('[hidden]').forEach(function (e) { if (e.dataset.js !== undefined) e.hidden = false; });
  last = 'cesoia-meccanica'; draw();
})();
