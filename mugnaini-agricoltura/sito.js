/* Apertura: un campo di stoppie visto dall'alto. Il trattore segue il puntatore, ara e semina: la terra si scopre
   dietro l'aratro e dopo pochi secondi spuntano le piantine. Se nessuno lo guida, lavora il campo da solo. */
(function () {
  'use strict';
  var d = document, tela = d.querySelector('[data-campo]');
  if (!window.Scena3D || !tela) return;
  var M = Math, LX = 46, LZ = 34, S = matchMedia('(max-width:800px)').matches ? 17 : 24, cv = d.createElement('canvas'), g2 = cv.getContext('2d'), VUOTO = 'rgb(128,0,0)';
  cv.width = LX * S; cv.height = LZ * S; g2.fillStyle = VUOTO; g2.fillRect(0, 0, cv.width, cv.height);
  function px(x) { return (x / LX + .5) * cv.width; } function pz(z) { return (z / LZ + .5) * cv.height; }

  Scena3D(tela, {
    fov: 22, luce: .92, ombre: true,
    studio: { alto: '#dcefff', basso: '#b98a3a', luci: [['#ffffff', 5, -7, 9, 4, 5, 3, .1], ['#fff1cf', 3, 7, 6, -5, 3, 6, .1], ['#23303a', 1, 0, 2, 9, 7, 1, .1]] },
    crea: function (c) {
      var T = c.T, s = c.scena, i, j; c.tex = new T.CanvasTexture(cv); c.tex.generateMipmaps = false; c.tex.minFilter = T.LinearFilter; c.tex.flipY = false;
      var RB = T.RoundedBoxGeometry;
      function mat(col, r, m, o) { return new T.MeshPhysicalMaterial(Object.assign({ color: col, roughness: r, metalness: m || 0 }, o || {})); }
      /* terreno */
      var gm = new T.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: .3 }); gm.onBeforeCompile = function (o) {
        o.uniforms.uC = { value: c.tex };
        o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=vec2(position.x,-position.y);');
        o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vW;uniform sampler2D uC;float ca(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ca(i),ca(i+vec2(1,0)),f.x),mix(ca(i+vec2(0,1)),ca(i+vec2(1,1)),f.x),f.y);}vec2 cuv(vec2 w){return w/vec2(' + LX + '.,' + LZ + '.)+.5;}float gA;')
          .replace('#include <color_fragment>', '#include <color_fragment>\nvec4 t=texture2D(uC,cuv(vW));bool den=abs(vW.x)<' + (LX / 2 - .1) + '&&abs(vW.y)<' + (LZ / 2 - .1) + ';gA=den?smoothstep(.3,.7,t.g+(no(vW*9.)-.5)*.35):0.;float ma=no(vW*.22)*.6+no(vW*.7+4.)*.4;vec2 ro=vec2(vW.x*.985+vW.y*.17,vW.y*.985-vW.x*.17);float ri=sin(ro.y*15.)*.5+.5;float st=no(vec2(ro.x*2.2,ro.y*26.));float gr=no(vW*34.);vec3 sto=mix(vec3(.70,.41,.075),vec3(.86,.57,.13),ma);sto*=.70+.24*ri+.34*st*gr+.10*gr;vec3 ter=mix(vec3(.145,.072,.040),vec3(.36,.195,.108),t.r)*(.72+.5*no(vW*13.)*no(vW*5.+2.)+.25*gr);diffuseColor.rgb=mix(sto,ter,gA);')
          .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nvec2 e=vec2(1./' + S + '.,0.);float hx=texture2D(uC,cuv(vW+e.xy)).r-texture2D(uC,cuv(vW-e.xy)).r,hz=texture2D(uC,cuv(vW+e.yx)).r-texture2D(uC,cuv(vW-e.yx)).r;hx+=(no(vW*11.+vec2(.3,0.))-no(vW*11.-vec2(.3,0.)))*.35;hz+=(no(vW*11.+vec2(0.,.3))-no(vW*11.-vec2(0.,.3)))*.35;vec3 nw=normalize(vec3(-hx*1.5*gA,1.,-hz*1.5*gA));normal=normalize((viewMatrix*vec4(nw,0.)).xyz);');
      };
      var gg = new T.Mesh(new T.PlaneGeometry(120, 90), gm); gg.rotation.x = -M.PI / 2; gg.receiveShadow = true; s.add(gg);

      /* trattore */
      var ros = mat('#d3121b', .32, .05, { clearcoat: 1, clearcoatRoughness: .12 }), ner = mat('#17191b', .62), gri = mat('#dfe3e5', .35, .4), gom = mat('#1b1c1d', .92), vet = mat('#16262e', .08, .1, { transparent: true, opacity: .55, clearcoat: 1 }), luc = new T.MeshBasicMaterial({ color: '#fffbe8' }), ara = mat('#ff8a14', .4);
      var tr = c.tr = new T.Group(), scocca = c.sc = new T.Group(); s.add(tr); tr.add(scocca);
      function add(p, geo, m, x, y, z, rx, ry, rz) { var o = new T.Mesh(geo, m); o.position.set(x, y, z); if (rx || ry || rz) o.rotation.set(rx || 0, ry || 0, rz || 0); o.castShadow = o.receiveShadow = true; p.add(o); return o; }
      function sc(w, h, z, r) { return new RB(w, h, z, 4, r || .06); }
      /* cofano spiovente */
      var cf = new T.Shape(); cf.moveTo(0, 0); cf.lineTo(1.55, 0); cf.quadraticCurveTo(1.72, .02, 1.7, .2); cf.quadraticCurveTo(1.66, .42, 1.44, .47); cf.lineTo(0, .66); cf.lineTo(0, 0); var cg = new T.ExtrudeGeometry(cf, { depth: .54, bevelEnabled: true, bevelSize: .07, bevelThickness: .09, bevelSegments: 5, curveSegments: 12 }); cg.translate(0, 0, -.27); add(scocca, cg, ros, -.02, 1.0, 0);
      add(scocca, sc(1.7, .4, .5), ner, .75, .78, 0); add(scocca, sc(.16, .36, .56, .05), ner, 1.7, 1.18, 0); [-1, 1].forEach(function (k) { add(scocca, sc(.07, .13, .15, .03), luc, 1.79, 1.27, k * .2); add(scocca, sc(.95, .13, .02, .01), ner, .8, 1.33, k * .365, 0, 0, -.06); add(scocca, sc(.62, .035, .02, .008), gri, .85, 1.2, k * .368); });
      add(scocca, sc(.42, .42, .8, .06), gom, 2.02, .72, 0);
      add(scocca, new T.CylinderGeometry(.045, .055, 1.0, 14), ner, .2, 1.95, .43); add(scocca, new T.CylinderGeometry(.05, .045, .16, 14), gri, .2, 2.46, .43);
      /* cabina, sedile e chi guida */
      add(scocca, sc(1.15, .5, 1.02), ner, -.62, 1.05, 0); add(scocca, sc(1.12, .98, 1.08, .1), vet, -.62, 1.78, 0); add(scocca, sc(1.42, .15, 1.28, .07), ros, -.64, 2.36, 0); add(scocca, sc(1.0, .05, .9, .02), gri, -.64, 2.45, 0);
      [[-.08, .54], [-.08, -.54], [-1.17, .54], [-1.17, -.54]].forEach(function (p) { add(scocca, sc(.07, 1.05, .07, .02), ner, p[0], 1.8, p[1]); });
      add(scocca, sc(.4, .5, .42, .1), mat('#2f5d8a', .8), -.72, 1.62, 0); add(scocca, new T.SphereGeometry(.15, 20, 14), mat('#d9a27c', .7), -.7, 2.0, 0); add(scocca, new T.CylinderGeometry(.27, .29, .035, 24), mat('#f1d894', .8), -.7, 2.08, 0); add(scocca, new T.CylinderGeometry(.13, .16, .13, 20), mat('#f1d894', .8), -.7, 2.15, 0);
      [-1, 1].forEach(function (k) { add(scocca, sc(.1, .07, .16, .02), luc, .04, 2.36, k * .45); add(scocca, sc(.03, .3, .16, .02), ner, .1, 1.95, k * .78); add(scocca, sc(.03, .03, .3, .01), ner, .04, 2.1, k * .65); }); c.lamp = add(scocca, new T.CylinderGeometry(.06, .07, .13, 14), ara, -1.15, 2.5, .45);
      /* parafanghi */
      function paraf(r, l, a0, a1) { var sh = new T.Shape(); sh.absarc(0, 0, r + .06, a0, a1, false); sh.absarc(0, 0, r, a1, a0, true); var q = new T.ExtrudeGeometry(sh, { depth: l, bevelEnabled: true, bevelSize: .012, bevelThickness: .012, bevelSegments: 2, curveSegments: 22 }); q.translate(0, 0, -l / 2); return q; }
      [-1, 1].forEach(function (k) { add(scocca, paraf(.92, .46, .35, 2.75), ros, -.85, .82, k * .84); });
      /* ruote: battistrada con tacchetti */
      function ruota(r, w, nt) {
        var g = new T.Group(), pr = [[.55, -.5], [.8, -.5], [.94, -.42], [1, -.2], [1, .2], [.94, .42], [.8, .5], [.55, .5]].map(function (p) { return new T.Vector2(p[0] * r * .95, p[1] * w); }), pn = new T.LatheGeometry(pr, 44); pn.rotateX(M.PI / 2); add(g, pn, gom, 0, 0, 0);
        var tt = []; for (var i = 0; i < nt; i++) for (var k = -1; k < 2; k += 2) { var b = new T.BoxGeometry(r * .13, r * .1, w * .56); b.rotateY(k * .55); b.translate(0, r * .95, k * w * .25); b.rotateZ((i + (k > 0 ? .5 : 0)) / nt * M.PI * 2); tt.push(b); } add(g, T.mergeGeometries(tt), gom, 0, 0, 0);
        var ce = new T.LatheGeometry([[.05, .1], [.16, .16], [.2, .02], [.42, -.02], [.54, .34], [.58, .4], [.58, .3]].map(function (p) { return new T.Vector2(p[0] * r, p[1] * w); }), 36); ce.rotateX(M.PI / 2); var c1 = add(g, ce, gri, 0, 0, 0); c1.material = c.mc = c.mc || mat('#e8ebec', .35, .3, { side: T.DoubleSide }); var c2 = add(g, ce, c.mc, 0, 0, 0, 0, M.PI, 0); return g;
      }
      c.ru = []; c.st = []; [[-.85, .84, .8, .44, 18], [1.18, .72, .56, .34, 15]].forEach(function (p, i) { [-1, 1].forEach(function (k) { var st = new T.Group(), w = ruota(p[2], p[3], p[4]); st.position.set(p[0], p[2], k * p[1]); st.add(w); tr.add(st); c.ru.push([w, p[2]]); if (i) { c.st.push(st); add(st, paraf(.62, .3, .7, 2.6), ner, 0, 0, 0); } }); }); add(tr, sc(.14, .14, 1.3, .04), ner, 1.18, .56, 0); add(tr, sc(.2, .2, 1.3, .05), ner, -.85, .8, 0);
      /* aratro */
      var ap = c.ap = new T.Group(); tr.add(ap); add(ap, sc(.9, .1, .1, .03), ros, -1.75, .7, .2, 0, .25); add(ap, sc(.9, .1, .1, .03), ros, -1.75, .7, -.2, 0, -.25); add(ap, sc(.14, .14, 2.3, .04), ros, -2.15, .66, 0); add(ap, sc(.14, .14, 2.3, .04), ros, -2.65, .66, 0); [-.8, .8].forEach(function (z) { add(ap, sc(.6, .1, .1, .03), ros, -2.4, .66, z); });
      c.di = []; for (i = 0; i < 6; i++) { var z = -.95 + i * .38, x = i % 2 ? -2.65 : -2.15; add(ap, sc(.06, .5, .06, .02), ner, x, .42, z, 0, 0, .25); var ds = add(ap, new T.CylinderGeometry(.26, .22, .035, 26), mat('#c4ccd0', .3, 1), x - .08, .2, z, M.PI / 2, 0, .35); c.di.push(ds); }
      tr.scale.setScalar(1.12);

      /* piantine */
      c.NP = S < 20 ? 1500 : 3000; var bl = []; for (i = 0; i < 5; i++) { var a = i * 1.257, h = .5 + .14 * M.sin(i * 7), b = new T.BufferGeometry(), dx = M.cos(a), dz = M.sin(a), nx = -dz * .055, nz = dx * .055, P = []; [[0, .7], [.45, 1], [.8, .75], [1, 0]].forEach(function (q) { var f = q[0], ou = .05 + f * f * .24, y = h * (f - .22 * f * f); P.push(dx * ou + nx * q[1], y, dz * ou + nz * q[1], dx * ou - nx * q[1], y, dz * ou - nz * q[1]); }); b.setAttribute('position', new T.Float32BufferAttribute(P, 3)); b.setIndex([0, 1, 2, 2, 1, 3, 2, 3, 4, 4, 3, 5, 4, 5, 6, 6, 5, 7]); b.computeVertexNormals(); bl.push(b); }
      var pg = T.mergeGeometries(bl); c.nas = new Float32Array(c.NP).fill(-99); c.anas = new T.BufferAttribute(c.nas, 1); Object.assign(c.anas, { isInstancedBufferAttribute: true, meshPerAttribute: 1 }); pg.setAttribute('nas', c.anas);
      var pm = new T.MeshStandardMaterial({ color: '#ffffff', roughness: .7, side: T.DoubleSide, envMapIntensity: .8 }); c.upt = { value: 0 }; pm.onBeforeCompile = function (o) { o.uniforms.uT = c.upt; o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nattribute float nas;uniform float uT;varying float vH;').replace('#include <begin_vertex>', 'float e=clamp((uT-nas-2.2)/3.4,0.,1.);e=1.-pow(1.-e,3.);if(nas<-50.)e=0.;vec3 transformed=position*e;vH=position.y;transformed.x+=sin(uT*1.7+nas*3.)*.05*position.y*e;'); o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vH;').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb=mix(vec3(.07,.24,.03),vec3(.38,.66,.10),smoothstep(0.,.45,vH));'); };
      c.pi = new T.InstancedMesh(pg, pm, c.NP); c.pi.frustumCulled = false; c.pi.receiveShadow = true; s.add(c.pi); c.pp = new Float32Array(c.NP * 2); c.kp = 0; c.og = new T.Object3D();

      /* cipressi e rotoballe: danno la misura */
      var cp = mat('#2f4a22', .95), tc = mat('#5b3a25', 1); function cip(x, z, h) { var q = new T.SphereGeometry(1, 14, 18), P = q.attributes.position; for (var i = 0; i < P.count; i++) { var y = P.getY(i), k = (1 - .45 * (y * .5 + .5)) * (1 + .09 * M.sin(P.getX(i) * 17 + y * 23) + .07 * M.sin(P.getZ(i) * 21 - y * 11)); P.setXYZ(i, P.getX(i) * .55 * k, y * h / 2 + h / 2 + .3, P.getZ(i) * .55 * k); } q.computeVertexNormals(); add(s, q, cp, x, 0, z); add(s, new T.CylinderGeometry(.1, .13, .6, 10), tc, x, .3, z); }
      c.cip = cip; c.ball = function (x, z, r) { var m = add(s, new T.CylinderGeometry(.82, .82, 1.25, 36), mat('#d9a53d', .95), x, .82, z, M.PI / 2, 0, 0); m.rotation.z = r; for (var q = -1; q < 2; q++) { var a = add(s, new T.TorusGeometry(.825, .022, 8, 40), mat('#f6e7bd', .8), x - M.sin(r) * q * .38, .82, z - M.cos(r) * q * -.38, 0, 0, 0); a.rotation.y = -r; } };

      /* polvere */
      var N = 90, dg = c.dg = new T.BufferGeometry(); c.dp = new Float32Array(N * 3); c.dv = new Float32Array(N); c.kd = 0; dg.setAttribute('position', new T.BufferAttribute(c.dp, 3)); dg.setAttribute('v', new T.BufferAttribute(c.dv, 1)); c.ps = { value: 30 };
      var du = new T.Points(dg, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { p: c.ps }, vertexShader: 'attribute float v;uniform float p;varying float a;void main(){a=v;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=p*(1.6-v);}', fragmentShader: 'varying float a;void main(){float r=length(gl_PointCoord-.5);gl_FragColor=vec4(.78,.62,.42,smoothstep(.5,0.,r)*.2*sin(clamp(a,0.,1.)*3.14159));}' })); du.frustumCulled = false; s.add(du);

      var l = c.sole = new T.DirectionalLight('#fff0d4', 3.1); l.position.set(-13, 15, 5); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 3; l.shadow.bias = -.0006; l.shadow.normalBias = .03; var k = l.shadow.camera; k.left = -21; k.right = 21; k.top = 15; k.bottom = -15; k.far = 60; s.add(l); s.add(new T.HemisphereLight('#cfe6ff', '#b07a2c', .3));

      c.pos = new T.Vector2(-15, 7); c.dir = -.35; c.v = 0; c.mano = -9; c.mira = new T.Vector2(0, 0); c.ster = 0; c.strada = 0; c.rag = new T.Raycaster(); c.pl = new T.Plane(new T.Vector3(0, 1, 0), 0); c.pt = new T.Vector2(); c.hit = new T.Vector3();
      function dito(e) { var b = tela.getBoundingClientRect(); c.pt.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); c.rag.setFromCamera(c.pt, c.cam); if (c.rag.ray.intersectPlane(c.pl, c.hit)) { c.mira.set(c.hit.x, c.hit.z); c.mano = c.t; } }
      tela.closest('.hero').addEventListener('pointermove', dito, { passive: true }); tela.addEventListener('pointerdown', dito);
    },
    inquadra: function (c) {
      var a = c.cam.aspect, D = c.stretto ? 34 : M.max(31, 47 / a); c.cam.position.set(0, D * .72, D * .7); c.cam.lookAt(0, 0, c.stretto ? .6 : .2); c.ps.value = c.r.getPixelRatio() * c.h * .06; c.lx = c.stretto ? 3.6 : M.min(11.5, 6.6 * a); c.lz = c.stretto ? 5 : 4.6;
      if (!c.fatto) { c.fatto = 1; var x = c.stretto ? 1 : 0; if (x) { c.cip(4.4, -7, 3.6); c.cip(3.2, -7.6, 3); c.ball(-3.6, 4.6, .5); } else { [[9.6, -6.1, 3.7], [10.9, -5.5, 4.3], [12.2, -4.9, 3.6], [8.3, -6.7, 3.1], [13.4, -4.2, 4]].forEach(function (p) { c.cip(p[0], p[1], p[2]); }); c.ball(11.4, 5.4, .5); c.ball(13.2, 4.1, 1.1); c.ball(5.4, -6.4, -.3); } }
      if (c.reduce || c.t === 0) { c.pos.set(-c.lx, 3); c.prima = null; }
      if (c.reduce) { for (var i = 0; i < 700; i++) this.muovi(c, .033); c.upt.value = c.t + 9; }
    },
    muovi: function (c, dt) {
      if (c.reduce && c.finita) return; if (c.reduce) { c.t += dt; if (c.t > 23) c.finita = 1; }
      var p = c.pos, tx, tz, libera = c.t - c.mano > 2.2, i;
      if (libera) { c.strada += dt * .33; var q = c.strada; tx = c.lx * M.sin(q * 1.0 + .3) * .95; tz = c.lz * M.sin(q * 2.17 + 1.1) + .8; } else { tx = c.mira.x; tz = c.mira.y; }
      var dx = tx - p.x, dz = tz - p.y, di = M.hypot(dx, dz), vol = M.atan2(-dz, dx), er = M.atan2(M.sin(vol - c.dir), M.cos(vol - c.dir));
      var vm = di < 1.7 ? 0 : M.min(6.2, 1.6 + di * .95) * (M.abs(er) > 1.5 ? .55 : 1); c.v += (vm - c.v) * M.min(1, dt * 2.6);
      var st = M.max(-.62, M.min(.62, er * 1.3)); c.ster += (st - c.ster) * M.min(1, dt * 7); c.dir += c.v * M.tan(c.ster) / 2.3 * dt; p.x += M.cos(c.dir) * c.v * dt; p.y -= M.sin(c.dir) * c.v * dt;
      var co = M.cos(c.dir), si = M.sin(c.dir); c.tr.position.set(p.x, 0, p.y); c.tr.rotation.y = c.dir;
      c.ru.forEach(function (r) { r[0].rotation.z -= c.v * dt / r[1]; }); c.st.forEach(function (s) { s.rotation.y = c.ster; }); c.di.forEach(function (x) { x.rotation.y -= c.v * dt * 3; });
      var vi = M.min(1, c.v / 3); c.sc.position.y = .012 * M.sin(c.t * 38) + .025 * vi * M.sin(c.t * 9); c.sc.rotation.z = .012 * vi * M.sin(c.t * 7.3) + .01; c.sc.rotation.x = -c.ster * .06 * vi + .012 * vi * M.sin(c.t * 6.1); c.lamp.visible = M.sin(c.t * 7) > -.2;
      /* la terra che si apre dietro */
      var ax = p.x - co * 2.95, az = p.y + si * 2.95, nx = si, nz = co, pr = c.prima; if (!pr) { c.prima = pr = { x: ax, z: az, nx: nx, nz: nz, s: 0 }; }
      var pas = M.hypot(ax - pr.x, az - pr.z);
      if (pas > .1) {
        var W = 1.24; g2.fillStyle = 'rgb(105,255,0)'; g2.beginPath(); g2.moveTo(px(pr.x + pr.nx * W - co * .06), pz(pr.z + pr.nz * W + si * .06)); g2.lineTo(px(ax + nx * W), pz(az + nz * W)); g2.lineTo(px(ax - nx * W), pz(az - nz * W)); g2.lineTo(px(pr.x - pr.nx * W - co * .06), pz(pr.z - pr.nz * W + si * .06)); g2.fill();
        g2.lineCap = 'round'; for (var k = 0; k < 2; k++) { g2.strokeStyle = k ? 'rgb(250,255,0)' : 'rgb(20,255,0)'; g2.lineWidth = S * (k ? .13 : .16); for (i = 0; i < 7; i++) { var o = (i - 3 + (k ? 0 : .5)) * .35; if (!k && i === 6) break; g2.beginPath(); g2.moveTo(px(pr.x + pr.nx * o), pz(pr.z + pr.nz * o)); g2.lineTo(px(ax + nx * o), pz(az + nz * o)); g2.stroke(); } }
        pr.s += pas; if (pr.s > .42) { pr.s = 0; for (i = 0; i < 6; i++) { o = (i - 2.5) * .35; var kp = c.kp; c.kp = (kp + 1) % c.NP; if (c.nas[kp] > -50) { g2.fillStyle = VUOTO; g2.beginPath(); g2.arc(px(c.pp[kp * 2]), pz(c.pp[kp * 2 + 1]), S * .3, 0, 7); g2.fill(); } var X = ax + nx * o + (M.random() - .5) * .08, Z = az + nz * o + (M.random() - .5) * .08; c.pp[kp * 2] = X; c.pp[kp * 2 + 1] = Z; c.nas[kp] = c.t; c.og.position.set(X, .02, Z); c.og.rotation.y = M.random() * 6.3; c.og.scale.setScalar(.8 + M.random() * .5); c.og.updateMatrix(); c.pi.setMatrixAt(kp, c.og.matrix); } c.anas.needsUpdate = true; c.pi.instanceMatrix.needsUpdate = true; }
        pr.x = ax; pr.z = az; pr.nx = nx; pr.nz = nz; c.tex.needsUpdate = true;
        if (M.random() < .8) { i = c.kd = (c.kd + 1) % c.dv.length; c.dv[i] = 1; c.dp[i * 3] = ax + nx * (M.random() - .5) * 2.2; c.dp[i * 3 + 1] = .25; c.dp[i * 3 + 2] = az + nz * (M.random() - .5) * 2.2; }
      }
      for (i = 0; i < c.dv.length; i++) if (c.dv[i] > 0) { c.dv[i] -= dt * .75; c.dp[i * 3 + 1] += dt * .55; c.dp[i * 3] += dt * .35; } c.dg.attributes.position.needsUpdate = c.dg.attributes.v.needsUpdate = true; c.upt.value = c.t;
    }
  });
})();

