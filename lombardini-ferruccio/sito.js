/* Apertura: una pressa con stampo progressivo. A ogni colpo il nastro avanza di un passo e ogni stazione
   forma un po' di più il pezzo; l'ultimo cade nella pila. Il colpo lo dà chi guarda, oppure la pressa da sola. */
(function () {
  'use strict';
  var d = document, tela = d.querySelector('[data-pressa]'), colpo = d.querySelector('[data-colpo]'), conta = d.querySelector('[data-colpi]'), titolo = d.querySelector('[data-batte]');
  var scelte = Array.prototype.slice.call(d.querySelectorAll('[data-pezzo]'));

  /* Prima e dopo: le due foto si scoprono con il cursore */
  Array.prototype.forEach.call(d.querySelectorAll('[data-confronto]'), function (b) { var r = b.querySelector('input'); function s() { b.style.setProperty('--x', r.value + '%'); } r.addEventListener('input', s); s(); });
  scelte.forEach(function (b, i) { b.addEventListener('click', function () { scelte.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); if (window.cambiaPezzo) window.cambiaPezzo(i); }); });

  if (!window.Scena3D || !tela) return;
  var M = Math, NP = 160, PASSO = 2.5, MAX = 9;
  function ss(a, b, x) { x = M.max(0, M.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  function cupola(u, r, h) { var q = M.min(1, u / r); return h * (M.sqrt(M.max(0, 1.35 - q * q)) - M.sqrt(.35)) / (M.sqrt(1.35) - M.sqrt(.35)); }
  /* profili: per ogni stadio, u da 0 (centro) a 1 (bordo) restituisce raggio e altezza */
  var PEZZI = [
    function (k, u) { var h = [0, cupola(u, .6, .3) * (u < .6), 0, 0][M.min(k, 1)] || 0; if (k >= 2) h = cupola(u, .48, .42) * (u < .48 ? 1 : 0) + .3 * ss(.56, .61, u) * (1 - ss(.84, .9, u)) + (k >= 3 ? .07 * ss(.965, 1, u) : 0); return [u * (k > 2 ? .985 : 1 - .005 * k), h]; },
    function (k, u) { var H = [0, .3, .68, .92][k], R = [1, .985, .95, .93][k]; if (k < 3) return [u * R, u < .86 ? H * M.sqrt(M.max(0, 1 - M.pow(u / .86, 2))) : 0]; var v = u / .84; return u < .84 ? [.87 * M.sin(v * M.PI / 2), .28 + .72 * M.cos(v * M.PI / 2)] : [.87 + .03 * ss(.84, .86, u), .28 * (1 - (u - .84) / .16)]; },
    function (k, u) { if (!k) return [u, 0]; var R = [1, .74, .55, .46][k], H = [0, .5, 1.05, 1.55][k], fl = k === 3 ? 0 : [1, 1, .9][k], a = .36, b = .46, c = k === 3 ? 1 : .8, r = .13; if (u < a) return [u / a * (R - r), H]; if (u < b) { var t = (u - a) / (b - a) * M.PI / 2; return [R - r + r * M.sin(t), H - r + r * M.cos(t)]; } if (u < c) return [R + (k === 3 ? .02 * ss(.9, 1, u) : 0), (H - r) * (1 - (u - b) / (c - b))]; return [R + (fl - R) * (u - c) / (1 - c), 0]; }
  ];
  function tabella(p) { var a = new Float32Array(NP * 4 * 4); for (var k = 0; k < 4; k++) for (var i = 0; i < NP; i++) { var q = PEZZI[p](k, i / (NP - 1)); a[(k * NP + i) * 4] = q[0]; a[(k * NP + i) * 4 + 1] = q[1]; } return a; }
  var METALLI = [['#d2d8da', .33], ['#e2e7ea', .24], ['#e8804f', .24]];

  Scena3D(tela, {
    fov: 26, luce: 1.0, ombre: true,
    studio: { alto: '#dff1fb', basso: '#1f6f9f', luci: [['#ffffff', 6, -6, 8, 5, 6, 3, .1], ['#ffffff', 4, 9, 4, 2, 1.5, 8, .1], ['#ffffff', 3, 0, 3, 11, 12, 1, .1], ['#0d2436', 1, -2, 6, 10, 6, 1.6, .1], ['#0d2436', 1, 6, 9, -5, 6, 2, .1]] },
    crea: function (c) {
      var T = c.T, s = c.scena; c.tab = PEZZI.map(function (_, i) { var t = new T.DataTexture(tabella(i), NP, 4, T.RGBAFormat, T.FloatType); t.needsUpdate = true; return t; });
      c.u = { uP: { value: c.tab[0] }, uFori: { value: 1 } };
      var leg = 'uniform sampler2D uP;uniform float uS;vec2 pf(float u){float x=clamp(u,0.,1.)*' + (NP - 1) + '.;int i=int(floor(x)),j=min(i+1,' + (NP - 1) + ');float k=clamp(uS,0.,3.);int a=int(floor(k)),b=min(a+1,3);vec2 p=mix(texelFetch(uP,ivec2(i,a),0).xy,texelFetch(uP,ivec2(j,a),0).xy,fract(x)),q=mix(texelFetch(uP,ivec2(i,b),0).xy,texelFetch(uP,ivec2(j,b),0).xy,fract(x));return mix(p,q,fract(k));}';
      function metallo(st) {
        var m = new T.MeshPhysicalMaterial({ metalness: 1, side: T.DoubleSide }); m.userData.s = { value: st };
        m.onBeforeCompile = function (o) { Object.assign(o.uniforms, c.u, { uS: m.userData.s });
          o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vU;varying vec2 vXZ;' + leg).replace('#include <beginnormal_vertex>', 'float uu=position.y;vec2 e2=vec2(cos(position.x),sin(position.x));vec2 pa=pf(uu-.007),pb=pf(uu+.007);vec2 tt=pb-pa;vec3 objectNormal=normalize(vec3(-tt.y*e2.x,max(tt.x,1e-4),-tt.y*e2.y));').replace('#include <begin_vertex>', 'vec2 pq=pf(uu)*1.09;vec3 transformed=vec3(pq.x*e2.x,pq.y,pq.x*e2.y);vU=vec2(position.x,uu);vXZ=transformed.xz;');
          o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vU;varying vec2 vXZ;uniform float uFori,uS;').replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\nif(uFori>.5&&uS>2.4){float a=mod(vU.x+.5236,1.0472)-.5236;float r=vU.y*1.07;vec2 p=vec2(r*cos(a)-.775,r*sin(a));if(length(p)<.088*smoothstep(2.4,2.6,uS)||r<.13)discard;}'); };
        return m;
      }
      function profonda(m) { var q = new T.MeshBasicMaterial(); q.colorWrite = false; return q; }
      /* disco: griglia polare (angolo, u) */
      var g = c.gd = new T.BufferGeometry(), ps = [], ix = [], NA = 72, i, j; for (i = 0; i <= NP - 1; i++) for (j = 0; j <= NA; j++) ps.push(j / NA * M.PI * 2, i / (NP - 1), 0); for (i = 0; i < NP - 1; i++) for (j = 0; j < NA; j++) { var k = i * (NA + 1) + j; ix.push(k, k + 1, k + NA + 1, k + 1, k + NA + 2, k + NA + 1); }
      g.setAttribute('position', new T.Float32BufferAttribute(ps, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(new Float32Array(ps.length), 3)); g.setIndex(ix); g.boundingSphere = null;
      /* il nastro: un passo con il foro tondo */
      var sh = new T.Shape(); sh.moveTo(-PASSO / 2, -1.42); sh.lineTo(PASSO / 2, -1.42); sh.lineTo(PASSO / 2, 1.42); sh.lineTo(-PASSO / 2, 1.42); var fo = new T.Path(); fo.absarc(0, 0, 1.1, 0, M.PI * 2, true); sh.holes.push(fo); [[-1, 1.24], [-1, -1.24]].forEach(function (p) { var f = new T.Path(); f.absarc(p[0] * 1.25 + .28, p[1], .075, 0, M.PI * 2, true); sh.holes.push(f); });
      var gn = new T.ExtrudeGeometry(sh, { depth: .035, bevelEnabled: false, curveSegments: 40 }); gn.rotateX(-M.PI / 2); gn.translate(0, -.02, 0);
      c.mn = new T.MeshStandardMaterial({ metalness: 1 }); c.nastro = new T.Group(); s.add(c.nastro); c.seg = [];
      function disco(st) { var m = new T.Mesh(g, metallo(st)); m.frustumCulled = false; m.receiveShadow = true; var om = new T.Mesh(new T.CylinderGeometry(1.0, 1.05, .22, 40), profonda()); om.position.y = .1; om.castShadow = true; m.add(om); m.userData.om = om; return m; }
      for (i = -7; i <= 4; i++) { var gr = new T.Group(), n = new T.Mesh(gn, c.mn); n.castShadow = n.receiveShadow = true; gr.add(n); var di = disco(M.max(0, M.min(3, i))); gr.add(di); c.nastro.add(gr); c.seg.push({ g: gr, d: di, i: i }); }
      c.pila = []; for (i = 0; i < MAX + 1; i++) { di = disco(3); di.visible = false; s.add(di); c.pila.push({ m: di, t: -1 }); } c.np = 0;
      /* pressa */
      var blu = new T.MeshPhysicalMaterial({ color: '#f2f7fa', metalness: 0, roughness: .42, clearcoat: .5, clearcoatRoughness: .3 }), acc = new T.MeshStandardMaterial({ color: '#a7b1b7', metalness: 1, roughness: .3 }), scu = new T.MeshStandardMaterial({ color: '#2a3a45', metalness: .85, roughness: .42 }), bia = new T.MeshPhysicalMaterial({ color: '#e4372b', roughness: .4, clearcoat: .5 });
      function scat(p, w, h, z, x, y, zz, m, r) { var o = new T.Mesh(new T.RoundedBoxGeometry(w, h, z, 3, r || .07), m); o.position.set(x, y, zz); o.castShadow = o.receiveShadow = true; p.add(o); return o; }
      var P = c.press = new T.Group(); s.add(P); c.maz = new T.Group(); P.add(c.maz); var CX = PASSO;
      scat(c.maz, 8.3, 4.4, 3.7, CX, 4.75, 0, blu, .16); scat(c.maz, 8.32, .2, 3.72, CX, 3.1, 0, bia, .05); scat(c.maz, 7.9, .5, 3.4, CX, 2.35, 0, acc); for (i = 0; i < 3; i++) { var ci = new T.Mesh(new T.CylinderGeometry(1.16, 1.16, 1.9, 56), acc); ci.position.set(i * PASSO, 1.2, 0); ci.castShadow = true; c.maz.add(ci); var an = new T.Mesh(new T.CylinderGeometry(1.24, 1.24, .16, 56), scu); an.position.set(i * PASSO, .34, 0); c.maz.add(an); }
      [[-1.55, 1.5], [PASSO * 2 + 1.55, 1.5], [-1.55, -1.5], [PASSO * 2 + 1.55, -1.5]].forEach(function (q) { var o = new T.Mesh(new T.CylinderGeometry(.15, .15, 6, 24), new T.MeshStandardMaterial({ color: '#e8eef1', metalness: 1, roughness: .12 })); o.position.set(q[0], 2, q[1]); o.castShadow = true; P.add(o); });
      scat(P, 8.4, .5, 3.7, CX, -.32, 0, acc); scat(P, 9.2, 1.62, 4.3, CX, -1.4, 0, blu, .16); scat(P, 9.22, .2, 4.32, CX, -.85, 0, bia, .05);
      /* il nome sul basamento */
      var tc = d.createElement('canvas'), tg = tc.getContext('2d'), tt = new T.CanvasTexture(tc); tc.width = 1536; tc.height = 384; tt.colorSpace = T.SRGBColorSpace; tt.anisotropy = 4;
      var camp = new Image(); function scrivi() { tg.clearRect(0, 0, 1536, 384); tg.fillStyle = '#0a7fc4'; tg.textBaseline = 'middle'; if (camp.complete && camp.naturalWidth) tg.drawImage(camp, 20, 20, 279, 344); tg.font = '800 122px Unbounded, sans-serif'; if ('letterSpacing' in tg) tg.letterSpacing = '-7px'; tg.fillText('Lombardini', 350, 130); tg.fillText('Ferruccio', 350, 270); tt.needsUpdate = true; if (c.reduce && c.maz) c.passo(.001); }
      camp.onload = scrivi; camp.src = 'img/campana-blu.png'; if (d.fonts) d.fonts.load('800 100px Unbounded').then(scrivi, scrivi);
      var ta = new T.Mesh(new T.PlaneGeometry(4, 1), new T.MeshBasicMaterial({ map: tt, transparent: true, toneMapped: false })); ta.position.set(CX - 1.95, -1.6, 2.17); P.add(ta);
      /* piano del nastro a sinistra e pavimento */
      for (i = 0; i < 7; i++) { var ro = new T.Mesh(new T.CylinderGeometry(.16, .16, 3.2, 24), acc); ro.rotation.x = M.PI / 2; ro.position.set(-2.9 - i * 1.5, -.23, 0); ro.castShadow = true; s.add(ro); }
      scat(s, 12, .22, .24, -8.2, -.5, 1.55, scu); scat(s, 12, .22, .24, -8.2, -.5, -1.55, scu);
      var pv = new T.Mesh(new T.PlaneGeometry(90, 50), new T.ShadowMaterial({ color: '#04304d', opacity: .34 })); pv.rotation.x = -M.PI / 2; pv.position.y = -2.2; pv.receiveShadow = true; s.add(pv);
      var l = new T.DirectionalLight('#ffffff', 2); l.position.set(-7, 13, 9); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 4; l.shadow.bias = -.0005; l.shadow.normalBias = .03; var ca = l.shadow.camera; ca.left = -15; ca.right = 13; ca.top = 11; ca.bottom = -11; ca.far = 40; s.add(l);

      c.pz = 0; function pezzo(i) { c.pz = i; c.u.uP.value = c.tab[i]; c.u.uFori.value = i === 0 ? 1 : 0; var a = METALLI[i]; c.mn.color.set(a[0]); c.mn.roughness = a[1]; c.scena.traverse(function (o) { if (o.material && o.material.userData.s) { o.material.color.set(a[0]); o.material.roughness = a[1]; } }); c.passoPila = [.12, .16, .3][i]; if (i === 2) c.passoPila = 0; }
      window.cambiaPezzo = function (i) { pezzo(i); c.pila.forEach(function (p) { p.t = -1; p.m.visible = false; }); c.np = 0; if (c.reduce) c.passo(.01); };
      pezzo(0);
      c.fase = 'pausa'; c.att = 0; c.maz.position.y = 1.95; c.n = 0; c.scossa = 0; c.premo = false; c.auto = 1; c.av = 0; c.mx = c.my = 0;
      function giu(e) { if (e.type === 'pointerdown' && e.button) return; c.premo = true; c.chiede = true; c.auto = 6; } function su() { c.premo = false; }
      colpo.addEventListener('pointerdown', giu); colpo.addEventListener('click', function (e) { if (!e.detail) { c.chiede = true; c.auto = 6; } }); tela.addEventListener('pointerdown', giu); ['pointerup', 'pointercancel', 'blur'].forEach(function (n) { addEventListener(n, su); }); colpo.addEventListener('contextmenu', function (e) { e.preventDefault(); });
      addEventListener('pointermove', function (e) { c.mx = e.clientX / innerWidth - .5; c.my = e.clientY / innerHeight - .5; }, { passive: true });
      if (c.reduce) { colpo.addEventListener('click', function () { c.n++; conta.textContent = c.n; conta.nextSibling.textContent = c.n === 1 ? 'colpo' : 'colpi'; }); }
    },
    inquadra: function (c) {
      var a = c.cam.aspect, z = c.stretto ? 25 : M.max(22, 36.5 / a); c.base = c.stretto ? [6.5, 9.5, z, 2.5, .55] : [2.2, 6.8, z, -1.05 + M.max(0, 1.6 - a) * 1.5, 1.0];
    },
    muovi: function (c, dt) {
      var y0 = 1.95, i; c.att += dt; c.auto -= dt;
      if (c.reduce) { c.maz.position.y = y0; }
      else if (c.fase === 'pausa') { if (c.chiede || c.premo || c.auto <= 0) { c.chiede = false; c.fase = 'giu'; c.att = 0; if (c.auto <= 0) c.auto = 2.3; } }
      else if (c.fase === 'giu') { var q = M.min(1, c.att / .17); c.maz.position.y = y0 * (1 - q * q); for (i = 0; i < c.seg.length; i++) { var g = c.seg[i]; if (g.i >= 0 && g.i <= 2) g.d.material.userData.s.value = g.i + ss(.6, 1, q); }
        if (q === 1) { c.fase = 'fermo'; c.att = 0; c.scossa = 1; c.n++; conta.textContent = c.n; conta.nextSibling.textContent = c.n === 1 ? 'colpo' : 'colpi'; titolo.classList.remove('colpo'); void titolo.offsetWidth; titolo.classList.add('colpo'); if (navigator.vibrate && c.premo) try { navigator.vibrate(18); } catch (e) {} } }
      else if (c.fase === 'fermo') { if (c.att > .07) { c.fase = 'su'; c.att = 0; } }
      else if (c.fase === 'su') { q = M.min(1, c.att / .34); c.maz.position.y = y0 * (1 - M.pow(1 - q, 3)); if (c.att > .16) { c.av = M.min(1, (c.att - .16) / .34); }
        if (c.av > .02 && !c.preso) { c.preso = true; for (i = 0; i < c.seg.length; i++) if (c.seg[i].i === 2) { c.seg[i].d.visible = false; } var p = c.pila[c.np % c.pila.length]; if (c.np && c.np % MAX === 0) c.pila.forEach(function (x) { if (x !== p) { x.via = 1; } }); p.t = 0; p.via = 0; p.m.visible = true; p.k = c.np % MAX; c.np++; }
        if (c.av >= 1) { c.fase = 'pausa'; c.av = 0; c.preso = false; for (i = 0; i < c.seg.length; i++) { g = c.seg[i]; g.i++; if (g.i > 4) { g.i = -7; g.d.visible = true; g.d.material.userData.s.value = 0; } } } }
      var e = c.av, em = e * e * (3 - 2 * e);
      for (i = 0; i < c.seg.length; i++) { g = c.seg[i]; g.g.position.x = (g.i + em) * PASSO; g.g.position.y = .02 * c.scossa * M.sin(c.t * 70 + g.i) * (g.i < 0 ? 2.2 : .6); if (c.reduce) { g.d.material.userData.s.value = M.max(0, M.min(3, g.i)); g.d.visible = g.i < 3; } }
      /* la pila davanti */
      for (i = 0; i < c.pila.length; i++) { var o = c.pila[i]; if (o.t < 0) continue; o.t += dt; var u = M.min(1, o.t / .55), k = o.k, dx, dz, dy, inc = 0; if (c.pz === 2) { dx = 3.7 + (k % 3) * 1.15 + (M.floor(k / 3) % 2) * .5; dz = 3.5 + M.floor(k / 3) * 1.05; dy = -2.2; } else { dx = 5.0 + M.sin(k * 5.1) * .03; dz = 4.3; dy = -2.2 + k * c.passoPila; }
        var x0 = 2 * PASSO, f = 1 - M.pow(1 - u, 2); o.m.position.set(x0 + (dx - x0) * f, .05 + (dy - .05) * u * u + 1.7 * M.sin(u * M.PI) * (1 - u * .4), dz * f); o.m.rotation.set(M.sin(u * M.PI) * .9, k * 1.3, -M.sin(u * M.PI) * .4);
        if (o.via) { o.via += dt * 2.2; o.m.position.x += M.pow(o.via - 1, 2) * 9; if (o.via > 2.6) { o.t = -1; o.via = 0; o.m.visible = false; } } }
      c.scossa *= M.exp(-dt * 8.5); var b = c.base, sc = c.reduce ? 0 : c.scossa; c.cam.position.set(b[0] + c.mx * 1.6, b[1] - c.my * 1.0 + sc * .1 * M.sin(c.t * 95), b[2]); c.cam.lookAt(b[3], b[4] + sc * .1 * M.sin(c.t * 88 + 1), 0);
    }
  });
})();
