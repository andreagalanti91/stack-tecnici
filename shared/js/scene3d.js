/* Scene 3D e movimento dei siti CMC, LCM, T.C.S., Lombardini e Mugnaini.
   Scena3D prepara renderer, luci da studio, ciclo e misure; il resto sono animazioni di pagina
   attivate da attributi data-*. Le pagine restano leggibili anche senza JavaScript o WebGL. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };

  /* Uno studio fotografico in miniatura: pareti e pannelli luminosi che si riflettono nel metallo */
  function studio(r, o) {
    var T = THREE, s = new T.Scene(), g = new T.BoxGeometry(1, 1, 1), p = new T.PMREMGenerator(r);
    function box(c, k, x, y, z, w, h, e) { var m = new T.Mesh(g, new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(k), side: T.DoubleSide })); m.position.set(x, y, z); m.scale.set(w, h, e); m.lookAt(0, 0, 0); s.add(m); }
    s.add(new T.Mesh(new T.SphereGeometry(30, 24, 16), new T.ShaderMaterial({ side: T.BackSide, uniforms: { a: { value: new T.Color(o.alto) }, b: { value: new T.Color(o.basso) } }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 p;uniform vec3 a,b;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.35,.6,p.y)),1.);}' })));
    o.luci.forEach(function (l) { box.apply(null, l); });
    var t = p.fromScene(s, .02).texture; p.dispose(); return t;
  }

  window.Scena3D = function (tela, o) {
    var r;
    try { r = new THREE.WebGLRenderer({ canvas: tela, antialias: true, alpha: true, powerPreference: 'high-performance' }); } catch (e) { return null; }
    var T = THREE, c = { T: T, r: r, tela: tela, reduce: reduce, scena: new T.Scene(), cam: new T.PerspectiveCamera(o.fov || 30, 1, .1, 200), w: 0, h: 0, t: 0, stretto: false };
    r.toneMapping = o.tono === undefined ? T.NeutralToneMapping : o.tono; r.toneMappingExposure = o.luce || 1;
    if (o.ombre) { r.shadowMap.enabled = true; r.shadowMap.type = T.PCFShadowMap; }
    if (o.studio) c.scena.environment = studio(r, o.studio);
    function misura() {
      var w = tela.clientWidth, h = tela.clientHeight; if (!w || !h) return;
      if (w === c.w && Math.abs(h - c.h) < 90 && matchMedia('(pointer: coarse)').matches) return;   /* la barra del telefono che va e viene non rifà la scena */
      c.w = w; c.h = h; c.stretto = w / h < .95; r.setPixelRatio(Math.min(devicePixelRatio || 1, w < 800 ? 2 : 1.75)); r.setSize(w, h, false);
      c.cam.aspect = w / h; if (o.inquadra) o.inquadra(c); c.cam.updateProjectionMatrix();
    }
    o.crea(c); misura(); addEventListener('resize', misura);
    var visto = true, prima = 0, lenti = 0;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visto = e[0].isIntersecting; }).observe(tela);
    c.passo = function (dt) { c.t += dt; o.muovi(c, dt); r.render(c.scena, c.cam); };
    c.passo(.016); tela.classList.add('pronta'); d.documentElement.classList.add('con3d');
    if (/[?&]fermo/.test(location.search)) { window.scena = c; return c; }   /* per i controlli: il tempo avanza a comando */
    r.setAnimationLoop(function (t) {
      var dt = Math.min(.05, (t - prima) / 1000); prima = t;
      if (!visto || d.hidden) return;
      c.passo(dt);
      if (dt > .034) { if (++lenti === 50 && r.getPixelRatio() > 1) { r.setPixelRatio(1); r.setSize(c.w, c.h, false); } } else if (lenti) lenti--;
    });
    window.scena = c; return c;
  };

  /* La barra in alto cambia abito sopra le sezioni scure */
  var barra = d.querySelector('.nav');
  function abito() {
    var y = 40, el = $('[data-tono]').filter(function (s) { var b = s.getBoundingClientRect(); return b.top <= y && b.bottom > y; }).pop();
    barra.dataset.sopra = el ? el.dataset.tono : 'chiaro'; barra.classList.toggle('mossa', scrollY > 30);
  }
  if (barra) { addEventListener('scroll', abito, { passive: true }); addEventListener('resize', abito); abito(); }

  /* Video di YouTube caricato solo se richiesto */
  $('[data-tubo]').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = d.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.tubo + '?autoplay=1&rel=0'; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true; f.title = b.dataset.titolo; b.replaceWith(f); f.focus();
    });
  });

  /* Passaggi legati allo scorrimento: data-passi sulla sezione alta, data-passo sui pannelli */
  $('[data-passi]').forEach(function (s) {
    var n = +s.dataset.passi, ora = -1;
    function vai(i) { if (i === ora) return; ora = i; $('[data-passo]', s).forEach(function (p) { var k = +p.dataset.passo; p.classList.toggle('ora', k === i); p.classList.toggle('fatto', k < i); }); s.dispatchEvent(new CustomEvent('passo', { detail: i })); }
    function su() { var b = s.getBoundingClientRect(), q = Math.max(0, Math.min(.9999, -b.top / Math.max(1, b.height - innerHeight))); s.style.setProperty('--q', q.toFixed(4)); vai(Math.floor(q * n)); }
    s.classList.add('legati'); addEventListener('scroll', su, { passive: true }); addEventListener('resize', su); su();
    $('[data-vai]', s).forEach(function (b) { b.addEventListener('click', function () { scrollTo({ top: scrollY + s.getBoundingClientRect().top + (s.offsetHeight - innerHeight) * (+b.dataset.vai + .5) / n, behavior: reduce ? 'auto' : 'smooth' }); }); });
  });

  if (!window.gsap || !window.ScrollTrigger || reduce) return;
  /* Immagini che si aprono come una serranda: il bordo segue lo scorrimento */
  $('[data-apri]').forEach(function (el) {
    var v = { su: 'inset(100% 0 0 0)', destra: 'inset(0 100% 0 0)', sinistra: 'inset(0 0 0 100%)', centro: 'inset(18% 24% 18% 24%)' }[el.dataset.apri || 'su'];
    gsap.fromTo(el, { clipPath: v }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'power2.out', scrollTrigger: { trigger: el.parentNode, start: 'top 88%', end: 'top 35%', scrub: .4 } });
    var i = el.querySelector('img,video'); if (i) gsap.fromTo(i, { scale: 1.18 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: el.parentNode, start: 'top bottom', end: 'top 20%', scrub: .4 } });
  });
  /* Striscia orizzontale trascinata dallo scorrimento */
  $('[data-striscia]').forEach(function (s) {
    var f = s.querySelector('[data-fila]'); if (innerWidth < 900) return; s.classList.add('tira');
    gsap.to(f, { x: function () { return -(f.scrollWidth - innerWidth); }, ease: 'none', scrollTrigger: { trigger: s, start: 'top top', end: function () { return '+=' + (f.scrollWidth - innerWidth); }, pin: true, scrub: .3, invalidateOnRefresh: true, anticipatePin: 1 } });
  });
  /* Scritta che scorre di lato */
  $('[data-lato]').forEach(function (el) { var k = +el.dataset.lato; gsap.fromTo(el, { xPercent: k > 0 ? 0 : k }, { xPercent: k > 0 ? -k : 0, ease: 'none', scrollTrigger: { trigger: el.parentNode, start: 'top bottom', end: 'bottom top', scrub: .3 } }); });
  /* Numeri che salgono */
  $('[data-conta]').forEach(function (el) {
    var n = +el.dataset.conta, o = { v: +(el.dataset.da || 0) }, f = new Intl.NumberFormat('it-IT', { useGrouping: el.dataset.anno === undefined });
    gsap.to(o, { v: n, duration: 1.4, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true }, onStart: function () { el.style.fontVariantNumeric = 'tabular-nums'; }, onUpdate: function () { el.textContent = f.format(Math.round(o.v)); } });
  });
  /* Righe che si disegnano */
  $('[data-traccia]').forEach(function (el) { gsap.fromTo(el, { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: 'none', scrollTrigger: { trigger: el.closest('svg'), start: 'top 80%', end: 'top 25%', scrub: .4 } }); });
})();
