
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, q = new URLSearchParams(location.search);
  function n1(v) { return v.toLocaleString('it-IT', { minimumFractionDigits: 1, maximumFractionDigits: 1 }); }

  /* Sezione in scala: distanza tra la chioma e il conduttore (1 metro = 16 unità) */
  var sc = $('.scala');
  if (sc) {
    var M = 16, SU = 440, FX = 330, dis = $('svg', sc), D = JSON.parse(sc.dataset.tensioni);
    var att = function (s, o) { var e = $(s, dis); Object.keys(o).forEach(function (k) { e.setAttribute(k, o[k]); }); return e; };
    var disegna = function () {
      var t = D[$('[name=tensione]:checked', sc).value], h = +$('#s-alt').value, d = +$('#s-dis').value;
      var y = SU - t[1] * M, x = FX + d * M, ry = h * 0.36 * M, rx = h * 0.23 * M, cy = SU - h * M + ry;
      var best = [1e9, 0, 0];
      for (var a = 0; a < 360; a += 1) { var px = x + rx * Math.cos(a * Math.PI / 180), py = cy + ry * Math.sin(a * Math.PI / 180), g = Math.hypot(px - FX, py - y); if (g < best[0]) best = [g, px, py]; }
      var dentro = Math.pow((FX - x) / rx, 2) + Math.pow((y - cy) / ry, 2) <= 1, dist = dentro ? 0 : best[0] / M, no = dist < t[0];
      att('.fascia-r', { cx: FX, cy: y, r: t[0] * M }); att('.filo', { cx: FX, cy: y });
      att('#palo', { d: 'M250 ' + SU + 'V' + (y - 14) + 'M' + (250 - 70) + ' ' + (y - 14) + 'H' + FX + 'V' + y });
      $('#traliccio', dis).style.display = t[1] > 12 ? '' : 'none';
      att('#traliccio', { d: 'M222 ' + SU + 'L250 ' + (y - 40) + 'L278 ' + SU + 'M' + [0.2, 0.4, 0.6, 0.8].map(function (f) { var w = 28 * (1 - f), yy = SU - (SU - y + 40) * f; return (250 - w) + ' ' + yy + 'H' + (250 + w); }).join('M') });
      att('.chioma', { cx: x, cy: cy, rx: rx, ry: ry }); att('.tronco', { x: x - Math.max(3, h * 0.28), y: cy + ry * 0.7, width: Math.max(6, h * 0.56), height: Math.max(0, SU - cy - ry * 0.7) });
      att('.quota', { x1: FX, y1: y, x2: best[1], y2: best[2] }).style.display = dentro ? 'none' : '';
      var tx = $('#t-dist', dis); tx.textContent = dentro ? 'contatto' : n1(dist) + ' m'; tx.setAttribute('x', (FX + best[1]) / 2 + 6); tx.setAttribute('y', (y + best[2]) / 2 - 12);
      $('#t-min', dis).textContent = 'minimo ' + n1(t[0]) + ' m'; $('#t-min', dis).setAttribute('y', y - t[0] * M - 12);
      sc.classList.toggle('troppo', no);
      $('#o-alt').textContent = h + ' m'; $('#o-dis').textContent = d + ' m';
      var v = $('.verd', sc); v.classList.toggle('no', no);
      $('b', v).textContent = dentro ? 'La chioma tocca la linea' : no ? 'Dentro la distanza minima' : 'Oltre la distanza minima';
      $('span', v).textContent = (dentro ? 'La pianta è a contatto con il conduttore. ' : 'La chioma dista ' + n1(dist) + ' metri, il limite è ' + n1(t[0]) + '. ') + (no ? 'Servono procedure specifiche e personale qualificato, oppure la linea fuori tensione.' : 'Si può programmare il taglio prima che la pianta cresca.');
    };
    sc.addEventListener('input', disegna); disegna();
  }

  /* Commesse: regione, lavoro, solo in corso */
  var co = $('#commesse');
  if (co) {
    var righe = $$('tbody tr', co), sr = $('#f-reg'), st = $('#f-tipo'), so = $('#f-ora'), anno = new Date().getFullYear(), tutte = $('#f-tutte'), LIM = 20, aperto = false;
    var filtra = function () {
      var n = 0; righe.forEach(function (r) { var ok = (!sr.value || r.dataset.r.split(' ').indexOf(sr.value) > -1) && (!st.value || r.dataset.t === st.value) && (!so.checked || +r.dataset.f >= anno); if (ok) n++; r.hidden = !ok || (!aperto && n > LIM); });
      tutte.hidden = aperto || n <= LIM; tutte.textContent = 'Mostra tutte le ' + n + ' commesse';
      $('#f-n').textContent = n === 1 ? '1 commessa' : n + ' commesse';
      $$('.italia path').forEach(function (p) { p.classList.toggle('sel', p.dataset.r === sr.value); });
    };
    [sr, st, so].forEach(function (e) { e.addEventListener('change', filtra); });
    $$('.italia path.c').forEach(function (p) { p.addEventListener('click', function () { sr.value = sr.value === p.dataset.r ? '' : p.dataset.r; filtra(); }); });
    tutte.addEventListener('click', function () { aperto = true; filtra(); righe.filter(function (r) { return !r.hidden; })[LIM].setAttribute('tabindex', '-1'); righe.filter(function (r) { return !r.hidden; })[LIM].focus(); });
    $('#f-via').addEventListener('click', function () { sr.value = st.value = ''; so.checked = false; filtra(); });
    if (q.get('regione')) sr.value = q.get('regione'); filtra();
  }

  /* Certificati: scaduto o valido, alla data di oggi */
  $$('[data-scade]').forEach(function (s) { if (new Date(s.dataset.scade) < new Date()) { s.classList.remove('stato'); s.textContent = 'In rinnovo'; } });

  /* Fascicolo per le gare */
  var tu = $('#tutti'); if (tu) tu.addEventListener('click', function () { var i = $$('.fasc input'), v = i.some(function (x) { return !x.checked; }); i.forEach(function (x) { x.checked = v; }); tu.textContent = v ? 'Togli la selezione' : 'Seleziona tutti'; });

  var mo = q.get('motivo'); if (mo) $$('form input[data-motivo]').forEach(function (i) { if (i.dataset.motivo === mo) i.checked = true; });
})();
