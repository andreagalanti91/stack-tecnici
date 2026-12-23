/* FO.GI.BE. Una scatola da vino che si monta da sola: chi visita scrive il nome della cantina e lo vede stampato sul cartone.
   Scorrendo si apre, escono le bottiglie, e torna il foglio fustellato da cui è partita. */
(function () {
  'use strict';
  var d = document, T = window.THREE, Palco = window.Palco, PI = Math.PI;
  var $ = function (s) { return [].slice.call(d.querySelectorAll(s)); };
  var ridotto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var COLORI = { avana: ['#c99a63', '#4a1426'], bianco: ['#f3f1ec', '#7a1230'], bordeaux: ['#7a1230', '#f3e3d2'], verde: ['#23483a', '#f0e6cf'], nero: ['#1d1b1e', '#e9d9c0'] };

  var hero = d.querySelector('[data-scatola]'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Scatole fatte da quando si è arrivati qui: 60.000 al giorno su otto ore sono circa due al secondo */
  (function () {
    var n = d.querySelector('[data-conta]'), pila = d.querySelector('[data-pila]'), t0 = 0, id = 0, fatte = 0;
    if (!n) return;
    function mostra(q) { n.textContent = q.toLocaleString('it-IT'); while (fatte < q && fatte < 240) { var i = d.createElement('i'); pila.appendChild(i); fatte++; } }
    if (ridotto) { mostra(120); return; }
    function passo() { mostra(Math.floor((performance.now() - t0) / 480)); }
    new IntersectionObserver(function (es) { if (es[0].isIntersecting) { if (!t0) t0 = performance.now(); if (!id) id = setInterval(passo, 480); passo(); } else { clearInterval(id); id = 0; } }, { threshold: .15 }).observe(n);
  })();

  /* Nastro di foto: segue lo scroll, i due nastri vanno in versi opposti */
  if (window.gsap && !ridotto) $('[data-nastro]').forEach(function (u, k) {
    gsap.fromTo(u, { xPercent: k % 2 ? -34 : 0 }, { xPercent: k % 2 ? 0 : -34, ease: 'none', scrollTrigger: { trigger: u.parentNode, start: 'top bottom', end: 'bottom top', scrub: .4 } });
  });

  /* Il nome e il colore scelti finiscono nella richiesta */
  var campo = d.getElementById('cantina'), colore = 'avana', nome = '';
  $('[data-porta]').forEach(function (a) { a.addEventListener('click', function () { var m = d.getElementById('messaggio'); if (m && nome) m.value = 'Scatole per ' + nome + ', cartone ' + colore + '. Formato e quantità: '; }); });
  function aggiorna() {}
  if (campo) campo.addEventListener('input', function () { nome = campo.value.trim().slice(0, 28); aggiorna(); });
  $('[data-colore]').forEach(function (b) { b.addEventListener('click', function () { $('[data-colore]').forEach(function (z) { z.setAttribute('aria-pressed', z === b); }); colore = b.dataset.colore; aggiorna(true); }); });

  if (!T) return;
  var P = Palco(hero, { fov: 24, ambiente: .8, sole: 2.5, ombra: 6.4, dove: [-5, 9, 7], studio: { muro: '#a9adbb', forza: 1, terra: '#8a8ea0' } }); if (!P) return;
  var L = Palco.liscio, mix = Palco.mix, W = 2.5, D = 1.7, H = 3.2, S = .035;

  /* ---------- Cartone ---------- */
  function tela(w, h) { var c = d.createElement('canvas'); c.width = w; c.height = h; return c; }
  function fibre(x, w, h, forza) { for (var i = 0; i < 900; i++) { var a = Math.random() * PI; x.strokeStyle = 'rgba(' + (Math.random() < .5 ? '60,30,8' : '255,235,200') + ',' + Math.random() * forza + ')'; x.lineWidth = .6 + Math.random(); x.beginPath(); var u = Math.random() * w, v = Math.random() * h, l = 4 + Math.random() * 16; x.moveTo(u, v); x.lineTo(u + Math.cos(a) * l, v + Math.sin(a) * l); x.stroke(); } }
  function stampa(c) { var t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; }
  function materiale(t, r) { return new T.MeshStandardMaterial({ map: t, roughness: r || .86, metalness: 0 }); }
  var cFronte = tela(1000, 1280), cFianco = tela(680, 1280), cFalda = tela(512, 512), cDentro = tela(512, 512), cOnda = tela(1024, 32);
  (function () {
    var x = cDentro.getContext('2d'); x.fillStyle = '#c0915b'; x.fillRect(0, 0, 512, 512); fibre(x, 512, 512, .14);
    x = cOnda.getContext('2d'); x.fillStyle = '#6b4523'; x.fillRect(0, 0, 1024, 32); x.strokeStyle = '#d8ae78'; x.lineWidth = 5; x.beginPath();
    for (var i = 0; i <= 1024; i++) x.lineTo(i, 16 + Math.sin(i / 1024 * PI * 2 * 24) * 11); x.stroke(); x.fillStyle = '#d8ae78'; x.fillRect(0, 0, 1024, 4); x.fillRect(0, 28, 1024, 4);
  })();
  var tFronte = stampa(cFronte), tFianco = stampa(cFianco), tFalda = stampa(cFalda), mFronte = materiale(tFronte), mFianco = materiale(tFianco), mFalda = materiale(tFalda), mDentro = materiale(stampa(cDentro), .95), mOnda = materiale(stampa(cOnda), .95);
  var FONT = '"Sofia Sans Extra Condensed", "Arial Narrow", sans-serif';
  function adatta(x, t, max, dim, peso) { do { x.font = peso + ' ' + dim + 'px ' + FONT; dim -= 4; } while (x.measureText(t).width > max && dim > 20); return dim; }
  function disegna() {
    var c = COLORI[colore], t = nome || 'La vostra cantina', x = cFronte.getContext('2d'), w = 1000, h = 1280;
    x.fillStyle = c[0]; x.fillRect(0, 0, w, h); fibre(x, w, h, colore === 'avana' ? .16 : .05);
    x.fillStyle = c[1]; x.textAlign = 'center'; x.textBaseline = 'alphabetic';
    /* Iniziale enorme, tagliata dal bordo, e il nome sotto */
    x.save(); x.globalAlpha = .95; x.font = '800 1180px ' + FONT; x.fillText(t.charAt(0).toUpperCase(), w / 2, 850); x.restore();
    var parole = t.split(/\s+/), righe = [t];
    if (t.length > 14 && parole.length > 1) { var m = 1, best = 1e9; for (var i = 1; i < parole.length; i++) { var a = parole.slice(0, i).join(' ').length, b = parole.slice(i).join(' ').length; if (Math.max(a, b) < best) { best = Math.max(a, b); m = i; } } righe = [parole.slice(0, m).join(' '), parole.slice(m).join(' ')]; }
    var dim = Math.min.apply(null, righe.map(function (r) { return adatta(x, r, 860, righe.length > 1 ? 150 : 210, 700); }));
    x.font = '700 ' + dim + 'px ' + FONT; righe.forEach(function (r, i) { x.fillText(r, w / 2, (righe.length > 1 ? 990 : 1040) + i * dim * .94); });
    x.font = '500 46px ' + FONT; x.fillText('6 bottiglie da 75 cl', w / 2, 1218); tFronte.needsUpdate = true;

    x = cFianco.getContext('2d'); w = 680; x.fillStyle = c[0]; x.fillRect(0, 0, w, h); fibre(x, w, h, colore === 'avana' ? .16 : .05);
    x.save(); x.translate(w / 2, h / 2); x.rotate(-PI / 2); x.fillStyle = c[1]; x.textAlign = 'center'; x.textBaseline = 'middle'; dim = adatta(x, t, 1060, 330, 800); x.fillText(t, 0, 20); x.restore();
    /* Simboli di spedizione: alto e fragile */
    x.strokeStyle = x.fillStyle = c[1]; x.lineWidth = 9; x.lineJoin = 'round';
    [70, 130].forEach(function (u) { x.beginPath(); x.moveTo(u, 1210); x.lineTo(u, 1120); x.moveTo(u - 22, 1146); x.lineTo(u, 1116); x.lineTo(u + 22, 1146); x.stroke(); }); x.beginPath(); x.moveTo(40, 1232); x.lineTo(160, 1232); x.stroke();
    x.beginPath(); x.moveTo(530, 1112); x.lineTo(610, 1112); x.quadraticCurveTo(612, 1172, 570, 1176); x.quadraticCurveTo(528, 1172, 530, 1112); x.moveTo(570, 1176); x.lineTo(570, 1228); x.moveTo(538, 1232); x.lineTo(602, 1232); x.stroke(); tFianco.needsUpdate = true;
    x = cFalda.getContext('2d'); x.fillStyle = c[0]; x.fillRect(0, 0, 512, 512); fibre(x, 512, 512, colore === 'avana' ? .16 : .05); tFalda.needsUpdate = true;
    etichetta(t); P.sporca();
  }

  /* ---------- Fogli incernierati ---------- */
  function foglio(w, h, fuori, dy) { var g = new T.BoxGeometry(w - .006, h - .006, S), m = new T.Mesh(g, [mOnda, mOnda, mOnda, mOnda, fuori, mDentro]); m.position.set(0, dy, -S / 2); return m; }
  var scatola = new T.Group(), pann = [], alte = [], basse = [], prec = null;
  [[W, mFronte], [D, mFianco], [W, mFronte], [D, mFianco]].forEach(function (q, i) {
    var perno = new T.Group(), g = new T.Group(), w = q[0]; g.position.x = i ? w / 2 : 0; perno.add(g);
    if (prec) { perno.position.x = prec.w / 2; prec.g.add(perno); } else scatola.add(perno);
    g.add(foglio(w, H, q[1], H / 2));
    var a = new T.Group(), b = new T.Group(), lungo = i % 2 === 0; a.position.y = H + (lungo ? S * .6 : -S * .6); b.position.y = lungo ? -S * .6 : S * .6; a.add(foglio(w - (lungo ? 0 : .05), D / 2, mFalda, D / 4)); b.add(foglio(w - (lungo ? 0 : .05), D / 2, mFalda, -D / 4)); g.add(a, b);
    alte.push(a); basse.push(b); pann.push(perno); prec = { g: g, w: w };
  });
  var lembo = new T.Group(); lembo.position.x = D / 2; lembo.add(foglio(.24, H - .3, mFalda, H / 2)); lembo.children[0].position.x = .12; prec.g.add(lembo);

  /* ---------- Bottiglie ---------- */
  var profilo = [[0, .02], [.3, 0], [.365, .05], [.372, .2], [.372, 1.72], [.35, 1.9], [.24, 2.08], [.152, 2.24], [.14, 2.4], [.14, 2.78], [.158, 2.8], [.158, 2.9], [.12, 2.92]].map(function (q) { return new T.Vector3(q[0], q[1], 0); });
  var gB = new T.LatheGeometry(new T.CatmullRomCurve3(profilo).getPoints(80).map(function (q) { return new T.Vector2(Math.max(0, q.x), q.y); }), 48), vetro = new T.MeshPhysicalMaterial({ color: '#16211a', roughness: .08, clearcoat: 1, clearcoatRoughness: .05, envMapIntensity: 1.5 });
  var gC = new T.CylinderGeometry(.166, .156, .66, 40), capsula = new T.MeshPhysicalMaterial({ color: '#7a1230', roughness: .32, metalness: .35, clearcoat: .5 });
  var cEt = tela(760, 560), tEt = stampa(cEt), gE = new T.CylinderGeometry(.3755, .3755, .92, 40, 1, true, -1.15, 2.3), mEt = new T.MeshStandardMaterial({ map: tEt, roughness: .75 });
  function etichetta(t) { var x = cEt.getContext('2d'); x.fillStyle = '#f5f0e6'; x.fillRect(0, 0, 760, 560); x.fillStyle = '#4a1426'; x.textAlign = 'center'; x.font = '800 300px ' + FONT; x.fillText(t.charAt(0).toUpperCase(), 380, 290); adatta(x, t, 600, 130, 700); x.fillText(t, 380, 440); tEt.needsUpdate = true; }
  var bott = [], casse = new T.Group();
  for (var r = 0; r < 2; r++) for (var c = 0; c < 3; c++) { var b = new T.Group(), cap = new T.Mesh(gC, capsula), et = new T.Mesh(gE, mEt); cap.position.y = 2.6; et.position.y = 1.02; b.add(new T.Mesh(gB, vetro), cap, et); b.position.set((c - 1) * .81, .04, -D / 2 + (r - .5) * .81); b.rotation.y = (c - 1) * -.25; casse.add(b); bott.push(b); }
  /* Alveare: tre strisce incrociate */
  var alveare = new T.Group(); [[-.405, 0], [.405, 0]].forEach(function (q) { var m = new T.Mesh(new T.BoxGeometry(.03, 1.9, D - .1), mDentro); m.position.set(q[0], .97, -D / 2); alveare.add(m); }); (function () { var m = new T.Mesh(new T.BoxGeometry(W - .1, 1.9, .03), mDentro); m.position.set(0, .97, -D / 2); alveare.add(m); })();
  var tutto = new T.Group(); tutto.add(scatola, casse, alveare); P.ombre(tutto); P.scena.add(tutto);
  var terra = P.pavimento(-.06, .27);

  var s = { monta: 0, q: 0 };
  P.trascina();
  P.quadro = function () {
    P.slancio(); var q = s.q, f = P.stretto;
    var apri = L(.1, .26, q), sale = L(.2, .42, q), via = L(.5, .64, q), piatto = L(.62, .84, q), k = Math.min(L(.12, .62, s.monta), 1 - piatto), chiuse = L(.62, .86, s.monta), chiuseL = L(.76, 1, s.monta);
    /* k = 1: i quattro lati formano la scatola */
    for (var i = 1; i < 4; i++) pann[i].rotation.y = PI / 2 * k; lembo.rotation.y = PI / 2 * .98 * k;
    var out = apri * (1 - piatto);
    for (i = 0; i < 4; i++) {
      var lungo = i % 2 === 0, z = lungo ? chiuseL : chiuse;
      alte[i].rotation.x = -PI / 2 * z * (1 - apri) + out * (lungo ? 2.15 : 1.9) * L(lungo ? .1 : .15, lungo ? .22 : .27, q);
      basse[i].rotation.x = PI / 2 * Math.min(L(.55, .8, s.monta), 1 - L(.6, .74, q));
    }
    bott.forEach(function (b, i) { var g = L(i * .025, .75 + i * .05, sale); b.position.y = .04 + g * 1.5 + via * 9; b.visible = s.monta > .97 && via < 1; }); alveare.visible = s.monta > .97 && via < .9; alveare.position.y = via * -.2;
    var gira = mix(-.62, -.5, apri) + Math.sin(q * 9) * .05 * (1 - piatto) + (1 - s.monta) * 1.1;
    var ang = mix(gira, 0, piatto) + P.giro * (1 - piatto * .7), cx = (D * 2 + W) / 2 * (1 - k), cz = -D / 2 * k;
    tutto.rotation.y = ang;
    tutto.position.set(-cx * Math.cos(ang) - cz * Math.sin(ang), 0, cx * Math.sin(ang) - cz * Math.cos(ang));
    terra.material.opacity = .27 * (1 - piatto) * L(0, .5, s.monta); terra.position.y = -.06 - piatto * 2;
    var alto = mix(mix(1.62, 2.35, sale * (1 - via)), H / 2, piatto), e = mix(mix(.2, .4, apri), .02, piatto) + P.inc, dist = mix(mix(f ? 20.5 : 14.4, f ? 21 : 14.8, sale), f ? 30 : Math.max(17, 28.5 / P.cam.aspect), Math.max(piatto, (1 - k) * .75));
    P.cam.position.set(0, alto + Math.sin(e) * dist, Math.cos(e) * dist); P.cam.lookAt(0, alto, 0);
    var lato = L(.08, .24, q) * (1 - piatto); P.sposta(f ? 0 : lato * .2, f ? mix(-.03, .15, Math.max(lato, piatto)) : mix(-.13, -.01, lato) + piatto * .17);
  };
  aggiorna = function (anim) { disegna(); if (anim) gsap.fromTo(tutto.scale, { y: .985 }, { y: 1, duration: .35, ease: 'back.out(3)', onUpdate: P.sporca }); };
  disegna(); P.pronto();
  if (d.fonts && d.fonts.load) Promise.all([d.fonts.load('800 100px "Sofia Sans Extra Condensed"'), d.fonts.load('700 100px "Sofia Sans Extra Condensed"'), d.fonts.load('500 40px "Sofia Sans Extra Condensed"')]).then(disegna, disegna);
  gsap.to(s, { monta: 1, duration: 2.6, ease: 'power1.inOut', delay: .15 });

  var passi = [].slice.call(hero.querySelectorAll('[data-passo]')), tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .5 } });
  tl.to(s, { q: 1, duration: 1 }, 0).to(hero.querySelectorAll('[data-primo]'), { autoAlpha: 0, y: -50, duration: .06 }, .06);
  tl.fromTo(passi[0], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, .2).to(passi[0], { autoAlpha: 0, y: -40, duration: .05 }, .52).fromTo(passi[1], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, .78);
  ScrollTrigger.refresh();
})();
