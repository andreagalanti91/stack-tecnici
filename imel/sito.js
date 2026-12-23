/* IM.EL. Una casa in sezione: ogni impianto si disegna dentro i muri, dal quadro alla presa e dalla pompa al bagno.
   Scorrendo si passa dall'uno all'altro, poi viene sera e si accendono le luci. */
(function () {
  'use strict';
  var d = document, T = window.THREE, Palco = window.Palco, PI = Math.PI;
  var $ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-casa]'), barra = d.querySelector('.nav'), st = null;
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();
  /* I pulsanti portano al punto giusto della casa; senza scena 3D portano ai lavori */
  $('[data-vai]').forEach(function (b) { b.addEventListener('click', function () { if (st) scrollTo({ top: st.start + (st.end - st.start) * +b.dataset.vai, behavior: 'smooth' }); else d.getElementById('lavori').scrollIntoView(); }); });

  if (!T) return;
  var LIME = new T.Color('#d5e39c'), SERA = new T.Color('#142646');
  var P = Palco(hero, { fov: 20, ambiente: .9, sole: 2.5, ombra: 6.5, dove: [-5, 9, 7.5], studio: { muro: '#d3dac0', forza: 1, terra: '#b9c68a' } }); if (!P) return;
  var L = Palco.liscio, mix = Palco.mix, S = new T.Group(); P.scena.background = LIME.clone();
  function mat(c, r, m) { return new T.MeshStandardMaterial({ color: c, roughness: r === undefined ? .7 : r, metalness: m || 0 }); }
  function add(g, mm, x, y, z, padre) { var o = new T.Mesh(g, mm); o.position.set(x || 0, y || 0, z || 0); (padre || S).add(o); return o; }
  function box(a, b, c, mm, x, y, z, r, padre) { return add(r ? new T.RoundedBoxGeometry(a, b, c, 4, r) : new T.BoxGeometry(a, b, c), mm, x, y, z, padre); }
  var muro = mat('#fbfbf7', .85), taglio = mat('#1f56a0', .6), legno = mat('#d9b98c', .7), grigio = mat('#c9cfd2', .6), scuro = mat('#2a3340', .5), tessuto = mat('#aebf6b', .9), panna = mat('#ece8dc', .85), inox = mat('#dde2e5', .28, .9), vetro = new T.MeshPhysicalMaterial({ color: '#9fc0d6', roughness: .08, transparent: true, opacity: .45, clearcoat: 1 });
  var W = 3, Z = 1.45;

  /* ---------- Muri e solai: il bordo tagliato è blu, come nei disegni in sezione ---------- */
  function solaio(y, sp) { box(W * 2 + .16, sp, Z * 2, muro, 0, y - sp / 2, 0); box(W * 2 + .16, sp, .012, taglio, 0, y - sp / 2, Z + .006); }
  solaio(0, .16); solaio(1.75, .12); solaio(3.35, .1);
  function parete(x, y0, y1, sp, z0) { var h = y1 - y0, l = Z - (z0 === undefined ? -Z : z0); box(sp, h, l, muro, x, y0 + h / 2, Z - l / 2); box(sp, h, .012, taglio, x, y0 + h / 2, Z + .006); }
  parete(-W, 0, 3.25, .16); parete(W, 0, 3.25, .16); parete(-1.95, 0, 1.63, .08); parete(-.95, 1.75, 3.25, .08); parete(1.55, 1.75, 3.25, .08);
  /* parete di fondo con due finestre */
  (function () { var s = new T.Shape(); s.moveTo(-W, 0); s.lineTo(W, 0); s.lineTo(W, 3.25); s.lineTo(-W, 3.25); s.closePath(); [[-.6, .45, .9, .95], [-.2, 2.2, 1, .75], [2.05, 2.2, .6, .75]].forEach(function (q) { var h = new T.Path(); h.moveTo(q[0], q[1]); h.lineTo(q[0] + q[2], q[1]); h.lineTo(q[0] + q[2], q[1] + q[3]); h.lineTo(q[0], q[1] + q[3]); h.closePath(); s.holes.push(h); box(q[2], q[3], .02, vetro, q[0] + q[2] / 2, q[1] + q[3] / 2, -Z - .04).userData.senza = true; }); add(new T.ExtrudeGeometry(s, { depth: .1, bevelEnabled: false }), muro, 0, 0, -Z - .1); })();
  /* tetto a due falde con i pannelli */
  var tetto = new T.Group(), incl = .5, lf = (Z + .28) / Math.cos(incl); tetto.position.set(0, 3.38 + (Z + .28) * Math.tan(incl), 0); S.add(tetto);
  [1, -1].forEach(function (k) { var f = new T.Group(); f.rotation.x = k * incl; box(W * 2 + .5, .1, lf, mat('#eef0e6', .8), 0, 0, k * lf / 2, 0, f); tetto.add(f); if (k === 1) {
    var c = d.createElement('canvas'); c.width = 256; c.height = 384; var x = c.getContext('2d'); x.fillStyle = '#12264f'; x.fillRect(0, 0, 256, 384); x.strokeStyle = '#3c5f9e'; x.lineWidth = 3; for (var i = 0; i <= 4; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, 384); x.stroke(); } for (i = 0; i <= 6; i++) { x.beginPath(); x.moveTo(0, i * 64); x.lineTo(256, i * 64); x.stroke(); } var t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
    var pv = new T.MeshPhysicalMaterial({ map: t, roughness: .3, clearcoat: .6, envMapIntensity: .35 }); for (i = 0; i < 6; i++) { box(.8, .045, 1.3, inox, -2.25 + i * .9, .085, .92, 0, f); var p = add(new T.PlaneGeometry(.76, 1.26), pv, -2.25 + i * .9, .11, .92, f); p.rotation.x = -PI / 2; } } });
  [-1, 1].forEach(function (k) { var s = new T.Shape(), h = (Z + .06) * Math.tan(incl); s.moveTo(-Z, 0); s.lineTo(Z, 0); s.lineTo(0, h); s.closePath(); var g = new T.ExtrudeGeometry(s, { depth: .12, bevelEnabled: false }); g.rotateY(PI / 2); add(g, muro, k * W - .06, 3.35, 0); });

  /* ---------- Arredi, tenuti chiari ---------- */
  box(1.35, .26, .6, tessuto, -.55, .2, -.75, .06); box(1.35, .5, .16, tessuto, -.55, .4, -1.05, .06); box(.7, .05, .42, legno, -.5, .3, 0, .02); [[-.8, -.15], [-.2, -.15], [-.8, .15], [-.2, .15]].forEach(function (q) { box(.03, .28, .03, scuro, q[0], .14, q[1]); });
  box(1.45, .62, .5, panna, 2.05, .31, -1.12, .02); box(1.5, .04, .54, legno, 2.05, .64, -1.12, .01); box(1.45, .4, .3, panna, 2.05, 1.32, -1.25, .02); box(.4, .02, .32, scuro, 2.3, .665, -1.12); box(.36, .06, .3, inox, 1.72, .66, -1.12, .02);
  box(1.0, .05, .6, legno, 1.7, .62, .35, .02); [[1.28, .12], [2.12, .12], [1.28, .58], [2.12, .58]].forEach(function (q) { box(.04, .6, .04, scuro, q[0], .3, q[1]); });
  box(1.15, .2, 1.5, panna, .3, 1.92, -.55, .05); box(1.1, .14, 1.1, tessuto, .3, 2.05, -.35, .06); box(1.2, .55, .07, legno, .3, 2.05, -1.32, .03); [-.02, .6].forEach(function (x) { box(.44, .1, .28, muro, x, 2.09, -1.08, .05); });
  box(1.05, .4, .56, muro, -2.2, 1.96, -.35, .08); box(.92, .06, .42, mat('#9fc6dd', .2), -2.2, 2.14, -.35, .03); box(.55, .1, .4, muro, -1.35, 2.42, -1.2, .04); box(.42, .5, .03, vetro, -1.35, 2.85, -1.38);
  box(.95, .04, .5, legno, 2.25, 2.38, -1.1, .01); box(.5, .32, .03, scuro, 2.25, 2.62, -1.2, .01); box(.3, .04, .3, tessuto, 2.25, 2.1, -.55, .02); box(.04, .34, .04, scuro, 2.25, 1.92, -.55);

  /* ---------- Fuori: pompa di calore, auto in carica ---------- */
  var pdc = new T.Group(); pdc.position.set(-3.78, 0, .2); S.add(pdc); box(.95, .8, .42, muro, 0, .5, 0, .04, pdc); add(new T.CylinderGeometry(.31, .31, .02, 48), scuro, -.12, .5, .215, pdc).rotation.x = PI / 2; var pale = new T.Group(); pale.position.set(-.12, .5, .235); pdc.add(pale); for (var i = 0; i < 5; i++) { var b0 = box(.09, .27, .012, grigio, 0, .14, 0, 0, null); var pp = new T.Group(); pp.add(b0); pp.rotation.z = i * PI * 2 / 5; pale.add(pp); } for (i = 1; i < 4; i++) { var ra = add(new T.TorusGeometry(i * .1, .006, 6, 40), grigio, -.12, .5, .25, pdc); } [-.35, .35].forEach(function (x) { box(.08, .1, .4, scuro, x, .05, 0, 0, pdc); });
  var auto = new T.Group(); auto.position.set(4.8, 0, .4); S.add(auto); (function () { var s = new T.Shape(); s.moveTo(-1.05, .2); s.lineTo(1.05, .2); s.quadraticCurveTo(1.12, .2, 1.12, .3); s.lineTo(1.1, .5); s.quadraticCurveTo(1.05, .6, .75, .62); s.lineTo(.42, .9); s.quadraticCurveTo(.36, .96, .2, .96); s.lineTo(-.55, .96); s.quadraticCurveTo(-.72, .96, -.8, .84); s.lineTo(-1.02, .6); s.quadraticCurveTo(-1.12, .52, -1.12, .4); s.lineTo(-1.12, .28); s.quadraticCurveTo(-1.12, .2, -1.05, .2); var g = new T.ExtrudeGeometry(s, { depth: .82, bevelEnabled: true, bevelSize: .06, bevelThickness: .07, bevelSegments: 4, curveSegments: 10 }); add(g, new T.MeshPhysicalMaterial({ color: '#f4f6f2', roughness: .25, clearcoat: 1 }), 0, 0, -.41, auto);
    var v = new T.Shape(); v.moveTo(-.7, .63); v.lineTo(.58, .63); v.lineTo(.36, .88); v.lineTo(-.6, .88); v.closePath(); add(new T.ShapeGeometry(v), new T.MeshPhysicalMaterial({ color: '#26364a', roughness: .1, clearcoat: 1 }), 0, 0, .486, auto); [-.66, .66].forEach(function (x) { [-.4, .4].forEach(function (z) { var r = add(new T.CylinderGeometry(.21, .21, .16, 40), scuro, x, .21, z, auto); r.rotation.x = PI / 2; var c = add(new T.CylinderGeometry(.11, .11, .17, 24), inox, x, .21, z, auto); c.rotation.x = PI / 2; }); }); auto.scale.setScalar(.92); })();
  box(.1, .34, .22, muro, W + .13, 1.0, .85, .03); box(.012, .1, .1, taglio, W + .185, 1.06, .85);

  /* ---------- Impianti: percorsi che si disegnano ---------- */
  var COL = { ele: '#ff9d00', cal: '#ea4427', fre: '#1f7be0', aria: '#13a79a', spe: '#a02bd1' }, SIS = { ele: { k: 0, v: 0, t: [], m: [] }, ter: { k: 0, t: [], m: [] }, aria: { k: 0, t: [], m: [] }, spe: { k: 0, t: [], m: [] } }, mm = {};
  Object.keys(COL).forEach(function (k) { mm[k] = new T.MeshStandardMaterial({ color: COL[k], roughness: .35, emissive: COL[k], emissiveIntensity: .32 }); });
  function via(s, c, r, pts) { var g = new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(function (q) { return new T.Vector3(q[0], q[1], q[2]); }), false, 'catmullrom', .06), pts.length * 16, r, 12), o = add(g, mm[c]); o.userData.n = g.index.count; SIS[s].t.push(o); return o; }
  function pezzo(s, o) { SIS[s].m.push(o); return o; }
  function capo(s, c, x, y, z, r) { return pezzo(s, add(new T.SphereGeometry(r || .06, 20, 14), mm[c], x, y, z)); }
  /* elettrico: dal tetto al quadro lungo il bordo dei solai, poi alle luci e all'auto */
  var F = Z + .035, ALT = 3.32, MED = 1.715, R = .028;
  pezzo('ele', box(.4, .56, .1, muro, -2.28, .78, -Z + .06, .02)); [0, 1, 2].forEach(function (i) { pezzo('ele', box(.28, .05, .02, mm.ele, -2.28, .64 + i * .13, -Z + .12)); });
  via('ele', 'ele', R, [[-2.5, 4.13, .5], [-2.78, 4.13, .5], [-2.78, 3.66, 1.42], [-2.78, 3.42, 1.8], [-2.78, ALT, F]]); via('ele', 'ele', R, [[-2.78, ALT, F], [-3, ALT, F], [-3, MED, F], [-3, .5, F], [-2.75, .5, 1.1], [-2.35, .5, -.9], [-2.28, .5, -1.3]]);
  via('ele', 'ele', R, [[-3, MED, F], [-.55, MED, F], [1.72, MED, F], [3, MED, F], [3, 1.05, F], [3.1, 1.0, 1.1], [3.16, 1.0, .9]]); via('ele', 'ele', R, [[-2.78, ALT, F], [.3, ALT, F], [2.25, ALT, F], [3, ALT, F], [3, MED, F]]);
  var LUCI = [[-.55, 1.08, .35, .32, 1.6], [1.72, 1.12, .35, .24, 1.6], [.3, 2.72, .2, .3, 3.2], [2.25, 2.86, .1, .17, 3.2], [-2.0, 2.86, .2, .17, 3.2]];
  LUCI.forEach(function (q) { var y = q[4] > 2 ? ALT : MED; via('ele', 'ele', .016, [[q[0], y, F], [q[0], q[4], F - .16], [q[0], q[4] - .02, q[2] + .1], [q[0], q[4] - .1, q[2]], [q[0], q[1] + .12, q[2]]]); capo('ele', 'ele', q[0], y, F + .01, .055); });
  via('ele', 'ele', .03, [[3.18, .92, .88], [3.4, .42, .95], [3.66, .42, .95], [3.8, .58, .8]]); capo('ele', 'ele', -3, MED, F + .01, .055); capo('ele', 'ele', 3, MED, F + .01, .055);
  /* lampade ad anello, come quelle montate in un loro cantiere */
  var acceso = new T.MeshStandardMaterial({ color: '#fff6dd', emissive: '#ffd27a', emissiveIntensity: .1 }); LUCI.forEach(function (q) { var o = add(new T.TorusGeometry(q[3], .024, 12, 60), acceso, q[0], q[1], q[2]); o.rotation.x = PI / 2; [0, 1, 2].forEach(function (i) { var a = i * PI * 2 / 3, u = new T.Vector3(q[0], q[1] + .13, q[2]), v = new T.Vector3(q[0] + Math.cos(a) * q[3], q[1], q[2] + Math.sin(a) * q[3]); add(new T.TubeGeometry(new T.LineCurve3(u, v), 1, .004, 5), scuro); }); });
  /* termoidraulico: pompa di calore, accumulo, pavimento radiante, bagno e cucina */
  var acc = new T.Group(); acc.position.set(-2.55, .7, .25); S.add(acc); add(new T.CylinderGeometry(.23, .23, 1.1, 48), inox, 0, 0, 0, acc); add(new T.CylinderGeometry(.18, .23, .07, 48), inox, 0, .585, 0, acc); [-.42, .42].forEach(function (y) { add(new T.TorusGeometry(.232, .012, 8, 60), scuro, 0, y, 0, acc).rotation.x = PI / 2; });
  via('ter', 'cal', .036, [[-3.3, .66, .2], [-3.0, .66, .22], [-2.7, .66, .25]]); via('ter', 'fre', .036, [[-3.3, .4, .2], [-3.0, .4, .22], [-2.7, .4, .25]]);
  (function () { [['cal', 0], ['fre', .11]].forEach(function (q) { var p = [[-2.45, .2, .5 + q[1]], [-2.2, .045, .8 + q[1]], [-1.95, .035, .95 + q[1]]], x0 = -1.72, x1 = 1.02; for (var i = 0; i < 6; i++) { var z = 1.15 - i * .42 - q[1] * 1.5; p.push([i % 2 ? x1 : x0, .035, z], [i % 2 ? x0 : x1, .035, z]); } via('ter', q[0], .027, p); }); })();
  via('ter', 'cal', .034, [[-2.6, 1.3, .3], [-2.6, 1.5, .8], [-2.6, 1.6, F], [-2.6, 1.86, F - .02], [-2.6, 1.8, 1.1], [-2.6, 1.8, .35], [-2.6, 2.4, .2], [-2.45, 2.4, .05], [-2.4, 2.3, -.1]]); via('ter', 'fre', .034, [[-2.4, 1.3, .3], [-2.4, 1.5, .8], [-2.4, 1.6, F], [-2.4, 1.86, F - .02], [-2.4, 1.79, 1.1], [-1.5, 1.79, .9], [-1.35, 1.79, .5], [-1.35, 1.8, -1.0], [-1.35, 2.36, -1.12]]);
  via('ter', 'fre', .034, [[-2.7, .16, .4], [-2.75, .05, 1.0], [-2.75, -.08, F], [0, -.08, F], [2.72, -.08, F], [2.72, .035, 1.2], [2.72, .035, -.75], [2.3, .05, -.84], [1.75, .06, -.84], [1.72, .5, -.84], [1.72, .86, -.95], [1.72, .84, -1.12]]);
  /* aria: unità, canali e bocchette */
  pezzo('aria', box(.55, .34, .55, grigio, 2.62, 2.98, .92, .04)); via('aria', 'aria', .095, [[2.4, 2.98, .95], [1.2, 2.98, .95], [-.6, 2.98, .95], [-1.6, 2.98, .95], [-2.6, 2.98, .95]]); via('aria', 'aria', .095, [[2.72, 2.85, .95], [2.72, 1.9, .95], [2.72, 1.42, .95], [2.3, 1.38, .95], [1.2, 1.38, .95], [-.4, 1.38, .95], [-1.7, 1.38, .95]]);
  [[-1.75, 2.87], [.6, 2.87], [-1.15, 1.27], [.35, 1.27], [1.95, 1.27]].forEach(function (q) { pezzo('aria', add(new T.CylinderGeometry(.08, .15, .12, 32), mm.aria, q[0], q[1], .95)); });
  /* speciali: rilevatori, telecamere, rete */
  pezzo('spe', box(.3, .4, .3, scuro, -2.2, .22, -.9, .02)); [0, 1, 2].forEach(function (i) { pezzo('spe', box(.2, .025, .02, mm.spe, -2.2, .14 + i * .09, -.74)); });
  via('spe', 'spe', .024, [[-2.2, .3, -.74], [-2.1, .5, .4], [-1.97, .9, 1.2], [-1.95, 1.2, F], [-1.95, 1.655, F], [-.95, 1.655, F], [.6, 1.655, F], [2.4, 1.655, F]]); via('spe', 'spe', .024, [[-.95, 1.655, F], [-.95, 2.4, F], [-.95, 3.265, F], [-3, 3.265, F], [-3.12, 3.2, 1.5], [-3.2, 3.14, 1.42]]); via('spe', 'spe', .024, [[-.95, 3.265, F], [1.55, 3.265, F], [2.9, 3.265, F], [3.12, 3.2, 1.5], [3.2, 3.14, 1.42]]); via('spe', 'spe', .024, [[1.55, 3.265, F], [1.55, 2.6, F], [1.62, 2.42, 1.1], [1.75, 2.42, -.6], [2.4, 2.42, -1.05]]);
  [[-.3, 1.59], [1.2, 1.59], [-1.6, 3.2], [.9, 3.2]].forEach(function (q) { pezzo('spe', add(new T.CylinderGeometry(.12, .08, .07, 28), mm.spe, q[0], q[1], 1.2)); }); [-1, 1].forEach(function (k) { var g = new T.Group(); g.position.set(k * 3.22, 3.1, 1.4); g.rotation.set(.4, k * .45, 0); box(.15, .15, .34, muro, 0, 0, 0, .04, g); add(new T.CylinderGeometry(.055, .055, .03, 24), mm.spe, 0, 0, .18, g).rotation.x = PI / 2; S.add(g); });
  var onde = [0, 1, 2].map(function (i) { var o = add(new T.TorusGeometry(.12 + i * .1, .016, 8, 30, PI * .6), new T.MeshBasicMaterial({ color: COL.spe, transparent: true, opacity: 0 }), 2.62, 2.46, -.98); o.rotation.z = PI * .2; o.userData.senza = true; return o; }); box(.24, .05, .16, scuro, 2.62, 2.42, -1.0, .01);

  P.ombre(S); Object.keys(SIS).forEach(function (k) { SIS[k].t.forEach(function (o) { o.castShadow = false; }); });
  P.scena.add(S); S.position.y = -2.1; var terra = P.pavimento(-2.27, .2);
  var lamp = [[-.55, 1.0, .45, 1], [1.8, 1.0, .5, .9], [.3, 2.6, .4, 1], [2.25, 2.7, .3, .6], [-2.0, 2.7, .4, .7]].map(function (q) { var l = new T.PointLight('#ffc36b', 0, 3.4, 1.5); l.position.set(q[0], q[1], q[2]); l.userData.k = q[3]; S.add(l); return l; });

  var s = { q: 0, entra: 0, mx: 0 }; P.trascina(.7);
  P.quadro = function (t, dt) {
    P.slancio(); var q = s.q, f = P.stretto, sera = L(.76, .9, q), tutti = L(.8, .92, q), avvio = s.entra < 1 ? L(.1, .9, s.entra) : 1;
    function finestra(a, b) { return L(a, a + .09, q) * (1 - L(b, b + .04, q)); }
    SIS.ele.k = Math.max(finestra(.1, .25), tutti, (1 - L(.06, .1, q)) * avvio); SIS.ter.k = Math.max(finestra(.28, .43), tutti, (1 - L(.06, .1, q)) * avvio); SIS.aria.k = Math.max(finestra(.46, .59), tutti, (1 - L(.06, .1, q)) * avvio); SIS.spe.k = Math.max(finestra(.62, .74), tutti, (1 - L(.06, .1, q)) * avvio);
    Object.keys(SIS).forEach(function (k) { var x = SIS[k], n = x.t.length; x.t.forEach(function (o, i) { var u = Math.max(0, Math.min(1, x.k * (1 + .5) - i / n * .5)); o.visible = u > 0; o.geometry.setDrawRange(0, Math.floor(o.userData.n * u / 72) * 72); }); x.m.forEach(function (o) { var u = L(.3, .8, x.k); if (o.material !== muro && o.material !== grigio) o.scale.setScalar(Math.max(.001, u)); }); });
    pale.rotation.z -= dt * (1.2 + SIS.ter.k * 7); onde.forEach(function (o, i) { o.material.opacity = SIS.spe.k * (.35 + .65 * Math.max(0, Math.sin(t * 3 - i * .8))); });
    P.scena.background.copy(LIME).lerp(SERA, sera); P.sole.intensity = mix(2.5, .22, sera); P.sole.color.set('#ffffff').lerp(new T.Color('#8fb0ff'), sera); P.scena.environmentIntensity = mix(.9, .13, sera); acceso.emissiveIntensity = mix(.12, 3.2, sera) + SIS.ele.k * .5 * (1 - sera); lamp.forEach(function (l) { l.intensity = l.userData.k * (sera * 3.2 + SIS.ele.k * .5); }); terra.material.opacity = mix(.2, .4, sera);
    Object.keys(mm).forEach(function (k) { mm[k].emissiveIntensity = mix(.32, .75, sera); });
    var ang = mix(.36, -.27, L(.05, .74, q)) * (1 - sera * .7) + P.giro + s.mx * .05 + (1 - avvio) * .5, e = mix(.17, .11, sera) + P.inc, dist = (f ? 39 : 24) * (f ? 1 : Math.max(1, 1.62 / P.cam.aspect)) * mix(1, .93, L(.08, .3, q) * (1 - sera));
    P.cam.position.set(Math.sin(ang) * Math.cos(e) * dist, Math.sin(e) * dist, Math.cos(ang) * Math.cos(e) * dist); P.cam.lookAt(0, .15, 0); P.sposta(f ? .0 : .2, f ? .17 : -.01);
  };
  hero.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') gsap.to(s, { mx: e.clientX / innerWidth - .5, duration: .9, ease: 'power2.out', overwrite: 'auto' }); });
  P.pronto(); gsap.to(s, { entra: 1, duration: 3, ease: 'power1.inOut', delay: .1 });
  var passi = $('[data-passo]', hero), tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .4 } }); st = tl.scrollTrigger;
  tl.to(s, { q: 1, duration: 1 }, 0).to(passi[0], { autoAlpha: 0, y: -40, duration: .035 }, .055);
  [[.115, .25], [.295, .43], [.475, .59], [.635, .74], [.82, 2]].forEach(function (z, k) { tl.fromTo(passi[k + 1], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .035 }, z[0]); if (z[1] < 1) tl.to(passi[k + 1], { autoAlpha: 0, y: -40, duration: .035 }, z[1]); });
  /* di sera il testo diventa chiaro */
  function tono() { var y = (scrollY - st.start) / (st.end - st.start); hero.classList.toggle('sera', y > .8); barra.classList.toggle('notte', y > .8); } addEventListener('scroll', tono, { passive: true }); tono();
  ScrollTrigger.refresh();
})();
