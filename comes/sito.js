/* CO.ME.S. Uno scambiatore a fascio tubiero vero, fatto pezzo per pezzo: scorrendo si apre il mantello, si vedono tubi e diaframmi,
   e la pagina passa dal caldo al freddo come il fluido. Sotto, le altre macchine che costruiscono e il cerchio da quattro metri in scala. */
(function () {
  'use strict';
  var d = document, T = window.THREE, Palco = window.Palco, PI = Math.PI;
  var $ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-scambio]'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Diametro in scala accanto a una porta alta 2,10 */
  (function () {
    var c = d.getElementById('diametro'), giro = d.querySelector('[data-cerchio]'), n = d.querySelector('[data-mm]'), quota = d.querySelector('[data-quota]'), toccato = false;
    if (!c) return;
    function fai() { var v = +c.value; n.textContent = v.toLocaleString('it-IT', { useGrouping: 'always' }); giro.setAttribute('r', v / 2); giro.setAttribute('cy', -v / 2); quota.setAttribute('d', 'M' + (2300 - v / 2) + ' 170H' + (2300 + v / 2)); }
    c.addEventListener('input', function () { toccato = true; fai(); });
    fai();
    if (window.gsap && !matchMedia('(prefers-reduced-motion: reduce)').matches) { c.value = 600; fai(); var o = { v: 600 }; gsap.to(o, { v: 4000, duration: 2, ease: 'power3.inOut', scrollTrigger: { trigger: c.closest('section'), start: 'top 40%', once: true }, onUpdate: function () { if (!toccato) { c.value = o.v; fai(); } } }); }
  })();

  if (!T) return;
  var L = Palco.liscio, mix = Palco.mix, CALDO = new T.Color('#d9420e'), FREDDO = new T.Color('#1546d6');
  var sat = Palco.satinato(1, .35);
  function acciaio(o) { return new T.MeshPhysicalMaterial(Object.assign({ color: '#d3d7da', metalness: 1, roughness: .34, roughnessMap: sat }, o || {})); }
  function cil(r, l, m, seg) { var x = new T.Mesh(new T.CylinderGeometry(r, r, l, seg || 72), m); x.rotation.z = PI / 2; return x; }
  /* Corona di bulloni attorno a una flangia, asse x */
  function bulloni(x, R, n, m, lung, r) { var g = new T.InstancedMesh(new T.CylinderGeometry(r || .062, r || .062, lung, 6), m, n), M = new T.Matrix4(), q = new T.Quaternion().setFromEuler(new T.Euler(0, 0, PI / 2)), s = new T.Vector3(1, 1, 1); for (var i = 0; i < n; i++) { var a = (i + .5) / n * PI * 2; M.compose(new T.Vector3(x, Math.cos(a) * R, Math.sin(a) * R), q, s); g.setMatrixAt(i, M); } return g; }
  /* Bocchello con flangia, asse y verso l'alto */
  function bocchello(r, l, m, ms) { var g = new T.Group(), p = new T.Mesh(new T.CylinderGeometry(r, r, l, 40, 1, true), m), f = new T.Mesh(new T.CylinderGeometry(r * 1.62, r * 1.62, .1, 48), m), b = new T.Mesh(new T.CylinderGeometry(r * .8, r * .8, .012, 40), ms); p.position.y = l / 2; f.position.y = l; b.position.y = l + .051; g.add(p, f, b);
    var bb = new T.InstancedMesh(new T.CylinderGeometry(.034, .034, .2, 6), m, 8), M = new T.Matrix4(); for (var i = 0; i < 8; i++) { var a = (i + .5) / 8 * PI * 2; M.makeTranslation(Math.cos(a) * r * 1.33, l, Math.sin(a) * r * 1.33); bb.setMatrixAt(i, M); } g.add(bb); return g; }
  function fondo(r, h, seg) { var p = [], i; for (i = 0; i <= 24; i++) { var a = i / 24 * PI / 2; p.push(new T.Vector2(Math.cos(a) * r, Math.sin(a) * h)); } p[24].x = 0; return new T.LatheGeometry(p, seg || 72); }

  /* ---------- Lo scambiatore ---------- */
  (function () {
    var P = Palco(hero, { fov: 24, ambiente: 1.05, sole: 2.6, ombra: 5.4, dove: [-4, 8, 5], studio: { muro: '#b9b3b0', forza: 1, terra: '#8a6a5c' } }); if (!P) return;
    P.r.localClippingEnabled = true; P.scena.background = new T.Color().copy(CALDO);
    var S = new T.Group(), m = acciaio(), scuro = new T.MeshStandardMaterial({ color: '#24201f', roughness: .8, side: T.DoubleSide }), X0 = -2.9, X1 = 2.9;
    /* tre piani: si toglie solo lo spicchio davanti e in alto, fino alla quota che avanza con lo scroll */
    var loc = [new T.Plane(new T.Vector3(0, 0, -1), 0), new T.Plane(new T.Vector3(0, -1, 0), -.12), new T.Plane(new T.Vector3(1, 0, 0), 0)], piani = loc.map(function (p) { return p.clone(); });
    var guscio = acciaio({ side: T.DoubleSide, clippingPlanes: piani, clipIntersection: true, clipShadows: true });
    var gg = [new T.CylinderGeometry(1, 1, X1 - X0, 96, 1, true), new T.CylinderGeometry(.955, .955, X1 - X0, 96, 1, true)].map(function (g) { var x = new T.Mesh(g, guscio); x.rotation.z = PI / 2; S.add(x); return x; });
    /* spessore della lamiera lungo il taglio */
    var labbro = new T.MeshStandardMaterial({ color: '#f4f6f7', metalness: .6, roughness: .3 }), l1 = new T.Mesh(new T.BoxGeometry(1, .05, .012), labbro), l2 = new T.Mesh(new T.BoxGeometry(1, .012, .05), labbro); S.add(l1, l2);
    /* piastre tubiere, flange, testate */
    [X0, X1].forEach(function (x, k) {
      var v = k ? 1 : -1; [[x + v * .0, .15], [x + v * .19, .15]].forEach(function (q) { var f = cil(1.27, q[1], m, 96); f.position.x = q[0]; S.add(f); });
      S.add(bulloni(x + v * .095, 1.15, 28, m, .56));
    });
    var canale = cil(1, 1, m, 96); canale.position.x = X0 - .72; S.add(canale); var fl = cil(1.27, .13, m, 96); fl.position.x = X0 - 1.2; S.add(fl); S.add(bulloni(X0 - 1.24, 1.15, 28, m, .36));
    var t1 = new T.Mesh(fondo(1, .46, 96), m); t1.rotation.z = PI / 2; t1.position.x = X0 - 1.26; S.add(t1);
    var cor = cil(1, .5, m, 96); cor.position.x = X1 + .48; S.add(cor); var t2 = new T.Mesh(fondo(1, .5, 96), m); t2.rotation.z = -PI / 2; t2.position.x = X1 + .72; S.add(t2);
    /* bocchelli */
    function bo(x, giu, r, l) { var b = bocchello(r, l, m, scuro); b.position.set(x, giu ? -.93 : .93, 0); if (giu) b.rotation.x = PI; S.add(b); }
    bo(X0 - .72, 0, .27, .62); bo(X0 - .72, 1, .27, .5); bo(2.2, 0, .3, .62); bo(-2.2, 1, .3, .5);
    /* tubi: colore dal caldo al freddo lungo l'asse, con bande luminose che scorrono */
    var gt = new T.CylinderGeometry(.066, .066, X1 - X0, 12, 24, true), col = [], c = new T.Color(), py = gt.attributes.position;
    for (var i = 0; i < py.count; i++) { var k = L(0, 1, py.getY(i) / (X1 - X0) + .5); c.lerpColors(new T.Color('#ff5a1e'), new T.Color('#2f7dff'), 1 - k); col.push(c.r, c.g, c.b); } gt.setAttribute('color', new T.BufferAttribute(new Float32Array(col), 3));
    var cv = d.createElement('canvas'); cv.width = 4; cv.height = 128; var x2 = cv.getContext('2d'), gr = x2.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, '#000'); gr.addColorStop(.5, '#000'); gr.addColorStop(.86, '#fff'); gr.addColorStop(1, '#000'); x2.fillStyle = gr; x2.fillRect(0, 0, 4, 128);
    var banda = new T.CanvasTexture(cv); banda.wrapS = banda.wrapT = T.RepeatWrapping; banda.repeat.set(1, 3);
    var mt = new T.MeshStandardMaterial({ vertexColors: true, metalness: .55, roughness: .3, emissive: '#ffffff', emissiveMap: banda, emissiveIntensity: .32 });
    var pos = [], passo = .186; for (var r = -5; r <= 5; r++) for (i = -6; i <= 6; i++) { var z = i * passo + (r % 2 ? passo / 2 : 0), y = r * passo * .866; if (Math.hypot(y, z) < .85) pos.push([y, z]); }
    var tubi = new T.InstancedMesh(gt, mt, pos.length), M = new T.Matrix4(), q = new T.Quaternion().setFromEuler(new T.Euler(0, 0, PI / 2)); pos.forEach(function (p, i) { M.compose(new T.Vector3(0, p[0], p[1]), q, new T.Vector3(1, 1, 1)); tubi.setMatrixAt(i, M); }); S.add(tubi);
    /* diaframmi segmentali, alternati */
    var dia = new T.MeshPhysicalMaterial({ color: '#c3c8cc', metalness: 1, roughness: .38, side: T.DoubleSide });
    for (i = 0; i < 6; i++) { var sh = new T.Shape(), a0 = Math.asin(.52); sh.absarc(0, 0, .94, -PI - a0, a0, false); sh.closePath(); var g = new T.ExtrudeGeometry(sh, { depth: .035, bevelEnabled: false, curveSegments: 48 }); g.rotateY(PI / 2); var b = new T.Mesh(g, dia); b.position.x = -2.1 + i * .84; if (i % 2) b.rotation.x = PI; S.add(b); }
    /* fluido nel mantello: sale e scende attorno ai diaframmi */
    var N = 900, s1 = new Float32Array(N * 3), k1 = new Float32Array(N * 3); for (i = 0; i < N * 3; i++) k1[i] = Math.random();
    var gp = new T.BufferGeometry(); gp.setAttribute('position', new T.BufferAttribute(s1, 3)); gp.setAttribute('k', new T.BufferAttribute(k1, 3));
    var mp = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: 0 }, a: { value: 0 }, q: { value: 1 }, lim: { value: 0 } },
      vertexShader: 'attribute vec3 k;uniform float t,q,lim;varying float c;varying float v;void main(){float e=fract(k.x+t*.045);float x=mix(2.6,-2.6,e);float y=sin((x+2.52)/.84*3.14159+1.57)*.72+(k.y-.5)*.36;float z=(k.z-.5)*1.5;z*=sqrt(max(0.,1.-y*y*.9));c=e;v=(1.-smoothstep(lim-.1,lim,x))*smoothstep(0.,.04,e)*(1.-smoothstep(.96,1.,e));gl_Position=projectionMatrix*modelViewMatrix*vec4(x,y,z,1.);gl_PointSize=q*(3.+k.z*4.)/gl_Position.w;}',
      fragmentShader: 'uniform float a;varying float c;varying float v;void main(){float r=length(gl_PointCoord-.5);if(r>.5)discard;vec3 o=mix(vec3(.62,.86,1.),vec3(1.,.78,.55),c);gl_FragColor=vec4(o,a*v*.9);}' });
    var fl2 = new T.Points(gp, mp); fl2.frustumCulled = false; S.add(fl2);
    /* selle */
    var base = new T.MeshStandardMaterial({ color: '#2c2624', roughness: .55, metalness: .3 });
    [-1.7, 1.7].forEach(function (x) { var sh = new T.Shape(); sh.moveTo(-.86, -1.62); sh.lineTo(.86, -1.62); sh.lineTo(.86, -.52); sh.absarc(0, 0, 1.005, -.54, -PI + .54, true); sh.closePath(); var g = new T.ExtrudeGeometry(sh, { depth: .22, bevelEnabled: false, curveSegments: 40 }); g.rotateY(PI / 2); var o = new T.Mesh(g, base); o.position.x = x - .11; S.add(o); var pi = new T.Mesh(new T.BoxGeometry(.5, .07, 2), base); pi.position.set(x, -1.64, 0); S.add(pi); });
    P.ombre(S); fl2.castShadow = false; P.scena.add(S); var terra = P.pavimento(-1.68, .3);

    var s = { q: 0, entra: 0 }; P.trascina(.9);
    P.quadro = function (t) {
      P.slancio(); var q = s.q, f = P.stretto, apri = L(.12, .42, q), fr = L(.42, .72, q), fuoco = L(.16, .42, q) * (1 - L(.78, 1, q) * .6);
      P.scena.background.copy(CALDO).lerp(FREDDO, fr); banda.offset.y = -t * .35;
      var X = mix(X0 - .02, X1 - .02, apri); loc[2].constant = -X;
      l1.scale.x = l2.scale.x = Math.max(.001, X - X0); l1.position.set((X + X0) / 2, .9775, 0); l2.position.set((X + X0) / 2, -.12, .985); l1.visible = l2.visible = apri > .01;
      S.rotation.set(P.inc * .6, mix(-.5, -.2, L(0, .4, q)) + fr * .75 + P.giro + Math.sin(t * .25) * .03 + (1 - s.entra) * -.9, 0); S.updateMatrixWorld(true);
      piani.forEach(function (p, i) { p.copy(loc[i]).applyMatrix4(S.matrixWorld); });
      mp.uniforms.t.value = t; mp.uniforms.a.value = L(.2, .4, q); mp.uniforms.lim.value = X; mp.uniforms.q.value = P.h * P.r.getPixelRatio() * .013;
      var dist = mix(f ? 29 : 15.4, f ? 19 : 11.2, fuoco) * (f ? 1 : Math.max(1, 1.62 / P.cam.aspect)), e = mix(.16, .3, fuoco), mx = f ? mix(-.6, -1.2 + q * 2.6, fuoco) : mix(.1, -1.2 + q * 2.3, fuoco);
      P.cam.position.set(mx, Math.sin(e) * dist, Math.cos(e) * dist); P.cam.lookAt(mx, 0, 0);
      P.sposta(f ? 0 : mix(.19, .08, fuoco), f ? mix(-.2, .1, L(.08, .24, q)) : mix(-.245, .13, L(.08, .24, q)));
    };
    P.pronto(); gsap.to(s, { entra: 1, duration: 2, ease: 'power3.out' });
    var passi = $('[data-passo]', hero), tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .5 } });
    tl.to(s, { q: 1, duration: 1 }, 0).to(passi[0], { autoAlpha: 0, y: -50, duration: .06 }, .07);
    [[.2, .44], [.62, 2]].forEach(function (z, k) { tl.fromTo(passi[k + 1], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, z[0]); if (z[1] < 1) tl.to(passi[k + 1], { autoAlpha: 0, y: -40, duration: .05 }, z[1]); });
    ScrollTrigger.refresh();
  })();

  /* ---------- Colonna, reattore, serbatoio, impianto ---------- */
  (function () {
    var box = d.querySelector('[data-macchine]'), P = Palco(box, { fov: 22, ambiente: 1.05, sole: 2.5, ombra: 4, dove: [-4, 8, 5], studio: { muro: '#c3c9ce', terra: '#a3abb2' } }); if (!P) return;
    var m = acciaio(), nero = new T.MeshStandardMaterial({ color: '#2b2f33', roughness: .6, metalness: .3 }), scuro = new T.MeshStandardMaterial({ color: '#15181a', roughness: .8 }), blu = new T.MeshPhysicalMaterial({ color: '#1546d6', roughness: .35, clearcoat: .6 }), ros = new T.MeshPhysicalMaterial({ color: '#d9420e', roughness: .35, clearcoat: .6 });
    function add(g, geo, mat, x, y, z) { var o = new T.Mesh(geo, mat); o.position.set(x || 0, y || 0, z || 0); g.add(o); return o; }
    function vaso(g, r, y0, y1, mat, h) { add(g, new T.CylinderGeometry(r, r, y1 - y0, 72), mat, 0, (y0 + y1) / 2); add(g, fondo(r, h || r * .5), mat, 0, y1); add(g, fondo(r, h || r * .5), mat, 0, y0).rotation.x = PI; }
    function cordone(g, r, y) { var o = add(g, new T.TorusGeometry(r, .009, 8, 90), m, 0, y); o.rotation.x = PI / 2; }
    function flangia(g, r, y) { [-.03, .03].forEach(function (k) { add(g, new T.CylinderGeometry(r * 1.16, r * 1.16, .05, 72), m, 0, y + k); }); var b = bulloni(0, r * 1.09, 24, m, .2, .02); b.rotation.z = PI / 2; b.position.y = y; g.add(b); }
    function lato(g, r, y, a, l, rr) { var b = bocchello(rr || .07, l || .22, m, scuro); b.rotation.set(0, 0, -PI / 2); var o = new T.Group(); o.add(b); b.position.x = r - .02; o.rotation.y = a; o.position.y = y; g.add(o); }
    function tubo(g, p, r, mat) { add(g, new T.TubeGeometry(new T.CatmullRomCurve3(p.map(function (q) { return new T.Vector3(q[0], q[1], q[2]); }), false, 'catmullrom', .12), 90, r, 16), mat); }
    function gamba(g, x, z, h, y) { add(g, new T.CylinderGeometry(.055, .055, h, 20), m, x, y + h / 2, z); add(g, new T.CylinderGeometry(.11, .11, .03, 24), m, x, y + .015, z); }
    var pezzi = {};
    /* Colonna di processo con scala e ballatoi */
    (function () { var g = new T.Group(), r = .36; vaso(g, r, -1.35, 1.45, m, .18); add(g, new T.CylinderGeometry(r * 1.0, r * 1.22, .5, 60, 1, true), nero, 0, -1.6); [-.9, -.2, .5, 1.1].forEach(function (y) { cordone(g, r + .002, y); }); flangia(g, r, .15); flangia(g, r, -.55);
      [[-.9, .4], [-.3, 2.2], [.45, -.8], [.9, 1.4], [1.25, 3]].forEach(function (q) { lato(g, r, q[0], q[1]); }); var t = bocchello(.09, .2, m, scuro); t.position.y = 1.6; g.add(t);
      [.4, 1.12].forEach(function (y) { add(g, new T.CylinderGeometry(.72, .72, .025, 48, 1, false, -1.2, 3.4), nero, 0, y); for (var i = 0; i < 8; i++) { var a = -1.2 + i * 3.4 / 7; add(g, new T.CylinderGeometry(.01, .01, .34, 8), ros, Math.sin(a) * .7, y + .17, Math.cos(a) * .7); } [.17, .34].forEach(function (h) { var o = add(g, new T.TorusGeometry(.7, .011, 8, 60, 3.4), ros, 0, y + h); o.rotation.set(-PI / 2, 0, -1.2 - PI / 2); }); });
      [-.1, .1].forEach(function (x) { add(g, new T.CylinderGeometry(.013, .013, 3.2, 8), ros, x, -.2, r + .14); }); for (var i = 0; i < 24; i++) { var o = add(g, new T.CylinderGeometry(.009, .009, .2, 8), ros, 0, -1.7 + i * .13, r + .14); o.rotation.z = PI / 2; } g.scale.setScalar(1.02); pezzi.colonna = g; })();
    /* Reattore con serpentina esterna e agitatore */
    (function () { var g = new T.Group(), r = .82; vaso(g, r, -.62, .62, m, .36); flangia(g, r, .66); for (var i = 0; i < 9; i++) { var o = add(g, new T.TorusGeometry(r + .005, .05, 14, 90), m, 0, -.56 + i * .13); o.rotation.x = PI / 2; }
      add(g, new T.CylinderGeometry(.16, .2, .24, 32), nero, 0, 1.13); add(g, new T.CylinderGeometry(.15, .15, .5, 40), blu, 0, 1.5); add(g, new T.CylinderGeometry(.165, .165, .05, 40), nero, 0, 1.77);
      [[.42, .3], [-.35, .45], [.1, -.52]].forEach(function (q) { var b = bocchello(.08, .28, m, scuro); b.position.set(q[0], .88, q[1]); g.add(b); }); var f = bocchello(.09, .24, m, scuro); f.rotation.x = PI; f.position.y = -.94; g.add(f); lato(g, r + .03, -.6, .9, .26); lato(g, r + .03, .48, -.4, .26);
      [0, 1, 2, 3].forEach(function (k) { var a = PI / 4 + k * PI / 2; gamba(g, Math.cos(a) * .78, Math.sin(a) * .78, 1.25, -1.86); }); pezzi.reattore = g; })();
    /* Serbatoio orizzontale */
    (function () { var g = new T.Group(), o = new T.Group(), r = .86; vaso(o, r, -1.35, 1.35, m, .38); [-.68, 0, .68].forEach(function (y) { cordone(o, r + .002, y); }); o.rotation.z = PI / 2; g.add(o); var pass = bocchello(.24, .22, m, m); pass.position.set(.1, .8, 0); g.add(pass); [-.8, .85].forEach(function (x) { var b = bocchello(.08, .3, m, scuro); b.position.set(x, .8, 0); g.add(b); }); var b = bocchello(.09, .25, m, scuro); b.rotation.x = PI; b.position.set(-.95, -.82, 0); g.add(b);
      [-.85, .85].forEach(function (x) { var sh = new T.Shape(); sh.moveTo(-.74, -1.36); sh.lineTo(.74, -1.36); sh.lineTo(.74, -.45); sh.absarc(0, 0, r + .004, -.55, -PI + .55, true); sh.closePath(); var q = new T.ExtrudeGeometry(sh, { depth: .16, bevelEnabled: false, curveSegments: 40 }); q.rotateY(PI / 2); add(g, q, nero, x - .08); add(g, new T.BoxGeometry(.4, .06, 1.7), nero, x, -1.38); }); g.position.y = .1; pezzi.serbatoio = g; })();
    /* Impianto preassemblato su telaio */
    (function () { var g = new T.Group(), tel = nero, Y = -1.5, a = 1.62, b = .8, H = 2.7; [-a, a].forEach(function (x) { [-b, b].forEach(function (z) { add(g, new T.BoxGeometry(.09, H, .09), tel, x, Y + H / 2, z); }); }); [Y, Y + 1.45, Y + H].forEach(function (y) { [-b, b].forEach(function (z) { add(g, new T.BoxGeometry(a * 2 + .09, .09, .09), tel, 0, y, z); }); [-a, a].forEach(function (x) { add(g, new T.BoxGeometry(.09, .09, b * 2), tel, x, y, 0); }); }); add(g, new T.BoxGeometry(a * 2, .02, b * 2), new T.MeshStandardMaterial({ color: '#8b9298', metalness: .8, roughness: .5 }), 0, Y + .05, 0);
      var v = new T.Group(); vaso(v, .48, -.55, .75, m, .22); flangia(v, .48, .6); v.position.set(-.95, Y + 1.2, 0); g.add(v); [0, 1, 2].forEach(function (k) { var q = k * PI * 2 / 3 + .5; gamba(g, -.95 + Math.cos(q) * .4, Math.sin(q) * .4, .75, Y + .05); });
      var sc = new T.Group(); vaso(sc, .27, -.85, .85, m, .13); flangia(sc, .27, .7); flangia(sc, .27, -.7); sc.rotation.z = PI / 2; sc.position.set(.62, Y + 1.85, 0); g.add(sc); var s2 = sc.clone(); s2.position.y = Y + 1.05; g.add(s2);
      var po = add(g, new T.CylinderGeometry(.17, .17, .5, 40), blu, .95, Y + .36, .25); po.rotation.z = PI / 2; var ch = add(g, new T.CylinderGeometry(.21, .21, .18, 40), nero, .58, Y + .36, .25); ch.rotation.z = PI / 2;
      tubo(g, [[-.95, Y + .4, 0], [-.95, Y + .2, .2], [.1, Y + .2, .25], [.5, Y + .36, .25]], .05, m); tubo(g, [[.58, Y + .55, .25], [.58, Y + .75, .5], [1.35, Y + .8, .5], [1.4, Y + 1.05, .3], [1.35, Y + 1.05, 0]], .05, ros); tubo(g, [[-.1, Y + 1.3, 0], [-.1, Y + 1.45, .3], [-.1, Y + 1.7, .3], [-.1, Y + 1.85, .1]], .05, ros); tubo(g, [[1.3, Y + 2.1, 0], [1.3, Y + 2.45, 0], [.2, Y + 2.5, 0], [-.95, Y + 2.5, 0], [-.95, Y + 2.1, 0]], .05, blu);
      add(g, new T.RoundedBoxGeometry(.5, .75, .2, 4, .02), new T.MeshStandardMaterial({ color: '#dfe3e6', roughness: .5 }), .1, Y + .75, b + .06); add(g, new T.BoxGeometry(.2, .13, .02), scuro, .1, Y + .92, b + .165); g.scale.setScalar(.96); pezzi.impianto = g; })();
    var ruota = new T.Group(), ora = 'colonna', st = {}; Object.keys(pezzi).forEach(function (k) { var o = new T.Group(); o.add(pezzi[k]); P.ombre(o); ruota.add(o); st[k] = { v: k === ora ? 1 : 0, o: o }; }); P.scena.add(ruota); P.pavimento(-1.88, .24);
    P.trascina(); var att = 0;
    P.quadro = function (t, dt) { P.slancio(); att += dt * .16; ruota.rotation.y = att + P.giro - .5; Object.keys(st).forEach(function (k) { var x = st[k]; x.o.visible = x.v > .02; x.o.scale.setScalar(.9 + .1 * x.v); x.o.position.y = (1 - x.v) * -5; }); var dist = P.stretto ? 14.5 : 11.6, e = .16 + P.inc; P.cam.position.set(0, Math.sin(e) * dist, Math.cos(e) * dist); P.cam.lookAt(0, -.05, 0); };
    var bt = $('[data-macchina]'); bt.forEach(function (b) { b.addEventListener('click', function () { if (b.dataset.macchina === ora) return; bt.forEach(function (z) { z.setAttribute('aria-pressed', z === b); }); var via = st[ora], qui = st[b.dataset.macchina]; ora = b.dataset.macchina; gsap.to(via, { v: 0, duration: .45, ease: 'power2.in', overwrite: true }); gsap.to(qui, { v: 1, duration: .8, delay: .25, ease: 'power3.out', overwrite: true }); }); });
    P.pronto();
  })();
})();