/* Terreni, noleggio e invito che sparisce quando qualcuno prende il volante */
(function () {
  'use strict';
  var d = document, tutti = function (s) { return Array.prototype.slice.call(d.querySelectorAll(s)); };
  var campo = d.querySelector('.campo'); if (campo) ['pointermove', 'pointerdown'].forEach(function (e) { campo.addEventListener(e, function () { campo.classList.add('guidato'); }, { once: true, passive: true }); });
  function terra(k) { tutti('[data-per]').forEach(function (l) { var ok = l.dataset.per.split(' ').indexOf(k) > -1; l.classList.toggle('si', ok); l.classList.toggle('no', !ok); }); }
  tutti('.terre [data-pick]').forEach(function (b, i) { b.addEventListener('click', function () { terra(b.dataset.pick); }); if (!i) terra(b.dataset.pick); });
  var g = d.getElementById('giorni'), tot = d.querySelector('[data-totale]'), scelta = d.querySelector('[data-nolo]'), f = new Intl.NumberFormat('it-IT', { useGrouping: 'always' });
  if (!g) return;
  function quanti() { return g.value === '1' ? 'un giorno' : g.value + ' giorni'; }
  function conto() { tot.textContent = f.format(g.value * scelta.dataset.nolo) + ' €'; d.querySelector('[data-giorni]').textContent = quanti(); }
  g.addEventListener('input', conto); conto();
  tutti('[data-nolo]').forEach(function (b) { b.addEventListener('click', function () { scelta = b; tutti('[data-nolo]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); conto(); }); });
  d.querySelector('[data-prenota]').addEventListener('click', function () { var m = d.getElementById('messaggio'); if (!m.value || m.dataset.nolo) { m.value = 'Vorrei noleggiare: ' + scelta.dataset.nome + ', per ' + quanti() + '. Quando è libera?'; m.dataset.nolo = 1; } });
})();
