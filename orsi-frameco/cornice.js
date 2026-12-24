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
Cornice.P={"piatto":{"w":26,"z":[18.6,19.51,19.79,19.94,20.0,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20.0,19.94,19.79,19.51,18.6]},"bisello":{"w":40,"z":[31.0,31.75,31.94,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32.0,31.82,31.64,31.45,31.27,31.09,30.91,30.73,30.55,30.36,30.18,30.0,29.82,29.64,29.45,29.27,29.09,28.91,28.73,28.55,28.36,28.18,28.0,27.82,27.64,27.45,27.27,27.09,26.91,26.73,26.55,26.36,26.18,26.0,25.82,25.64,25.45,25.27,25.09,24.91,24.73,24.55,24.36,24.18,24.0,23.82,23.64,23.45,23.27,23.09,22.91,22.73,22.55,22.36,22.18,22.0,21.82,21.64,21.45,21.27,21.09,20.91,20.73,20.55,20.36,20.18,20.0,19.82,19.64,19.45,19.27,19.09,18.91,18.73,18.55,18.36,18.18,18.0,17.82,17.64,17.45,17.27,17.09,16.91,16.73,16.55,16.36,16.18,16.0,15.82,15.64,15.45,15.27,15.09,14.91,14.73,14.55,14.31,13.93,13.0]},"gola":{"w":46,"z":[31.0,32.15,32.57,32.86,33.08,33.24,33.36,33.44,33.48,33.5,33.48,33.44,33.36,33.24,33.08,32.86,32.57,32.15,31.0,30.38,29.91,29.5,29.11,28.74,28.39,28.04,27.71,27.39,27.07,26.77,26.46,26.17,25.88,25.59,25.31,25.03,24.76,24.49,24.23,23.97,23.71,23.45,23.2,22.96,22.71,22.47,22.24,22.0,21.77,21.54,21.32,21.1,20.88,20.66,20.45,20.24,20.03,19.83,19.63,19.43,19.23,19.04,18.85,18.67,18.48,18.3,18.12,17.95,17.78,17.61,17.44,17.28,17.12,16.96,16.81,16.65,16.51,16.36,16.22,16.08,15.94,15.81,15.68,15.55,15.42,15.3,15.18,15.07,14.96,14.85,14.74,14.64,14.54,14.44,14.35,14.26,14.17,14.08,14.0,13.92,13.85,13.78,13.71,13.64,13.58,13.52,13.46,13.41,13.36,13.32,13.27,13.23,13.19,13.16,13.13,13.1,13.08,13.06,13.04,13.03,13.01,13.01,13.0,13,14.5,15.04,15.4,15.65,15.83,15.94,15.99,15.99,15.94,15.83,15.65,15.4,15.04,14.5,13.0]},"toro":{"w":32,"z":[15.0,15.96,16.75,17.43,18.03,18.57,19.06,19.51,19.94,20.33,20.7,21.04,21.36,21.67,21.96,22.23,22.49,22.74,22.97,23.19,23.4,23.6,23.79,23.97,24.14,24.3,24.46,24.6,24.74,24.87,24.99,25.1,25.2,25.3,25.4,25.48,25.56,25.63,25.69,25.75,25.81,25.85,25.89,25.92,25.95,25.97,25.99,26.0,26.0,26.0,25.99,25.97,25.95,25.92,25.89,25.85,25.81,25.75,25.69,25.63,25.56,25.48,25.4,25.3,25.2,25.1,24.99,24.87,24.74,24.6,24.46,24.3,24.14,23.97,23.79,23.6,23.4,23.19,22.97,22.74,22.49,22.23,21.96,21.67,21.36,21.04,20.7,20.33,19.94,19.51,19.06,18.57,18.03,17.43,16.75,15.96,15.0]},"rovescio":{"w":46,"z":[9.0,9.33,9.65,9.98,10.31,10.64,10.96,11.29,11.61,11.94,12.26,12.59,12.91,13.23,13.56,13.88,14.2,14.52,14.84,15.15,15.47,15.79,16.1,16.41,16.73,17.04,17.35,17.65,17.96,18.26,18.57,18.87,19.17,19.47,19.76,20.06,20.35,20.64,20.93,21.22,21.5,21.78,22.06,22.34,22.62,22.89,23.16,23.43,23.69,23.96,24.22,24.48,24.73,24.99,25.24,25.48,25.73,25.97,26.21,26.44,26.68,26.91,27.13,27.36,27.58,27.8,28.01,28.22,28.43,28.63,28.83,29.03,29.23,29.42,29.6,29.79,29.97,30.14,30.32,30.49,30.65,30.81,30.97,31.12,31.28,31.42,31.56,31.7,31.84,31.97,32.1,32.22,32.34,32.45,32.57,32.67,32.78,32.88,32.97,33.06,33.15,33.23,33.31,33.38,33.45,33.52,33.58,33.64,33.69,33.74,33.79,33.83,33.86,33.9,33.92,33.95,33.97,33.98,33.99,34.0,34.0,34.69,34.94,35.12,35.25,35.34,35.41,35.46,35.49,35.5,35.49,35.46,35.41,35.34,35.25,35.12,34.94,34.69,34.0]},"gradini":{"w":44,"z":[32.2,32.85,32.99,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,33.0,31.08,27.83,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,26.8,24.88,21.63,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,20.6,18.68,15.43,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.4,14.39,14.25,13.6]},"cassetta":{"w":60,"z":[20.0,23.4,24.71,25.66,26.39,26.99,27.48,27.89,28.22,28.49,28.69,28.84,28.94,28.99,28.99,28.94,28.84,28.69,28.49,28.22,27.89,27.48,26.99,26.39,25.66,24.71,23.4,20,19.94,19.78,19.53,19.22,18.87,18.5,18.13,17.78,17.47,17.22,17.06,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17.1,17.38,17.78,18.25,18.75,19.22,19.62,19.9,20.0,21.7,22.36,22.83,23.2,23.5,23.74,23.94,24.11,24.24,24.35,24.42,24.47,24.5,24.5,24.47,24.42,24.35,24.24,24.11,23.94,23.74,23.5,23.2,22.83,22.36,21.7,20.0]},"classica":{"w":68,"z":[25.0,25.3,25.6,25.89,26.18,26.46,26.74,27.0,27.25,27.49,27.72,27.93,28.13,28.3,28.46,28.6,28.72,28.82,28.9,28.96,28.99,29.0,31.5,32.49,33.24,33.84,34.35,34.8,35.19,35.55,35.86,36.15,36.4,36.64,36.84,37.03,37.2,37.35,37.49,37.6,37.7,37.79,37.86,37.91,37.96,37.98,38.0,38.0,37.98,37.96,37.91,37.86,37.79,37.7,37.6,37.49,37.35,37.2,37.03,36.84,36.64,36.4,36.15,35.86,35.55,35.19,34.8,34.35,33.84,33.24,32.49,31.5,29,29,29,29,29,29,29,29,29,29.0,28.96,28.92,28.89,28.84,28.8,28.76,28.71,28.65,28.59,28.53,28.46,28.39,28.31,28.22,28.13,28.03,27.92,27.81,27.68,27.55,27.41,27.26,27.11,26.95,26.77,26.59,26.41,26.21,26.01,25.8,25.59,25.36,25.14,24.9,24.66,24.42,24.17,23.92,23.67,23.41,23.15,22.89,22.63,22.37,22.11,21.85,21.59,21.33,21.08,20.83,20.58,20.34,20.1,19.86,19.64,19.41,19.2,18.99,18.79,18.59,18.41,18.23,18.05,17.89,17.74,17.59,17.45,17.32,17.19,17.08,16.97,16.87,16.78,16.69,16.61,16.54,16.47,16.41,16.35,16.29,16.24,16.2,16.16,16.11,16.08,16.04,16,16,16,16,16,16,16,16,16,16,16,16,14.0,16.0,16.76,17.31,17.73,18.06,18.33,18.55,18.71,18.84,18.93,18.98,19.0,18.98,18.93,18.84,18.71,18.55,18.33,18.06,17.73,17.31,16.76,16.0,14.0]}};
Cornice.F={"rovere":{"c":"#c69c6d","s":"#8a6238","l":0.12,"v":1},"noce":{"c":"#6d452c","s":"#a06a42","l":0.2,"v":0.9},"ulivo":{"c":"#ae8850","s":"#6b4c25","l":0.22,"v":1.9,"o":26},"mogano":{"c":"#70392a","s":"#4c1c10","l":0.3,"v":0.8},"pioppo":{"c":"#dcc9a6","s":"#a98a5c","l":0.12,"v":0.55},"nero":{"c":"#1d1e1f","s":"#80766a","l":0.75,"v":0},"gesso":{"c":"#efece4","s":"#a98f63","l":0.08,"v":0.05},"verde":{"c":"#23483c","s":"#b9ab7c","l":0.3,"v":0},"salvia":{"c":"#7f8f79","s":"#d9d3c0","l":0.2,"v":0.05},"blu":{"c":"#22324a","s":"#9aa7b5","l":0.3,"v":0},"cenere":{"c":"#9b9992","s":"#5e5a53","l":0.12,"v":0.25},"bolo":{"c":"#8e2f23","s":"#d0a870","l":0.15,"v":0.15},"oro":{"c":"#c99a3c","s":"#7a2f20","l":0.9,"v":0,"m":1},"argento":{"c":"#b9bab6","s":"#5f5850","l":0.9,"v":0,"m":1},"verdeoro":{"c":"#c99a3c","s":"#7a2f20","l":0.9,"v":0,"m":1,"f":"#1b3a30"}};
Cornice.N={"it":{"piatto":"Piatto","bisello":"Bisello","gola":"Gola","toro":"Toro","rovescio":"Rovescio","gradini":"Gradini","cassetta":"Cassetta","classica":"Classica","rovere":"Rovere naturale","noce":"Tinto noce","ulivo":"Piallaccio di ulivo","mogano":"Piallaccio di mogano","pioppo":"Piallaccio di pioppo","nero":"Laccato nero","gesso":"Laccato gesso","verde":"Laccato verde","salvia":"Laccato salvia","blu":"Blu notte","cenere":"Grigio cenere","bolo":"Bolo rosso","oro":"Foglia oro","argento":"Foglia argento","verdeoro":"Verde e oro","e-liscia":"Liscia","e-spazzolata":"Spazzolata","e-lucida":"Lucida","e-vena":"Vena a vista","f-no":"Senza filo","f-oro":"Filo oro","f-argento":"Filo argento","f-nero":"Filo nero"},"en":{"piatto":"Flat","bisello":"Bevel","gola":"Scoop","toro":"Half round","rovescio":"Reverse","gradini":"Stepped","cassetta":"Cassetta","classica":"Ogee","rovere":"Natural oak","noce":"Walnut stain","ulivo":"Olive veneer","mogano":"Mahogany veneer","pioppo":"Poplar veneer","nero":"Black lacquer","gesso":"Gesso white","verde":"Green lacquer","salvia":"Sage lacquer","blu":"Midnight blue","cenere":"Ash grey","bolo":"Red bole","oro":"Gold leaf","argento":"Silver leaf","verdeoro":"Green and gold","e-liscia":"Smooth","e-spazzolata":"Brushed","e-lucida":"Glossy","e-vena":"Visible grain","f-no":"No sight edge","f-oro":"Gold edge","f-argento":"Silver edge","f-nero":"Black edge"}};
