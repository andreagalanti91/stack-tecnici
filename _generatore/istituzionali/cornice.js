/* Disegna una cornice vista di fronte partendo dalla sezione dell'asta.
   Per ogni punto si calcola quanto è inclinato il legno e come riceve la luce, che arriva da in alto a sinistra:
   per questo lo stesso profilo ha un lato chiaro e uno in ombra. I dati (Cornice.P e Cornice.F) sono in fondo al file, scritti dal generatore. */
var Cornice = (function () {
  'use strict';
  var L = [-0.46, -0.62, 0.64];
  function rgb(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function caso(n) { var s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); }
  function rumore(x, y, s) {   /* rumore morbido, 0-1 */
    var i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v);
    function c(a, b) { return caso(a * 1.37 + b * 57.31 + s * 11.7); }
    return (c(i, j) * (1 - u) + c(i + 1, j) * u) * (1 - v) + (c(i, j + 1) * (1 - u) + c(i + 1, j + 1) * u) * v;
  }

  /* Effetti sopra il colore e filo colorato vicino al quadro */
  var FILI = { oro: '#c39a4a', argento: '#c3c5c6', nero: '#1c1a19' }, LFILO = 6;   /* millimetri */
  function conEffetto(f, effetto, filo) {
    var r = {}; for (var k in f) r[k] = f[k];
    if (effetto === 'lucida') { r.l = 1; r.v = f.v * .45; }
    else if (effetto === 'vena') r.v = Math.max(.5, f.v * 1.25) + .45;
    else if (effetto === 'spazzolata') { r.sp = 1; r.l = f.l * .5; }
    if (FILI[filo]) { r.filo = FILI[filo]; r.filoM = filo !== 'nero'; }
    return r;
  }

  /* Un colore per ogni pixel di spessore: rampa[lato] = [r,g,b,...] */
  function rampe(p, f, T) {
    var z = p.z, n = z.length - 1, col = rgb(f.c), fregio = f.f && rgb(f.f), cf = f.filo && rgb(f.filo), fuori = [], filo = [];
    function quota(x) { var k = Math.min(n, Math.max(0, x / p.w * n)), i = Math.floor(k); return i >= n ? z[n] : z[i] + (z[i + 1] - z[i]) * (k - i); }
    var pend = [], occ = [], piatto = [], passo = p.w / T;
    for (var t = 0; t < T; t++) {
      var x = (t + .5) * passo, h = Math.max(passo * .5, .18);
      var a = quota(x);
      pend[t] = Math.max(-2.6, Math.min(2.6, (quota(x + h) - quota(x - h)) / (2 * h)));
      var s1 = 0, s2 = 0;
      for (var q = 1; q < 26; q++) { var e = q * .9, g1 = (x - e < 0 ? 0 : quota(x - e)) - a, g2 = (x + e > p.w ? 4 : quota(x + e)) - a; s1 = Math.max(s1, g1 / e); s2 = Math.max(s2, g2 / e); }
      occ[t] = 1 - .34 * (s1 / Math.hypot(1, s1) + s2 / Math.hypot(1, s2));
      filo[t] = cf && x > p.w - LFILO;
      piatto[t] = !filo[t] && fregio && x > p.w * .2 && x < p.w * .82 && Math.abs(pend[t]) < .06;
    }
    for (var lato = 0; lato < 4; lato++) {   /* 0 alto, 1 destra, 2 basso, 3 sinistra */
      var r = new Float32Array(T * 3), v = [[0, 1], [-1, 0], [0, -1], [1, 0]][lato];
      for (t = 0; t < T; t++) {
        var nx = -pend[t] * v[0], ny = -pend[t] * v[1], m = Math.hypot(nx, ny, 1); nx /= m; ny /= m; var nz = 1 / m;
        var dif = Math.max(0, nx * L[0] + ny * L[1] + nz * L[2]) / .64;
        var hx = L[0], hy = L[1], hz = L[2] + 1, hm = Math.hypot(hx, hy, hz), sp = Math.max(0, (nx * hx + ny * hy + nz * hz) / hm);
        var base = filo[t] ? cf : piatto[t] ? fregio : col, metallo = filo[t] ? f.filoM : f.m && !piatto[t], luce, bri;
        if (metallo) {   /* il metallo riflette la stanza: chiaro sopra, scuro sotto */
          var ry = 2 * nz * ny, rx = 2 * nz * nx, amb = .5 - .5 * ry * .8 - .28 * rx;
          luce = .34 + .78 * amb + .16 * dif; bri = Math.pow(sp, 26) * .95;
        } else { luce = .3 + .72 * dif; bri = Math.pow(sp, 18 + 40 * f.l) * .55 * (piatto[t] ? .25 : f.l); }
        luce *= occ[t];
        for (var c = 0; c < 3; c++) {
          var k = base[c] * luce;
          if (metallo) k = Math.pow(Math.max(0, k) / 255, 1 + (1 - luce) * (base[0] - base[2] > 40 ? .25 * (c + .3) : .12)) * 255;   /* nell'oro le ombre sono più calde */
          r[t * 3 + c] = k + (metallo ? base[c] * .55 + 110 : 255) * bri;
        }
      }
      fuori.push(r);
    }
    return { r: fuori, piatto: piatto, filo: filo };
  }

  /* Un pixel di legno: l = lato, t = distanza dal bordo esterno in pixel, u = posizione lungo l'asta in millimetri */
  function pittore(D, R, f, mm) {
    var sotto = rgb(f.s || f.c), base = rgb(f.c), chiaro = Math.max(30, base[0] * .3 + base[1] * .59 + base[2] * .11);
    return function (o, l, t, u, giunto) {
      var tt = t * mm, s = 1, r = R.r[l], filo = R.filo[t], met = filo ? f.filoM : f.m && !R.piatto[t], v = filo ? 0 : f.v, mista = 0;
      if (v) {
        var on = rumore(u / 70, tt / 9, l + 1) * (f.o || 5), ve = rumore(u / 38, tt * 1.5 + on, l + 9), po = rumore(u / 5, tt * 5, l + 21);
        s += v * ((ve - .5) * .34 + (po > .74 ? -.13 : .02) + (rumore(u / 160, tt / 26, l + 33) - .5) * .2);
      }
      if (met) {
        var foglia = Math.floor(u / 78 + l * .37), dentro = (u / 78 + l * .37) - foglia;
        s += (caso(foglia + l * 7) - .5) * .07 + (dentro < .012 ? .1 : 0) + (rumore(u / 7, tt / 3, l + 3) - .5) * .1 + (rumore(u / 1.3, tt / 1.3, l + 5) - .5) * .05;
      } else if (!v || R.piatto[t]) s += (rumore(u / 2, tt / 2, l) - .5) * .03;
      if (f.sp && !filo) {   /* spazzolata: graffi lungo la vena, dove torna fuori lo strato sotto */
        mista = rumore(u / 26, tt * 2.6, l + 41) * .6 + rumore(u / 9, tt * 5, l + 47) * .3 + rumore(u / 60, tt / 7, l + 53) * .35 - .7;
        mista = Math.max(0, Math.min(.85, mista * 3.4));
      }
      if (giunto) s *= .74;
      var luce = mista ? (r[t * 3] * .3 + r[t * 3 + 1] * .59 + r[t * 3 + 2] * .11) / chiaro : 0;
      for (var c = 0; c < 3; c++) D[o + c] = (r[t * 3 + c] * (1 - mista) + sotto[c] * luce * mista) * s;
      D[o + 3] = 255;
    };
  }

  /* Disegna l'anello della cornice nel canvas (misure in pixel reali); l'interno resta trasparente */
  function disegna(cv, W, H, T, profilo, finitura, effetto, filo) {
    cv.width = W; cv.height = H;
    var p = Cornice.P[profilo], f = conEffetto(Cornice.F[finitura], effetto, filo), g = cv.getContext('2d'), im = g.createImageData(W, H), mm = p.w / T, px = pittore(im.data, rampe(p, f, T), f, mm);
    function pezzo(x0, y0, x1, y1) {
      for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++) {
        var a = [y, W - 1 - x, H - 1 - y, x], l = 0, t = a[0], sec = 1e9;
        for (var i = 1; i < 4; i++) { if (a[i] < t) { sec = t; t = a[i]; l = i; } else if (a[i] < sec) sec = a[i]; }
        if (t < T) px((y * W + x) * 4, l, t, (l % 2 ? y : x) * mm, sec - t < 1);   /* giunto a 45 gradi */
      }
    }
    pezzo(0, 0, W, T); pezzo(0, H - T, W, H); pezzo(0, T, T, H - T); pezzo(W - T, T, W, H - T);
    g.putImageData(im, 0, 0);
  }

  /* Un tratto diritto di asta, come il lato basso di una cornice: il quadro sta sopra, il bordo esterno in basso. finitura può essere un nome o un oggetto */
  function striscia(cv, W, T, profilo, finitura, effetto, filo) {
    cv.width = W; cv.height = T;
    var p = Cornice.P[profilo], f = conEffetto(typeof finitura === 'string' ? Cornice.F[finitura] : finitura, effetto, filo), g = cv.getContext('2d'), im = g.createImageData(W, T), mm = p.w / T, px = pittore(im.data, rampe(p, f, T), f, mm);
    for (var y = 0; y < T; y++) for (var x = 0; x < W; x++) px((y * W + x) * 4, 2, T - 1 - y, x * mm, false);
    g.putImageData(im, 0, 0);
  }

  /* Contorno della sezione, per il disegno quotato */
  function sezione(k) {
    var p = Cornice.P[k], n = p.z.length - 1, s = 'M0 0';
    for (var i = 0; i <= n; i++) s += 'L' + (p.w * i / n).toFixed(2) + ' ' + (-p.z[i]).toFixed(2);
    return s + 'L' + p.w + ' -10L' + (p.w - 7) + ' -10L' + (p.w - 7) + ' 0Z';
  }
  return { disegna: disegna, striscia: striscia, sezione: sezione };
})();
