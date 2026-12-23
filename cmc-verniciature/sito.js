/* Apertura: i pezzi appesi al trasportatore. Il puntatore è la pistola, la polvere resta dove passa,
   poi il forno la fonde in una superficie liscia. Se nessuno interviene, la pistola lavora da sola. */
(function () {
  'use strict';
  var d = document, tela = d.querySelector('[data-pezzi]'), stato = d.querySelector('[data-stato]'), tinte = Array.prototype.slice.call(d.querySelectorAll('[data-ral]'));
  var messaggio = d.getElementById('messaggio'), scelto = tinte[0], scritto = '';
  var FASI = ['Acciaio grezzo, appeso e a terra', 'La polvere carica si attacca al pezzo', 'Forno a 190-200 °C per almeno 20 minuti', 'Finito: liscio, compatto, asciutto'];

  function tinta(b) {
    scelto = b; d.documentElement.style.setProperty('--tinta', b.dataset.hex);
    tinte.forEach(function (x) { x.setAttribute('aria-checked', x === b); x.tabIndex = x === b ? 0 : -1; });
    d.querySelectorAll('[data-nome-ral]').forEach(function (x) { x.textContent = b.dataset.ral + ', ' + b.dataset.nome.toLowerCase(); });
    var t = 'Colore: ' + b.dataset.ral + ' ' + b.dataset.nome.toLowerCase() + '.\nPezzi, misure e quantità: ';
    if (messaggio && messaggio.value === scritto) messaggio.value = scritto = t;
  }
  tinta(scelto); if (messaggio) messaggio.value = scritto = '';
  tinte.forEach(function (b, i) {
    b.addEventListener('click', function () { tinta(b); if (window.cambiaColore) window.cambiaColore(b.dataset.hex); });
    b.addEventListener('keydown', function (e) { var k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (k) { e.preventDefault(); var n = tinte[(i + k + tinte.length) % tinte.length]; n.focus(); n.click(); } });
  });

  if (!window.Scena3D || !tela) return;
  var ALT = 10, NC = 14, cop = d.createElement('canvas'), g2 = cop.getContext('2d'), pen = d.createElement('canvas');
  cop.width = 1024; cop.height = 512; pen.width = pen.height = 128;
  (function () {   /* un soffio di polvere: denso al centro, granuloso ai bordi */
    var p = pen.getContext('2d'), m = p.createImageData(128, 128);
    for (var i = 0; i < 16384; i++) { var x = i % 128 - 64, y = (i >> 7) - 64, r = Math.hypot(x, y) / 64, a = Math.max(0, 1 - r); a = a * a * (3 - 2 * a); m.data[i * 4] = m.data[i * 4 + 1] = m.data[i * 4 + 2] = 255; m.data[i * 4 + 3] = a * (90 + 165 * Math.random()); }
    p.putImageData(m, 0, 0);
  })();

  Scena3D(tela, {
    fov: 26, luce: 1.05,
    studio: { alto: '#e9edf0', basso: '#6a7076', luci: [['#ffffff', 7, -7, 5, 5, 3, 7, .1], ['#ffffff', 5, 8, 3, 3, 1.4, 9, .1], ['#fff3e4', 3, 0, 9, 1, 12, 2, .1], ['#20262b', 1, 3, -2, 8, 6, 3, .1], ['#ffffff', 4, -2, 0, -9, 5, 8, .1]] },
    crea: function (c) {
      var T = c.T, s = c.scena; c.strisce = []; c.gruppo = new T.Group(); s.add(c.gruppo);
      s.add(new T.AmbientLight('#ffffff', .1)); var l = new T.DirectionalLight('#ffffff', 1.5); l.position.set(-4, 6, 9); s.add(l);
      c.tex = new T.CanvasTexture(cop); c.tex.generateMipmaps = false; c.tex.minFilter = T.LinearFilter;
      c.u = { uCop: { value: c.tex }, uTinta: { value: new T.Color(scelto.dataset.hex) }, uFuso: { value: -.2 }, uCaldo: { value: 0 } };
      c.mat = new T.MeshPhysicalMaterial({ color: '#ffffff', metalness: 1, roughness: .4, clearcoat: 1, clearcoatRoughness: .05, envMapIntensity: .8 });
      c.mat.onBeforeCompile = function (o) {
        Object.assign(o.uniforms, c.u);
        o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vC;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvC=uv;');
        o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vC;uniform sampler2D uCop;uniform vec3 uTinta;uniform float uFuso,uCaldo;float caso(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float gPol,gFuso,gBanda;')
          .replace('#include <color_fragment>', '#include <color_fragment>\nvec2 gr=floor(vC*vec2(1500.,620.));float n1=caso(gr),n2=caso(gr+7.3);float cp=texture2D(uCop,vC).r;gPol=smoothstep(.2,.6,cp+(n1-.5)*.42);gFuso=smoothstep(0.,.1,uFuso-vC.x);gBanda=uCaldo*exp(-pow((uFuso-vC.x)*13.,2.));float riga=caso(vec2(floor(vC.x*2600.),3.));vec3 grezzo=vec3(.44,.46,.48)*(.86+.2*riga);vec3 polv=mix(mix(uTinta,vec3(.9),.06)*(.72+.32*n2),uTinta,gFuso);diffuseColor.rgb=mix(grezzo,polv,gPol);')
          .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(.3+.14*caso(vec2(floor(vC.x*2600.),9.)),mix(1.,.34,gFuso),gPol);')
          .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor=mix(1.,0.,gPol);')
          .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal=normalize(normal+gPol*(1.-gFuso)*.34*(vec3(n1,n2,.5)-.5));')
          .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vec3(1.,.3,.05)*gBanda*1.5;')
          .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.clearcoat*=gPol*gFuso;');
      };
      /* trasportatore */
      var fer = new T.MeshStandardMaterial({ color: '#2f3539', metalness: .8, roughness: .45 }), gan = new T.MeshStandardMaterial({ color: '#8c949a', metalness: 1, roughness: .35 });
      c.gan = gan; [[.34, .12, 0], [.09, .42, -.2], [.34, .12, -.4]].forEach(function (b) { var m = new T.Mesh(new T.BoxGeometry(60, b[1], b[0]), fer); m.position.y = 4.86 + b[2]; s.add(m); });
      /* pistola */
      var pi = c.pistola = new T.Group(), nero = new T.MeshPhysicalMaterial({ color: '#23282c', roughness: .42, metalness: .2, clearcoat: .5 }), chi = new T.MeshStandardMaterial({ color: '#c9ced2', metalness: .9, roughness: .28 });
      function cil(r1, r2, h, y, m) { var o = new T.Mesh(new T.CylinderGeometry(r1, r2, h, 28), m); o.position.y = y; pi.add(o); }
      cil(.13, .2, .34, -.17, nero); cil(.2, .2, .1, -.38, chi); cil(.24, .26, 1.5, -1.18, nero); cil(.29, .29, .12, -1.98, chi); cil(.25, .22, 1.9, -2.98, nero); cil(.09, .09, 6, -6.5, nero);
      pi.position.set(9, -3, 3); s.add(pi);
      /* granelli */
      var N = c.N = matchMedia('(max-width:800px)').matches ? 700 : 1500, geo = new T.BufferGeometry(); c.k = 0;
      c.da = new Float32Array(N * 3); c.a = new Float32Array(N * 3); c.vita = new Float32Array(N * 2).fill(-9);
      geo.setAttribute('position', new T.BufferAttribute(c.da, 3)); geo.setAttribute('meta', new T.BufferAttribute(c.a, 3)); geo.setAttribute('vita', new T.BufferAttribute(c.vita, 2));
      c.geo = geo; c.up = { uT: { value: 0 }, uTinta: c.u.uTinta, uPx: { value: 1 } };
      var pol = new T.Points(geo, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: c.up,
        vertexShader: 'attribute vec3 meta;attribute vec2 vita;uniform float uT,uPx;varying float vA;void main(){float e=(uT-vita.x)/vita.y;float f=clamp(e,0.,1.);float h=fract(sin(vita.x*91.7+position.y*17.)*4371.);vec3 p=mix(position,meta,1.-pow(1.-f,1.7));p+=sin(vec3(3.,5.,4.)*f+h*20.)*.22*f*(1.-f)*2.;p.y-=f*f*.35*h;vA=(e<0.||e>1.)?0.:smoothstep(0.,.12,e)*(1.-smoothstep(.7,1.,e));vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=uPx*(.5+h*h*2.6)*(1.+f*1.4);}',
        fragmentShader: 'uniform vec3 uTinta;varying float vA;void main(){float r=length(gl_PointCoord-.5);gl_FragColor=vec4(mix(uTinta,vec3(1.),.12),smoothstep(.5,.1,r)*vA*.8);\n#include <colorspace_fragment>\n}' }));
      pol.frustumCulled = false; s.add(pol);
      c.fase = -1; c.mira = new T.Vector3(-6, 3, 0); c.bersaglio = c.mira.clone(); c.punta = new T.Vector3(); c.mano = -9; c.verso = 1; c.colonna = 0; c.att = 0; c.moto = 0; c.vel = 0;
      window.cambiaColore = function (h) { c.nuovo = h; if (c.reduce) { c.u.uTinta.value.set(h); c.passo(.01); return; } if (c.fase < 4) { c.fase = 4; c.att = 0; } };
      function dito(e) { var b = tela.getBoundingClientRect(); c.bersaglio.set(((e.clientX - b.left) / b.width - .5) * ALT * c.cam.aspect * 1.0, (.5 - (e.clientY - b.top) / b.height) * ALT, 0); c.mano = c.t; }
      tela.closest('.hero').addEventListener('pointermove', dito, { passive: true }); tela.addEventListener('pointerdown', dito);
      if (c.reduce) { g2.fillStyle = '#fff'; g2.fillRect(0, 0, 1024, 512); c.tex.needsUpdate = true; c.u.uFuso.value = 2; pi.visible = false; }
    },
    inquadra: function (c) {
      var T = c.T, L = ALT * c.cam.aspect; c.cam.position.set(0, 0, ALT / 2 / Math.tan(13 * Math.PI / 180)); c.L = L;
      c.up.uPx.value = c.r.getPixelRatio() * (c.stretto ? 1.7 : 2.4);
      c.strisce.forEach(function (o) { c.gruppo.remove(o.g); o.m.geometry.dispose(); }); c.strisce = [];
      var n = Math.max(4, Math.round(L / 1.55)), passo = (L + 1.2) / n;
      for (var i = 0; i < n; i++) {
        var q = i / (n - 1), w = passo * (.92 + .2 * Math.sin(i * 2.1)), alto = 3.6, h = c.stretto ? 2.6 + 2.2 * q + .4 * Math.sin(i * 1.7) : 2.3 + 5.5 * Math.pow(q, 1.1) + .35 * Math.sin(i * 1.7), x = -L / 2 - .3 + passo * (i + .5), r = Math.min(.12, w * .2);
        var sh = new T.Shape(), a = -w / 2, b = w / 2; sh.moveTo(a + r, 0); sh.lineTo(b - r, 0); sh.quadraticCurveTo(b, 0, b, -r); sh.lineTo(b, -h + r); sh.quadraticCurveTo(b, -h, b - r, -h); sh.lineTo(a + r, -h); sh.quadraticCurveTo(a, -h, a, -h + r); sh.lineTo(a, -r); sh.quadraticCurveTo(a, 0, a + r, 0);
        var foro = function (x, y, rx, ry) { var p = new T.Path(); p.absellipse(x, y, rx, ry, 0, Math.PI * 2, true); sh.holes.push(p); };
        foro(0, -.28, .09, .09);
        if (i % 3 === 1) for (var k = 1; k * .8 < h - .7; k++) foro(0, -.28 - k * .8, w * .2, .13);
        if (i % 3 === 2) { foro(a + w * .22, -h + .35, .1, .1); foro(b - w * .22, -h + .35, .1, .1); }
        var geo = new T.ExtrudeGeometry(sh, { depth: .1, bevelEnabled: true, bevelSize: .035, bevelThickness: .035, bevelSegments: 3, curveSegments: 20 }); geo.rotateY(-.42 + .1 * Math.sin(i * 3.3));
        var P = geo.attributes.position, U = geo.attributes.uv; for (k = 0; k < P.count; k++) U.setXY(k, (P.getX(k) + x) / (L + 2.4) + .5, (P.getY(k) + alto) / ALT + .5);
        var g = new T.Group(), m = new T.Mesh(geo, c.mat), z = -.35 * (i % 2); m.position.y = -.75; g.position.set(x, alto + .75, z);
        var ga = new T.Mesh(new T.TorusGeometry(.13, .03, 8, 24, 4.6), c.gan); ga.position.set(0, -.98, .05); ga.rotation.z = -.8; g.add(ga);
        var fi = new T.Mesh(new T.CylinderGeometry(.03, .03, .9, 8), c.gan); fi.position.set(0, -.4, .05); g.add(fi); g.add(m); c.gruppo.add(g);
        c.strisce.push({ g: g, m: m, x: x, w: w, alto: alto, h: h, c: new Float32Array(NC), f: i * 1.7 });
      }
      g2.fillStyle = '#000'; if (!c.reduce && c.fase < 2) { g2.fillRect(0, 0, 1024, 512); c.tex.needsUpdate = true; }
    },
    muovi: function (c, dt) {
      var L = c.L, S = c.strisce, i, j, o; if (c.reduce) return;
      function di(f) { c.fase = f; c.att = 0; if (stato) stato.textContent = FASI[Math.max(0, Math.min(3, f))]; }
      if (c.fase < 0) di(0);
      c.att += dt; c.up.uT.value = c.t;
      if (c.fase === 0 && c.att > .7) di(1);
      if (c.fase <= 1) {
        /* chi muove la pistola? */
        var libera = c.t - c.mano > 1.6;
        if (libera) {
          var pegg = null, min = 9; for (i = 0; i < S.length; i++) { o = S[i]; var m = 0; for (j = 0; j < NC; j++) m += Math.min(1, o.c[j]); m /= NC; if (m < .8) { pegg = o; break; } if (m < min) { min = m; pegg = o; } }
          var y1 = pegg.alto - .1, y2 = pegg.alto - pegg.h + .1; c.bersaglio.x = pegg.x; c.bersaglio.y += c.verso * dt * 11; if (c.bersaglio.y > y1) { c.bersaglio.y = y1; c.verso = -1; } if (c.bersaglio.y < y2) { c.bersaglio.y = y2; c.verso = 1; }
        }
        var k = 1 - Math.exp(-dt * (libera ? 9 : 16)); c.mira.lerp(c.bersaglio, k);
        var R = c.stretto ? 1.05 : 1.45, sotto = false;
        for (i = 0; i < S.length; i++) { o = S[i]; if (Math.abs(o.x - c.mira.x) < o.w / 2 + R * .5) for (j = 0; j < NC; j++) { var cy = o.alto - (j + .5) / NC * o.h, q = Math.hypot((o.x - c.mira.x) * .8, cy - c.mira.y) / R; if (q < 1) { sotto = true; o.c[j] += (1 - q) * dt * 6; } } }
        if (c.fase === 1 && sotto) {
          var px = (c.mira.x / (L + 2.4) + .5) * 1024, py = (.5 - c.mira.y / ALT) * 512, rx = R * 1.25 / (L + 2.4) * 1024, ry = R * 1.25 / ALT * 512;
          g2.globalAlpha = Math.min(1, dt * 11); g2.save(); g2.translate(px, py); g2.drawImage(pen, -rx, -ry, rx * 2, ry * 2); g2.restore(); c.tex.needsUpdate = true;
        }
        var fatti = 0; for (i = 0; i < S.length; i++) for (j = 0; j < NC; j++) fatti += Math.min(1, S[i].c[j]);
        if (c.fase === 1 && fatti / (S.length * NC) > .93) { di(2); g2.globalAlpha = 1; }
      }
      if (c.fase === 2) {
        if (c.att < 1) { g2.globalAlpha = dt * 2.4; g2.fillStyle = '#fff'; g2.fillRect(0, 0, 1024, 512); c.tex.needsUpdate = true; }
        var e = Math.max(0, c.att - .5) / 3; c.u.uFuso.value = -.15 + e * 1.35; c.u.uCaldo.value = Math.min(1, e * 6) * Math.min(1, Math.max(0, (1.05 - e) * 6)); if (e >= 1.05) di(3);
      }
      /* cambio colore: la catena porta via i pezzi finiti e ne porta di nuovi */
      if (c.fase === 4) {
        var D = L + 4, x0 = c.gruppo.position.x, T1 = .85, T2 = 1.15;
        if (c.att < T1) { var a = c.att / T1; c.gruppo.position.x = D * a * a * a; }
        else { if (!c.scambio) { c.scambio = true; c.u.uTinta.value.set(c.nuovo); c.u.uFuso.value = -.2; g2.globalAlpha = 1; g2.fillStyle = '#000'; g2.fillRect(0, 0, 1024, 512); c.tex.needsUpdate = true; S.forEach(function (o) { o.c.fill(0); }); x0 = -D; }
          var b = Math.min(1, (c.att - T1) / T2); c.gruppo.position.x = -D * Math.pow(1 - b, 4); if (b === 1) { c.scambio = false; c.gruppo.position.x = 0; di(0); c.att = .5; } }
        c.vel += ((c.gruppo.position.x - x0) / dt * .012 - c.vel) * Math.min(1, dt * 7);
      } else c.vel *= Math.exp(-dt * 2.5);
      for (i = 0; i < S.length; i++) { o = S[i]; o.g.rotation.z = Math.sin(c.t * 1.1 + o.f) * .006 - Math.max(-.22, Math.min(.22, c.vel)) + Math.sin(c.t * 5 + o.f) * .25 * Math.min(.2, Math.abs(c.vel)); o.g.rotation.y = Math.sin(c.t * .7 + o.f) * .035; }
      /* pistola e granelli */
      var lav = c.fase <= 1, pz = c.stretto ? 2 : 2.6; c.punta.set(c.mira.x + (c.stretto ? .5 : 1.1), c.mira.y - .85, pz);
      if (!lav) c.punta.set(c.pistola.position.x * .2 + L * .62, -ALT * .62, 3);
      c.pistola.position.lerp(c.punta, 1 - Math.exp(-dt * (lav ? 14 : 2.6)));
      var v = c.mira.clone().sub(c.pistola.position).normalize(); c.pistola.quaternion.slerp(new c.T.Quaternion().setFromUnitVectors(new c.T.Vector3(0, 1, 0), v), 1 - Math.exp(-dt * 12));
      if (c.fase === 1) {
        var n = Math.min(60, Math.round(c.N * dt * 1.05)), R2 = c.stretto ? 1 : 1.4, i0 = c.k;
        for (i = 0; i < n; i++) { j = c.k; c.k = (c.k + 1) % c.N; var an = Math.random() * 6.283, ra = Math.sqrt(Math.random()) * R2;
          c.da[j * 3] = c.pistola.position.x + v.x * .1; c.da[j * 3 + 1] = c.pistola.position.y + v.y * .1; c.da[j * 3 + 2] = c.pistola.position.z + v.z * .1;
          var tx = c.mira.x + Math.cos(an) * ra, ty = c.mira.y + Math.sin(an) * ra, vic = null, dm = 9; for (var z = 0; z < S.length; z++) { var dd = Math.abs(S[z].x - tx) - S[z].w / 2; if (dd < dm && ty < S[z].alto + .3 && ty > S[z].alto - S[z].h - .5) { dm = dd; vic = S[z]; } }
          if (vic) { ty = Math.max(vic.alto - vic.h, Math.min(vic.alto, ty)); }   /* la carica attira i granelli sul pezzo più vicino */
          c.a[j * 3] = tx; c.a[j * 3 + 1] = vic ? ty : ty - 1.2; c.a[j * 3 + 2] = vic ? .1 : -1.5; c.vita[j * 2] = c.t; c.vita[j * 2 + 1] = .45 + Math.random() * .5 + (vic ? 0 : .7); }
        ['position', 'meta', 'vita'].forEach(function (k) { c.geo.attributes[k].needsUpdate = true; });
      }
    }
  });
})();
