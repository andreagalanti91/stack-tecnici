
/* F.L.M Tech: selettore, confronto, modulo con la macchina già scelta */
(function () {
  'use strict';
  var d = document, en = d.documentElement.lang === 'en', q = new URLSearchParams(location.search), f = d.getElementById('trova-form');
  function n(v) { return parseFloat(String(v).replace(',', '.')) || 0; }
  function mm(v) { return v.toLocaleString(en ? 'en-GB' : 'it-IT') + ' mm'; }

  if (f) (function () {
    var M = JSON.parse(d.getElementById('dati').textContent), lista = d.querySelector('.esiti'), voci = {}, conta = d.querySelector('.contati');
    [].forEach.call(lista.children, function (li) { voci[li.dataset.m] = li; });
    ['x', 'y', 'z', 'kg'].forEach(function (k) { if (q.get(k)) f.elements[k].value = n(q.get(k)); });

    /* Il pezzo si può girare sul piano: si prova anche con X e Y scambiati */
    function prova(m, p, assi) {
      for (var i = 0; i < m.appoggi.length; i++) {
        var a = m.appoggi[i]; if (a.assi.indexOf(assi) < 0) continue;
        for (var g = 0; g < 2; g++) {
          var x = g ? p.y : p.x, y = g ? p.x : p.y;
          if (x > a.x || y > a.y || p.z > a.z) continue;
          var area = x * y / 1e6;
          if (p.kg && a.kg && p.kg > a.kg) continue;
          if (p.kg && a.kgm2 && area && p.kg / area > a.kgm2) continue;
          var corsa = m.x.filter(function (c) { return c >= x; })[0] || m.x[m.x.length - 1];
          return { a: a, corsa: corsa, peso: !!p.kg && !a.kg && !a.kgm2 };
        }
      }
      return null;
    }
    function agg() {
      var p = { x: n(f.elements.x.value), y: n(f.elements.y.value), z: n(f.elements.z.value), kg: n(f.elements.kg.value) }, assi = +f.elements.assi.value, ok = [], vuoto = !p.x && !p.y && !p.z && !p.kg;
      M.forEach(function (m) { var r = prova(m, p, assi), li = voci[m.id]; li.hidden = !r; if (r) { ok.push({ m: m, r: r }); } });
      if (!vuoto) ok.sort(function (a, b) { return a.r.corsa - b.r.corsa || a.m.y - b.m.y; });
      ok.forEach(function (o) {
        var li = voci[o.m.id]; lista.appendChild(li);
        var t = (en ? 'On the ' : 'Su ') + o.r.a.n + (o.m.x.length > 1 ? (en ? ', version with X travel of ' : ', versione con corsa X di ') + mm(o.r.corsa) : '') + '.';
        if (o.r.a.kgm2) t += (en ? ' Table load up to ' : ' Portata fino a ') + o.r.a.kgm2 + ' kg/m².'; else if (o.r.a.kg) t += (en ? ' Up to ' : ' Fino a ') + o.r.a.kg + ' kg.';
        if (o.r.peso) t += en ? ' Weight to be checked with our technical office.' : ' Peso da verificare con l’ufficio tecnico.';
        li.querySelector('.perche').textContent = vuoto ? '' : t;
      });
      conta.textContent = vuoto ? (en ? 'Enter your part size to narrow the range.' : 'Inserisci le misure del pezzo per restringere la gamma.')
        : ok.length ? (en ? ok.length + (ok.length === 1 ? ' machine fits' : ' machines fit') + ' this part.' : ok.length + (ok.length === 1 ? ' macchina adatta' : ' macchine adatte') + ' a questo pezzo.')
        : (en ? 'No standard machine fits. Write to us: longer travels and special builds are designed case by case.' : 'Nessuna macchina standard è adatta. Scrivici: extracorse e allestimenti speciali si studiano caso per caso.');
      var a = d.getElementById('trova-chiedi'), u = new URLSearchParams(); ['x', 'y', 'z', 'kg'].forEach(function (k) { if (p[k]) u.set(k, p[k]); }); u.set('assi', assi);
      a.href = a.href.split('?')[0].split('#')[0] + '?' + u + '#richiesta';
    }
    f.addEventListener('input', agg); f.addEventListener('submit', function (e) { e.preventDefault(); }); agg();
  })();

  var tab = d.querySelector('.confronto');
  if (tab) (function () {
    var corpo = tab.tBodies[0], solo = d.getElementById('solo'), tutte = d.getElementById('tutte'), limitata = false;
    [].forEach.call(tab.querySelectorAll('thead button'), function (b) {
      b.addEventListener('click', function () {
        var th = b.parentNode, i = th.cellIndex, giu = th.getAttribute('aria-sort') !== 'descending';
        [].forEach.call(tab.tHead.rows[0].cells, function (c) { c.removeAttribute('aria-sort'); });
        th.setAttribute('aria-sort', giu ? 'descending' : 'ascending');
        [].slice.call(corpo.rows).sort(function (a, c) { var u = +a.cells[i].dataset.v, v = +c.cells[i].dataset.v; if (!u || !v) return !u - !v; return giu ? v - u : u - v; }).forEach(function (r) { corpo.appendChild(r); });
      });
    });
    function agg() {
      var s = 0; [].forEach.call(corpo.rows, function (r) { var c = r.querySelector('input').checked; r.classList.toggle('scelta', c); s += c; });
      if (!s) limitata = false;
      [].forEach.call(corpo.rows, function (r) { r.hidden = limitata && !r.querySelector('input').checked; });
      solo.disabled = s < 2; solo.hidden = limitata; tutte.hidden = !limitata;
    }
    corpo.addEventListener('change', agg);
    solo.addEventListener('click', function () { limitata = true; agg(); tutte.focus(); });
    tutte.addEventListener('click', function () { limitata = false; agg(); solo.focus(); }); agg();
  })();

  var mac = d.getElementById('macchina'), area = d.getElementById('messaggio');
  if (mac && q.get('m')) mac.value = q.get('m');
  if (mac && !mac.value) mac.selectedIndex = 0;
  if (area && (q.get('x') || q.get('y') || q.get('z'))) {
    var u = ['x', 'y', 'z'].map(function (k) { return q.get(k) ? n(q.get(k)) : '?'; }).join(' × ');
    area.value = (en ? 'Largest part: ' : 'Pezzo più grande: ') + u + ' mm' + (q.get('kg') ? ', ' + n(q.get('kg')) + ' kg' : '') + (q.get('assi') ? (en ? '. Axes: ' : '. Assi: ') + n(q.get('assi')) : '') + '.\n';
  }
  var rep = d.getElementById('reparto'); if (rep && q.get('r')) { var o = rep.querySelector('option[value="' + CSS.escape(q.get('r')) + '"]'); if (o) o.selected = true; }
})();
