
/* Orsi Cornici: compositore e richiesta */
(function () {
  'use strict';
  var d = document, en = d.documentElement.lang === 'en', C = window.Cornice, f = d.getElementById('comp');
  function num(v, c) { return v.toLocaleString(en ? 'en-GB' : 'it-IT', { minimumFractionDigits: c, maximumFractionDigits: c }); }

  if (f && C) (function () {
    var cv = d.getElementById('tela'), g = cv.getContext('2d'), scena = cv.closest('.scena'), tela = cv.parentNode, anello = d.createElement('canvas'), quadri = {}, tuo = null, attesa = 0;
    function val(n) { return f.elements[n].value; }
    function cm(n) { var e = f.elements[n], v = parseFloat(e.value); if (!(v >= +e.min)) v = +e.min; return Math.min(v, +e.max); }

    /* parametri nell'indirizzo: si può arrivare qui da un profilo o da una finitura */
    var q = new URLSearchParams(location.search);
    ['profilo', 'finitura'].forEach(function (n) { var r = q.get(n) && f.querySelector('input[name=' + n + '][value="' + CSS.escape(q.get(n)) + '"]'); if (r) r.checked = true; });

    function misure() {
      var p = C.P[val('profilo')], pp = cm('passe') * 10, L = cm('largo') * 10, H = cm('alto') * 10, b = 7;   /* millimetri; b = battuta */
      return { p: p, pp: pp, L: L, H: H, b: b, LL: L + 2 * pp - 2 * b, HL: H + 2 * pp - 2 * b, LE: L + 2 * pp - 2 * b + 2 * p.w, HE: H + 2 * pp - 2 * b + 2 * p.w };
    }

    function quadro() {
      var s = val('soggetto');
      if (s === 'tuo') return tuo;
      if (s === 'specchio') return s;
      if (!quadri[s]) { quadri[s] = new Image(); quadri[s].onload = disegna; quadri[s].src = f.querySelector('[value="' + s + '"][data-src]').dataset.src; }
      return quadri[s].complete ? quadri[s] : null;
    }

    function disegna() {
      var m = misure(), dpr = Math.min(devicePixelRatio || 1, 2), st = getComputedStyle(tela), bw = tela.clientWidth - parseFloat(st.paddingLeft) * 2, bh = tela.clientHeight - parseFloat(st.paddingTop) * 2;
      var k = Math.min(bw / m.LE, bh / m.HE) * dpr, W = Math.round(m.LE * k), H = Math.round(m.HE * k), T = Math.max(4, Math.round(m.p.w * k));
      C.disegna(anello, W, H, T, val('profilo'), val('finitura'));
      cv.width = W; cv.height = H; cv.style.width = W / dpr + 'px'; cv.style.height = H / dpr + 'px';
      g.fillStyle = '#f7f5ee'; g.fillRect(T - 1, T - 1, W - 2 * T + 2, H - 2 * T + 2);
      var o = Math.max(0, (m.pp - (m.pp ? m.b : 0)) * k), x = T + o, y = T + o, w = W - 2 * x, h = H - 2 * y, im = quadro();
      if (im === 'specchio') {
        var gr = g.createLinearGradient(x, y, x + w, y + h); [[0, '#dfe6e6'], [.38, '#b9c4c5'], [.44, '#eef3f3'], [.62, '#c9d3d4'], [1, '#97a5a6']].forEach(function (c) { gr.addColorStop(c[0], c[1]); });
        g.fillStyle = gr; g.fillRect(x, y, w, h);
      } else if (im && im.naturalWidth) {
        var iw = im.naturalWidth, ih = im.naturalHeight, s = Math.max(w / iw, h / ih), sw = w / s, sh = h / s;
        g.drawImage(im, (iw - sw) / 2, (ih - sh) / 2, sw, sh, x, y, w, h);
      }
      if (o) { g.lineWidth = Math.max(1, 1.6 * k); g.strokeStyle = '#fff'; g.strokeRect(x, y, w, h); g.strokeStyle = 'rgba(0,0,0,.28)'; g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y); g.lineTo(x + w, y); g.lineWidth = dpr; g.stroke(); }
      /* ombra della cornice su quello che c'è dentro */
      g.save(); g.beginPath(); g.rect(T, T, W - 2 * T, H - 2 * T); g.clip(); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = Math.max(4, 14 * k); g.shadowOffsetX = 5 * k; g.shadowOffsetY = 8 * k;
      g.beginPath(); g.rect(-50, -50, W + 100, H + 100); g.rect(T, T, W - 2 * T, H - 2 * T); g.fillStyle = '#000'; g.fill('evenodd'); g.restore();
      g.drawImage(anello, 0, 0);
      cv.style.filter = 'drop-shadow(' + 5 * k / dpr + 'px ' + 10 * k / dpr + 'px ' + 9 * k / dpr + 'px rgb(0 0 0/.38))';
      conta(m);
    }

    /* Taglio delle barre: i pezzi più lunghi per primi, ognuno nella prima barra dove ci sta */
    function barre(pezzi, lunga) {
      var resti = [];
      pezzi.sort(function (a, b) { return b - a; });
      for (var i = 0; i < pezzi.length; i++) {
        var serve = pezzi[i] + 4, j = 0; if (serve > lunga) return 0;
        while (j < resti.length && resti[j] < serve) j++;
        if (j === resti.length) resti.push(lunga);
        resti[j] -= serve;
      }
      return resti.length;
    }
    function scrivi(id, t) { d.getElementById(id).textContent = t; }
    function conta(m) {
      var n = Math.round(cm('quante')), lunga = cm('barra') * 1000, per = 2 * (m.LE + m.HE) / 1000, pezzi = [];
      for (var i = 0; i < n; i++) pezzi.push(m.LE, m.LE, m.HE, m.HE);
      var b = barre(pezzi, lunga), per1 = per * n;
      scrivi('r-fuori', num(m.LE / 10, 1) + ' × ' + num(m.HE / 10, 1) + ' cm');
      scrivi('r-luce', num(m.LL / 10, 1) + ' × ' + num(m.HL / 10, 1) + ' cm');
      scrivi('r-metri', num(per1, 1) + ' m');
      scrivi('r-barre', b ? String(b) : '–');
      scrivi('r-nota', b ? (en ? 'Offcut: about ' : 'Sfrido: circa ') + num((1 - per1 / (b * lunga / 1000)) * 100, 0) + '%. ' + (en ? 'Each piece is counted at its long side, with 4 mm for the blade.' : 'Ogni pezzo è contato sul lato lungo, con 4 mm per la lama.')
        : (en ? 'One side is longer than the length you entered: choose a longer length.' : 'Un lato è più lungo dell’asta indicata: scegli un’asta più lunga.'));
      var a = d.getElementById('r-chiedi'), u = new URLSearchParams(); ['profilo', 'finitura', 'largo', 'alto', 'passe', 'quante', 'barra'].forEach(function (k) { u.set(k, val(k)); });
      a.href = a.href.split('?')[0].split('#')[0] + '?' + u + '#richiesta';
      cv.setAttribute('aria-label', (en ? 'Preview: ' : 'Anteprima: ') + C.N[en ? 'en' : 'it'][val('profilo')] + ', ' + C.N[en ? 'en' : 'it'][val('finitura')] + ', ' + d.getElementById('r-fuori').textContent);
    }
    function agg() { cancelAnimationFrame(attesa); attesa = requestAnimationFrame(disegna); }
    f.addEventListener('input', function (e) {
      if (e.target.name === 'parete') { scena.style.setProperty('--parete', e.target.value); return; }
      agg();
    });
    f.addEventListener('submit', function (e) { e.preventDefault(); });
    d.getElementById('gira').addEventListener('click', function () { var a = f.elements.largo, b = f.elements.alto, t = a.value; a.value = b.value; b.value = t; agg(); });
    d.getElementById('foto').addEventListener('change', function () {
      if (!this.files[0]) return;
      var im = new Image(); im.onload = function () {
        tuo = im; var o = f.querySelector('option[value=tuo]'); o.hidden = false; o.disabled = false; f.elements.soggetto.value = 'tuo';
        var r = im.naturalWidth / im.naturalHeight, lato = Math.max(cm('largo'), cm('alto')); f.elements.largo.value = Math.round(r > 1 ? lato : lato * r); f.elements.alto.value = Math.round(r > 1 ? lato / r : lato); agg();
      };
      im.src = URL.createObjectURL(this.files[0]);
    });
    new ResizeObserver(agg).observe(tela); disegna();
  })();

  /* Contatti: la composizione scelta entra nel testo della richiesta */
  var area = d.getElementById('messaggio'), q = new URLSearchParams(location.search);
  if (area && window.CorniceN && q.get('profilo')) {
    var N = window.CorniceN[en ? 'en' : 'it'], p = N[q.get('profilo')], x = N[q.get('finitura')];
    if (p && x) {
      var r = [(en ? 'Profile: ' : 'Profilo: ') + p, (en ? 'Finish: ' : 'Finitura: ') + x], n = function (k) { return parseFloat(q.get(k)) || 0; };
      if (n('largo')) r.push((en ? 'Artwork: ' : 'Opera: ') + n('largo') + ' × ' + n('alto') + ' cm' + (n('passe') ? (en ? ', mat ' : ', passe-partout ') + n('passe') + ' cm' : ''), (en ? 'Frames: ' : 'Cornici: ') + n('quante'), (en ? 'Moulding length: ' : 'Lunghezza aste: ') + n('barra') + ' m');
      area.value = r.join('\n') + '\n\n';
    }
  }
})();
