/* Frameco: disegno delle aste, linea di lavorazione, scheda finitura, calcolo dei metri. */
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, t = SITO.t, calmo = SITO.calmo;

  /* ---- Rumore ripetibile: la venatura si chiude su se stessa, così la linea può scorrere senza salti */
  function caso(n) { n = Math.imul(n ^ (n >>> 15), 0x2c1b3c6d); n = Math.imul(n ^ (n >>> 12), 0x297a2d39); return ((n ^ (n >>> 15)) >>> 0) / 4294967295; }
  function rumore(x, y, per, seme) {
    var a = Math.floor(x), b = Math.floor(y), u = x - a, v = y - b, h = function (i, j) { return caso(((i % per) + per) % per + j * 757 + seme * 9176); };
    u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v);
    return (h(a, b) * (1 - u) + h(a + 1, b) * u) * (1 - v) + (h(a, b + 1) * (1 - u) + h(a + 1, b + 1) * u) * v;
  }

  /* Sagome: altezza dell'asta da bordo esterno (0) a luce del quadro (1). Il filo è la fascia interna */
  var SAGOME = {
    bombata: function (y) { return y < .74 ? .3 + .7 * Math.sqrt(Math.max(0, 1 - Math.pow((y - .36) / .42, 2))) : y < .77 ? .34 : .52 - (y - .77) * .7; },
    gola: function (y) { return y < .1 ? 1 : y < .8 ? .38 + .6 * Math.pow((.8 - y) / .7, 2.2) : y < .84 ? .3 : .5; },
    piatta: function (y) { return y < .05 ? .72 + y * 5 : y > .95 ? .72 + (1 - y) * 5 : .97; },
    cassetta: function (y) { return y < .16 ? .98 : y < .2 ? .98 - (y - .16) * 11 : y < .72 ? .54 : y < .78 ? .54 + (y - .72) * 5 : .84; }
  };
  var FILO = { bombata: .77, gola: .84, piatta: 2, cassetta: .78 };

  /* o: sagoma, base, sotto (colore che riaffiora), filo (colore) o null, vena, spazzola, lucido, metallo, seme */
  function disegna(w, h, o) {
    var c = document.createElement('canvas'); c.width = w; c.height = h; var g = c.getContext('2d'), im = g.createImageData(w, h), p = im.data, f = SAGOME[o.sagoma], per = 24;
    for (var y = 0; y < h; y++) {
      var v = y / h, d = (f(Math.min(1, v + .012)) - f(Math.max(0, v - .012))) / .024, lx = -d * .34, n = 1 / Math.sqrt(1 + lx * lx), luce = .62 + .42 * n - lx * n * .46;
      var sp = Math.pow(Math.max(0, (-lx * .58 + .81) * n), o.metallo ? 14 : 42) * (o.lucido || 0), prof = f(v), inFilo = o.filo && v > FILO[o.sagoma];
      if (v < .03) luce *= .82; if (v > .97) luce *= .6;
      for (var x = 0; x < w; x++) {
        var X = x / w * per, fine = rumore(X * 2, y * .55, per * 2, o.seme), lungo = rumore(X * .5, y * .085, per / 2, o.seme + 3), poro = rumore(X * 1.5, y * 1.15, per * 1.5, o.seme + 7), filo = rumore(X * 4, y * 1.3, per * 4, o.seme + 11);
        var B = inFilo ? o.filo : o.base, k = 1 + ((lungo - .5) * .34 + (fine - .5) * .22) * o.vena, s = 0;
        if (o.spazzola && !inFilo) { s = Math.max(0, poro * .62 + filo * .22 + lungo * .3 + (1 - prof) * .1 - .68) * 4.5 * o.spazzola; if (s > .9) s = .9; }
        if (inFilo && o.sotto) s = Math.max(0, filo - .78) * 2;
        var lu = luce * k + (o.metallo ? (rumore(X * 1.5, y * .3, per * 1.5 | 0, o.seme + 5) - .5) * .16 : 0), i = (y * w + x) * 4;
        for (var q = 0; q < 3; q++) p[i + q] = Math.min(255, (B[q] * (1 - s) + (o.sotto || B)[q] * s) * lu + 255 * sp * (o.metallo ? .5 : .8));
        p[i + 3] = 255;
      }
    }
    g.putImageData(im, 0, 0); return c;
  }
  var esa = function (s) { return [1, 3, 5].map(function (i) { return parseInt(s.substr(i, 2), 16); }); };
  function opzioni(o) { var r = {}; for (var k in o) r[k] = o[k]; ['base', 'sotto', 'filo'].forEach(function (k) { if (typeof r[k] === 'string') r[k] = r[k] ? esa(r[k]) : null; }); r.seme = r.seme || 1; r.vena = r.vena == null ? .6 : r.vena; return r; }

  /* Aste ferme: <canvas class="asta" data-o='{…}'>, disegnate quando si avvicinano allo schermo */
  function asta(c) { var w = Math.min(1400, Math.round(c.clientWidth * Math.min(1.5, devicePixelRatio || 1))), h = Math.round(w * c.clientHeight / Math.max(1, c.clientWidth)); if (w < 10) return; c.width = w; c.height = h; c.getContext('2d').drawImage(disegna(w, h, opzioni(JSON.parse(c.dataset.o))), 0, 0); }
  if ('IntersectionObserver' in window) { var oss = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { oss.unobserve(e.target); asta(e.target); } }); }, { rootMargin: '300px' }); $$('.asta').forEach(function (c) { oss.observe(c); }); } else $$('.asta').forEach(asta);

  /* ---- La linea: l'asta scorre e cambia aspetto a ogni stazione */
  var lin = $('.linea canvas');
  if (lin) {
    var L = JSON.parse(lin.dataset.fasi).map(opzioni), H = 190, W = 1200, tx = null, g = lin.getContext('2d'), dentro = false, prima = 0, off = 0, raf = 0;
    var misura = function () { var r = Math.min(1.5, devicePixelRatio || 1); lin.width = Math.round(lin.clientWidth * r); lin.height = Math.round(lin.clientHeight * r); };
    var quadro = function () {
      var w = lin.width, h = lin.height, n = L.length, tw = W * h / H, x0 = off % tw; g.clearRect(0, 0, w, h);
      for (var i = 0; i < n; i++) { var a = Math.round(w * i / n), b = Math.round(w * (i + 1) / n); g.save(); g.beginPath(); g.rect(a, 0, b - a, h); g.clip(); for (var x = x0 - tw; x < b; x += tw) if (x + tw > a) g.drawImage(tx[i], x, 0, tw + 1, h); g.restore(); }
    };
    var passo = function (ts) { raf = 0; if (!dentro) return; if (prima) off += Math.min(60, ts - prima) * .055 * lin.width / lin.clientWidth; prima = ts; quadro(); raf = requestAnimationFrame(passo); };
    var avvia = function () { if (!tx) { misura(); tx = L.map(function (o) { return disegna(W, H, o); }); quadro(); } if (!calmo && !raf) { prima = 0; raf = requestAnimationFrame(passo); } };
    new IntersectionObserver(function (es) { dentro = es[es.length - 1].isIntersecting; if (dentro) avvia(); }, { rootMargin: '200px' }).observe(lin);
    addEventListener('resize', function () { if (tx) { misura(); quadro(); } });
  }

  /* ---- Scheda finitura */
  var st = $('#studio');
  if (st) {
    var tela = $('#studio-asta'), taglio = $('#studio-taglio path'), attesa, F = JSON.parse(st.dataset.fin);
    var valori = function () { var o = {}; ['sagoma', 'finitura', 'effetto', 'filo'].forEach(function (k) { var c = $('input[name="' + k + '"]:checked', st); o[k] = c.value; o[k + 'N'] = c.dataset.n; }); return o; };
    var EFF = { liscia: {}, spazzolata: { spazzola: 1 }, lucida: { lucido: 1, vena: .15 }, vena: { vena: 1.5 } };
    var ridisegna = function () {
      var v = valori(), b = F[v.finitura], o = { sagoma: v.sagoma, base: b.c, sotto: b.s, vena: b.v, metallo: b.m, lucido: b.m ? .55 : .12, filo: { no: '', oro: '#c39a4a', argento: '#c3c5c6', nero: '#1c1a19' }[v.filo], seme: 4 }, x = EFF[v.effetto];
      for (var k in x) o[k] = x[k];
      if (v.sagoma === 'piatta') o.filo = '';
      tela.dataset.o = JSON.stringify(o); asta(tela);
      var f = SAGOME[v.sagoma], d = 'M10 150', i; for (i = 0; i <= 80; i++) d += 'L' + (10 + i * 2.5).toFixed(1) + ' ' + (150 - 20 - f(i / 80) * 108).toFixed(1);
      taglio.setAttribute('d', d + 'L210 118L176 118L176 150Z');
      $$('input[name="filo"]', st).forEach(function (c) { c.disabled = v.sagoma === 'piatta'; });
      var filo = v.filo === 'no' || v.sagoma === 'piatta' ? '' : ', ' + v.filoN.toLowerCase(), s = v.sagomaN + ', ' + v.finituraN.toLowerCase() + ', ' + v.effettoN.toLowerCase() + filo;
      $('#studio-r').textContent = s; $('input[name="Finitura"],input[name="Finish"]').value = s;
      var q = new URLSearchParams(); ['sagoma', 'finitura', 'effetto', 'filo'].forEach(function (k) { q.set(k, v[k]); }); if (st.dataset.toccata) history.replaceState(null, '', '?' + q + location.hash);
    };
    var qs = new URLSearchParams(location.search); qs.forEach(function (v, k) { var c = $$('input', st).filter(function (x) { return x.name === k && x.value === v; })[0]; if (c) c.checked = true; });
    st.addEventListener('change', function () { st.dataset.toccata = 1; clearTimeout(attesa); attesa = setTimeout(ridisegna, 20); });
    ridisegna(); addEventListener('resize', function () { clearTimeout(attesa); attesa = setTimeout(ridisegna, 250); });
  }

  /* ---- Metri: pezzi veri su barre vere */
  var fm = $('#metri');
  if (fm) {
    var nf = function (n, d) { return n.toLocaleString(document.documentElement.lang === 'en' ? 'en-GB' : 'it-IT', { minimumFractionDigits: d, maximumFractionDigits: d }); }, LAMA = 4;
    var conta = function () {
      var v = {}; ['w', 'h', 'a', 'q', 's', 'b'].forEach(function (k) { v[k] = parseFloat(String(fm.elements[k].value).replace(',', '.')) || 0; });
      var ok = v.w > 0 && v.h > 0 && v.a > 0 && v.q >= 1 && v.b > 0; $('#m-err').hidden = true;
      if (!ok) { $('#m-ris').classList.add('spento'); $('#m-err').textContent = t('Compila tutte le misure con numeri maggiori di zero.', 'Fill in every measurement with numbers above zero.'); $('#m-err').hidden = false; return; }
      var l1 = v.w * 10 + 2 * v.a, l2 = v.h * 10 + 2 * v.a, barra = v.b * 1000, q = Math.min(100000, Math.floor(v.q));
      if (Math.max(l1, l2) > barra) { $('#m-ris').classList.add('spento'); $('#m-err').textContent = t('Un lato è più lungo della barra: serve una barra da almeno ', 'One side is longer than the bar: you need a bar of at least ') + nf(Math.max(l1, l2) / 1000, 2) + ' m.'; $('#m-err').hidden = false; return; }
      $('#m-ris').classList.remove('spento');
      var netti = 2 * (l1 + l2) * q / 1000, barre = barreServe(l1, l2, 2 * q, barra), conS = Math.ceil(barre.n * (1 + v.s / 100)), r = conS * v.b;
      $('#m-net').textContent = nf(netti, netti < 100 ? 1 : 0) + ' m'; $('#m-bar').textContent = nf(conS, 0); $('#m-tot').textContent = nf(r, 0) + ' m'; $('#m-sfr').textContent = nf(100 - 100 * netti / r, 0) + '%';
      $('#m-lati').textContent = t('Pezzi da tagliare: ', 'Pieces to cut: ') + nf(2 * q, 0) + ' × ' + nf(l1, 0) + ' mm ' + t('e ', 'and ') + nf(2 * q, 0) + ' × ' + nf(l2, 0) + ' mm.';
      var box = $('#m-barra'); box.textContent = ''; barre.primo.forEach(function (p) { var i = document.createElement('i'); i.style.width = 100 * p / barra + '%'; i.textContent = nf(p / 10, 1); box.appendChild(i); });
      box.setAttribute('aria-label', t('Prima barra: ', 'First bar: ') + barre.primo.map(function (p) { return nf(p / 10, 1) + ' cm'; }).join(', '));
      var a = $('#m-chiedi'), s = nf(r, 0) + ' m, ' + q + t(' cornici ', ' frames ') + nf(v.w, 1) + ' × ' + nf(v.h, 1) + ' cm, ' + t('asta da ', 'moulding ') + nf(v.a, 0) + ' mm'; a.href = a.dataset.h + '?metri=' + encodeURIComponent(s) + '#modulo';
    };
    /* Riempie una barra per volta con la combinazione di lati che lascia meno scarto */
    var barreServe = function (a, b, n, barra) {
      var x = n, y = n, tot = 0, primo = null;
      if (Math.abs(a - b) < .5) { var k = Math.floor((barra + LAMA) / (a + LAMA)), m = 2 * n; primo = []; for (var i = 0; i < Math.min(k, m); i++) primo.push(a); return { n: Math.ceil(m / k), primo: primo }; }
      while (x > 0 || y > 0) {
        var best = null; for (var i2 = 0; i2 <= Math.min(x, Math.floor((barra + LAMA) / (a + LAMA))); i2++) { var j = Math.min(y, Math.floor((barra + LAMA - i2 * (a + LAMA)) / (b + LAMA))); var u = i2 * a + j * b; if (i2 + j && (!best || u > best.u)) best = { i: i2, j: j, u: u }; }
        var volte = Math.max(1, Math.min(best.i ? Math.floor(x / best.i) : 1e9, best.j ? Math.floor(y / best.j) : 1e9));
        if (!primo) { primo = []; for (var c = 0; c < best.i; c++) primo.push(a); for (c = 0; c < best.j; c++) primo.push(b); }
        x -= best.i * volte; y -= best.j * volte; tot += volte;
      }
      return { n: tot, primo: primo };
    };
    fm.addEventListener('input', conta); fm.addEventListener('submit', function (e) { e.preventDefault(); }); conta();
  }

  /* I metri calcolati arrivano già scritti nel modulo */
  var me = new URLSearchParams(location.search).get('metri'), cm = $('input[name="Metri"],input[name="Metres"]'); if (me && cm) cm.value = me.slice(0, 200);
})();
