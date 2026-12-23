/* Palco: la parte comune delle scene 3D (Three.js) di Unitech, B Più, FO.GI.BE., CO.ME.S. e IM.EL.
   Luce da studio, ombre, dimensioni, trascinamento. Disegna solo quando la scena è sullo schermo.
   Restituisce null se non c'è WebGL o se è attivo "riduci movimento": in quel caso resta l'immagine ferma. */
window.Palco = function (ospite, o) {
  'use strict';
  o = o || {};
  var tela = ospite.querySelector('canvas'), T = window.THREE;
  if (!T || !tela || matchMedia('(prefers-reduced-motion: reduce)').matches) return null;
  var r;
  try { r = new T.WebGLRenderer({ canvas: tela, antialias: true, alpha: true, powerPreference: 'high-performance' }); } catch (e) { return null; }
  r.outputColorSpace = T.SRGBColorSpace;
  r.toneMapping = T.NeutralToneMapping; r.toneMappingExposure = o.esposizione || 1;
  r.shadowMap.enabled = true; r.shadowMap.type = T.PCFShadowMap;
  var scena = new T.Scene(), cam = new T.PerspectiveCamera(o.fov || 28, 1, .1, 120);

  /* Studio: pannelli luminosi attorno al pezzo, servono ai riflessi del metallo */
  (function () {
    var s = new T.Scene(), g = new T.BoxGeometry(1, 1, 1), tinta = o.studio || {};
    var muro = new T.Mesh(g, new T.MeshBasicMaterial({ color: new T.Color(tinta.muro || '#8d9296').multiplyScalar(tinta.forza || .9), side: T.BackSide })); muro.scale.set(20, 12, 20); s.add(muro);
    function pannello(x, y, z, a, b, c, k, t) { var m = new T.Mesh(g, new T.MeshBasicMaterial({ color: new T.Color(t || '#ffffff').multiplyScalar(k) })); m.position.set(x, y, z); m.scale.set(a, b, c); s.add(m); }
    pannello(0, 5.8, 0, 9, .1, 5, 7); pannello(-9.6, 1.5, 2, .1, 6, 5, 5, tinta.a); pannello(9.6, 1, -2, .1, 7, 3, 4, tinta.b); pannello(2, 1.5, 9.6, 5, 4, .1, 2.6); pannello(-4, 0, -9.6, 3, 8, .1, 3);
    pannello(0, -5.9, 0, 20, .1, 20, .5, tinta.terra);
    var p = new T.PMREMGenerator(r); scena.environment = p.fromScene(s, .035).texture; scena.environmentIntensity = o.ambiente || .75; p.dispose();
  })();

  var sole = new T.DirectionalLight(o.luce || '#ffffff', o.sole === undefined ? 2.2 : o.sole), q = o.ombra || 4;
  sole.position.set.apply(sole.position, o.dove || [-3.5, 7, 4.5]); sole.castShadow = true;
  sole.shadow.mapSize.set(2048, 2048); sole.shadow.radius = 5; sole.shadow.bias = -.0004; sole.shadow.normalBias = .02;
  Object.assign(sole.shadow.camera, { left: -q, right: q, top: q, bottom: -q, near: .5, far: 24 });
  scena.add(sole, sole.target);

  var P = { r: r, scena: scena, cam: cam, sole: sole, tela: tela, w: 1, h: 1, stretto: false, ad: [], quadro: null, giro: 0, inc: 0 };
  P.pavimento = function (y, forza) {
    var m = new T.Mesh(new T.PlaneGeometry(60, 60), new T.ShadowMaterial({ opacity: forza || .22 }));
    m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; scena.add(m); return m;
  };
  P.ombre = function (g) { g.traverse(function (x) { if (x.isMesh && !x.userData.senza) { x.castShadow = true; x.receiveShadow = true; } }); return g; };
  /* Sposta l'inquadratura senza cambiare la prospettiva: x e y in frazioni di schermo */
  P.sposta = function (x, y) { cam.setViewOffset(P.w, P.h, -x * P.w, y * P.h, P.w, P.h); };

  function misura() {
    P.w = tela.clientWidth || 1; P.h = tela.clientHeight || 1; P.stretto = P.w / P.h < .95;
    r.setPixelRatio(Math.min(devicePixelRatio || 1, P.stretto ? 2 : 1.75)); r.setSize(P.w, P.h, false);
    cam.aspect = P.w / P.h; cam.updateProjectionMatrix(); P.ad.forEach(function (f) { f(); }); sporco = true;
  }
  var visto = false, sporco = true, prima = 0, id = 0;
  P.sporca = function () { sporco = true; if (visto && !id) id = requestAnimationFrame(passo); };
  function passo(t) {
    id = 0; if (!visto) return;
    var dt = Math.min(.05, (t - prima) / 1000 || .016); prima = t;
    var ancora = P.quadro ? P.quadro(t / 1000, dt) : false;
    if (sporco || ancora !== false) { sporco = false; r.render(scena, cam); }
    id = requestAnimationFrame(passo);
  }
  new IntersectionObserver(function (es) { visto = es[0].isIntersecting; if (visto) P.sporca(); }, { rootMargin: '80px' }).observe(ospite);
  new ResizeObserver(misura).observe(tela);
  r.domElement.addEventListener('webglcontextlost', function () { ospite.classList.remove('viva'); });

  /* Si gira trascinando; il rilascio conserva lo slancio. In verticale la pagina continua a scorrere. */
  P.trascina = function (lim) {
    var presa = null, vel = 0; tela.style.touchAction = 'pan-y'; tela.classList.add('gira');
    tela.addEventListener('pointerdown', function (e) { presa = { x: e.clientX, y: e.clientY, g: P.giro, i: P.inc }; vel = 0; tela.setPointerCapture(e.pointerId); });
    tela.addEventListener('pointermove', function (e) {
      if (!presa) return; var n = presa.g + (e.clientX - presa.x) * .006; vel = n - P.giro; P.giro = n;
      if (e.pointerType === 'mouse') P.inc = Math.max(-.25, Math.min(.35, presa.i + (e.clientY - presa.y) * .003)); P.sporca();
    });
    ['pointerup', 'pointercancel'].forEach(function (k) { tela.addEventListener(k, function () { presa = null; }); });
    P.slancio = function () { if (!presa) { P.giro += vel; vel *= .94; if (lim) P.giro += (Math.max(-lim, Math.min(lim, P.giro)) - P.giro) * .12; } };
  };
  P.pronto = function () { misura(); ospite.classList.add('viva'); P.sporca(); };
  return P;
};
/* Attrezzi piccoli usati dalle scene */
window.Palco.liscio = function (a, b, x) { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
window.Palco.mix = function (a, b, t) { return a + (b - a) * t; };
/* Superficie satinata: righe sottili nella ruvidità, come sulla lamiera vera */
window.Palco.satinato = function (rip, forza) {
  var T = window.THREE, c = document.createElement('canvas'), s = c.width = c.height = 512, x = c.getContext('2d'), i;
  x.fillStyle = '#9a9a9a'; x.fillRect(0, 0, s, s);
  for (i = 0; i < 2600; i++) { var v = 120 + Math.random() * 110 | 0; x.fillStyle = 'rgba(' + v + ',' + v + ',' + v + ',' + (forza || .3) + ')'; x.fillRect(Math.random() * s - 100, Math.random() * s, 60 + Math.random() * 380, 1); }
  var t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rip || 1, rip || 1); t.anisotropy = 8; return t;
};
