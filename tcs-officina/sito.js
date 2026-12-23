/* Apertura: un tornio verticale. Il grezzo gira, il puntatore è l'utensile: dove passa toglie materiale
   e scopre l'acciaio lucido. Il profilo è una curva di 512 punti letta dallo shader, la sezione quotata lo disegna in diretta. */
(function () {
  'use strict';
  var d = document, tela = d.querySelector('[data-tornio]'), diam = d.querySelector('[data-diametro]'), prof = d.querySelector('[data-profondita]'), sez = d.querySelector('[data-sezione]'), nuovo = d.querySelector('[data-nuovo]');
  var nf = new Intl.NumberFormat('it-IT');

  /* Calcolatore: che macchina prende il pezzo */
  (function () {
    var s = d.querySelector('[data-misura]'); if (!s) return;
    var r = s.querySelector('input[type=range]'), out = s.querySelector('output'), tipi = Array.prototype.slice.call(s.querySelectorAll('[data-tipo]')), forma = s.querySelector('[data-forma]'), esito = s.querySelector('[data-esito]'), tipo = 'tornio';
    function agg() {
      var v = +r.value, n = 0, max = tipo === 'tornio' ? 2100 : 6000; out.textContent = nf.format(v) + ' mm'; r.style.setProperty('--p', (v / max * 100) + '%');
      Array.prototype.forEach.call(s.querySelectorAll('[data-max]'), function (m) { var mio = m.dataset.di === tipo; m.hidden = !mio; if (mio) { var ok = v <= +m.dataset.max; m.classList.toggle('no', !ok); m.querySelector('.sr').textContent = ok ? 'adatta' : 'troppo piccola'; if (ok) n++; } });
      var w = v / (tipo === 'tornio' ? 2100 : 6000) * (tipo === 'tornio' ? 210 : 600), g = forma;
      g.setAttribute('width', w); g.setAttribute('x', 40); g.setAttribute('height', tipo === 'tornio' ? w : Math.min(90, 14 + w * .13)); g.setAttribute('y', 230 - (tipo === 'tornio' ? w : Math.min(90, 14 + w * .13))); g.setAttribute('rx', tipo === 'tornio' ? w / 2 : 3);
      esito.textContent = n === 1 ? 'Una macchina può prenderlo' : n + ' macchine possono prenderlo';
    }
    tipi.forEach(function (b) { b.addEventListener('click', function () { tipo = b.dataset.tipo; tipi.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); r.max = tipo === 'tornio' ? 2100 : 6000; r.min = tipo === 'tornio' ? 100 : 200; r.value = tipo === 'tornio' ? 1400 : 3200; s.querySelector('[data-cosa]').textContent = tipo === 'tornio' ? 'Diametro del pezzo' : 'Lunghezza del pezzo'; agg(); }); });
    r.addEventListener('input', agg); agg();
  })();

  if (!window.Scena3D || !tela) return;
  var N = 512, R = 5, R0 = .11, dati = new Float32Array(N * 4), meta = new Float32Array(N), ALTO = 1.5;
  function ss(a, b, x) { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  /* disegno del pezzo finito: mozzo, gola, corona con tre canali, bordo smussato */
  for (var i = 0; i < N; i++) { var q = i / (N - 1); meta[i] = ALTO - .16 - .34 * ss(.27, .285, q) - .42 * ss(.36, .4, q) + .5 * ss(.6, .63, q) - .13 * (ss(.7, .705, q) - ss(.725, .73, q)) - .13 * (ss(.77, .775, q) - ss(.795, .8, q)) - .13 * (ss(.84, .845, q) - ss(.865, .87, q)) - .34 * ss(.93, .945, q) - .1 * ss(.985, 1, q); }
  function grezzo() { for (var i = 0; i < N; i++) { dati[i * 4] = ALTO; dati[i * 4 + 1] = 0; } }
  grezzo();

  var S = Scena3D(tela, {
    fov: 30, luce: 1.05,
    studio: { alto: '#2c3a42', basso: '#0a0f12', luci: [['#eaf4ff', 9, -9, 8, -2, 3, 6, .1], ['#ffffff', 7, 2, 9, -8, 9, 1.4, .1], ['#ff8a4a', 5, 10, 3, 2, 2, 5, .1], ['#cfe6f5', 3, 7, 7, 7, 3, 3, .1], ['#8fb0c4', 2, -8, 3, 8, 6, 1.6, .1]] },
    crea: function (c) {
      var T = c.T, s = c.scena; c.gira = new T.Group(); s.add(c.gira);
      c.tex = new T.DataTexture(dati, N, 1, T.RGBAFormat, T.FloatType); c.tex.needsUpdate = true;
      c.u = { uP: { value: c.tex }, uUt: { value: new T.Vector4(0, 9, 0, 0) } };
      var NR = 300, NA = 160, ps = [], ix = [], j;
      for (i = 0; i <= NR + 2; i++) for (j = 0; j <= NA; j++) { var r = i > NR ? 1 : R0 + (1 - R0) * i / NR, a = j / NA * Math.PI * 2; ps.push(Math.cos(a) * r * R, i > NR ? (i === NR + 1 ? 2 : 3) : (i === 0 ? 4 : 1), Math.sin(a) * r * R); }
      for (i = 0; i < NR + 2; i++) for (j = 0; j < NA; j++) { var k = i * (NA + 1) + j; ix.push(k, k + 1, k + NA + 1, k + 1, k + NA + 2, k + NA + 1); }
      var g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(ps, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(new Float32Array(ps.length).fill(1), 3)); g.setIndex(ix);
      var m = c.mat = new T.MeshStandardMaterial({ metalness: 1, roughness: .3, side: T.DoubleSide });
      m.onBeforeCompile = function (o) {
        Object.assign(o.uniforms, c.u);
        var leg = 'uniform sampler2D uP;vec2 pr(float q){float x=clamp(q,0.,1.)*511.;int i=int(floor(x));vec4 a=texelFetch(uP,ivec2(i,0),0),b=texelFetch(uP,ivec2(min(i+1,511),0),0);return mix(a.xy,b.xy,fract(x));}';
        o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vO;varying vec3 vRag;varying vec3 vSu;varying vec3 vMon;varying float vLato;' + leg)
          .replace('#include <beginnormal_vertex>', 'vec2 rd=normalize(position.xz);float tp=position.y;vLato=step(1.5,tp)*step(tp,3.5);vec3 objectNormal=vLato>.5?vec3(rd.x,0.,rd.y):vec3(0.,1.,0.);')
          .replace('#include <begin_vertex>', 'float q0=length(position.xz)/5.;vec3 transformed=vec3(position.x,tp>2.5&&tp<3.5?0.:pr(q0).x,position.z);if(tp>3.5)transformed.y=-.4;vO=transformed;vRag=normalize(normalMatrix*vec3(rd.x,0.,rd.y));vSu=normalize(normalMatrix*vec3(0.,1.,0.));vMon=(modelMatrix*vec4(transformed,1.)).xyz;');
        o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vO;varying vec3 vRag;varying vec3 vSu;varying vec3 vMon;varying float vLato;uniform vec4 uUt;' + leg + 'float ca(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ca(i),ca(i+vec2(1,0)),f.x),mix(ca(i+vec2(0,1)),ca(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return no(p)*.5+no(p*2.1+3.)*.28+no(p*4.7+8.)*.15+no(p*11.)*.07;}float gM;vec3 gR;')
          .replace('#include <color_fragment>', '#include <color_fragment>\nfloat q=length(vO.xz)/5.;vec2 pp=vLato>.5?vec2(atan(vO.z,vO.x)*7.,vO.y*1.6):vO.xz;gM=vLato>.5?smoothstep(.9,1.,pr(1.).y):smoothstep(.35,.75,pr(q).y);float f1=fb(pp*2.3);vec3 cro=mix(vec3(.075,.06,.055),vec3(.22,.15,.11),smoothstep(.35,.7,f1))*(.7+.6*no(pp*22.));float qn=vLato>.5?vO.y*.16:q;float ri=no(vec2(qn*900.,1.));vec3 luc=vec3(.72,.755,.78)*(.9+.14*ri);diffuseColor.rgb=mix(cro,luc,gM);float fo=9.;for(int i=0;i<6;i++){float a=float(i)*1.0472+.3;fo=min(fo,length(vO.xz-vec2(cos(a),sin(a))*1.02));}float bu=vLato>.5?0.:smoothstep(.19,.175,fo);diffuseColor.rgb*=1.-.97*bu;float om=length(vMon.xz-uUt.xz-vec2(.16,.1));diffuseColor.rgb*=1.-.75*exp(-om*om*3.2)*smoothstep(1.6,0.,uUt.y);')
          .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(.92,.2+.12*no(vec2(qn*260.,4.)),gM);')
          .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor=mix(.35,1.,gM)*(1.-bu);')
          .replace('#include <normal_fragment_maps>', 'gR=normalize(vRag);if(vLato<.5){float e=1./511.;float dy=(pr(q+e).x-pr(q-e).x)/(2.*e*5.);normal=normalize(vSu-gR*dy);}else{normal=gR;gR=normalize(vSu);}float b1=fb(pp*4.),bx=fb(pp*4.+vec2(.06,0.))-b1,by=fb(pp*4.+vec2(0.,.06))-b1;normal=normalize(normal+(1.-gM)*(gR*bx+cross(gR,vSu)*by)*7.);')
          .replace('#include <lights_fragment_maps>', '\n#ifdef USE_ENVMAP\nirradiance+=getIBLIrradiance(geometryNormal);if(gM<.05){radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);}else{vec3 tr=normalize(gR-geometryNormal*dot(gR,geometryNormal));float w=0.;vec3 so=vec3(0.);for(int i=-3;i<=3;i++){float k=float(i)/3.;float p=exp(-k*k*2.2);so+=p*getIBLRadiance(geometryViewDir,normalize(geometryNormal+tr*k*.34*gM),material.roughness);w+=p;}radiance+=so/w;}\n#endif\n');
      };
      c.disco = new T.Mesh(g, m); c.disco.frustumCulled = false; c.gira.add(c.disco);
      /* tavola, griffe, montante con utensile */
      var fer = new T.MeshStandardMaterial({ color: '#1d2529', metalness: .8, roughness: .45 }), gri = new T.MeshStandardMaterial({ color: '#8d9aa2', metalness: 1, roughness: .34 }), oro = new T.MeshStandardMaterial({ color: '#e2a33c', metalness: 1, roughness: .25 }), ros = new T.MeshPhysicalMaterial({ color: '#d9531c', roughness: .35, clearcoat: .8 });
      var tav = new T.Mesh(new T.CylinderGeometry(6.5, 6.5, .7, 90), fer); tav.position.y = -.62; c.gira.add(tav);
      for (i = 0; i < 4; i++) { var gg = new T.Group(); gg.rotation.y = i * Math.PI / 2 + .5; [[1.5, .5, 1, 5.75, .0], [.75, 1.0, .9, 5.47, .25]].forEach(function (b) { var x = new T.Mesh(new T.RoundedBoxGeometry(b[0], b[1], b[2], 3, .05), gri); x.position.set(b[3], b[4], 0); gg.add(x); }); c.gira.add(gg); }
      c.ut = new T.Group(); s.add(c.ut); function bx(w, h, z, y, mt, x) { var o = new T.Mesh(new T.RoundedBoxGeometry(w, h, z, 3, .04), mt); o.position.set(x || 0, y, 0); c.ut.add(o); return o; }
      var ins = new T.Mesh(new T.CylinderGeometry(.17, .13, .11, 4), oro); ins.position.y = .1; ins.rotation.y = .785; c.ut.add(ins); bx(.3, 1.1, .3, .68, gri, .08); bx(.62, .7, .62, 1.5, fer, .08); bx(.9, .16, .9, 1.92, ros, .08); bx(.86, 9, .86, 6.5, new T.MeshStandardMaterial({ color: '#93a1a9', metalness: .55, roughness: .42 }), .08);
      /* trucioli */
      var ri = new T.CatmullRomCurve3(Array.from({ length: 22 }, function (_, i) { var a = i * .62; return new T.Vector3(Math.cos(a) * .075, i * .017 - .18, Math.sin(a) * .075); })), tg = new T.TubeGeometry(ri, 44, .016, 4, false); c.NT = 110;
      c.tru = new T.InstancedMesh(tg, new T.MeshStandardMaterial({ color: '#e9c48c', metalness: 1, roughness: .28, side: T.DoubleSide }), c.NT); c.tru.frustumCulled = false; s.add(c.tru); c.tv = []; for (i = 0; i < c.NT; i++) c.tv.push({ v: 0, p: new T.Vector3(0, -50, 0), d: new T.Vector3(), r: new T.Vector3() }); c.kt = 0; c.og = new T.Object3D();
      var l = new T.DirectionalLight('#dbeeff', 1.1); l.position.set(-7, 7, 9); s.add(l);

      c.rag = new T.Raycaster(); c.pl = new T.Plane(new T.Vector3(0, 1, 0), -1.1); c.pt = new T.Vector2(); c.hit = new T.Vector3(); c.mano = -9; c.x = new T.Vector3(-3.6, 6, 4.9); c.dir = -1; c.qa = 1.06; c.fin = false; c.vr = 1; c.giro = 0; c.imp = 0;
      var hero = tela.closest('.hero');
      hero.addEventListener('pointermove', function (e) { var b = tela.getBoundingClientRect(); c.pt.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); c.rag.setFromCamera(c.pt, c.cam); if (c.rag.ray.intersectPlane(c.pl, c.hit)) { var r = Math.hypot(c.hit.x, c.hit.z); if (r < R * 1.06 && r > R * R0) { c.mano = c.t; c.vuole = c.hit.clone(); } } }, { passive: true });
      nuovo.addEventListener('click', function () { grezzo(); c.tex.needsUpdate = true; c.fin = false; c.qa = 1.06; c.dir = -1; c.sporco = true; if (c.reduce) c.passo(.01); });
      if (c.reduce) { for (i = 0; i < N; i++) { dati[i * 4] = meta[i]; dati[i * 4 + 1] = 1; } c.fin = true; }
      c.sporco = true;
    },
    inquadra: function (c) {
      var a = c.cam.aspect; if (c.stretto) { c.cam.position.set(0, 13.5, 15.5); c.cam.lookAt(0, .4, 0); c.cam.position.multiplyScalar(Math.min(1.9, .98 / Math.min(1, a) * .92)); }
      else { c.cam.position.set(-1.9, 9.2, 14.6); c.cam.lookAt(-1.9, .9, 0); c.cam.position.addScaledVector(new c.T.Vector3(0, 9.2, 14.6).normalize(), Math.max(0, 1.6 - a) * 9); }
      /* sposta il punto di vista: il pezzo sta a destra e in basso, il titolo resta libero */
      if (!c.stretto) c.cam.setViewOffset(c.w, c.h, -c.w * .13, -c.h * .1, c.w, c.h); else c.cam.clearViewOffset();
    },
    muovi: function (c, dt) {
      var M = Math, libera = c.t - c.mano > 1.4, x = c.x, tolto = 0, i;
      if (c.reduce) { x.set(9, 12, 0); }
      else if (!libera) { var h = c.vuole, r = M.hypot(h.x, h.z), q = r / R, id = M.max(0, M.min(N - 1, M.round(q * (N - 1)))); var k = 1 - M.exp(-dt * 15); x.x += (h.x - x.x) * k; x.z += (h.z - x.z) * k; var ql = M.hypot(x.x, x.z) / R, il = M.max(0, M.min(N - 1, M.round(ql * (N - 1)))); x.y += ((ql > 1.0 ? ALTO + .2 : dati[il * 4] - .02) - x.y) * (1 - M.exp(-dt * 12)); }
      else if (!c.fin) { var giunto = M.abs(M.hypot(x.x, x.z) / R - c.qa) < .03 && x.y < ALTO + .45; if (giunto) c.qa += c.dir * dt * .21; if (c.qa < R0) c.qa = R0; var an = c.stretto ? .9 : 2.2, ia = M.max(0, M.min(N - 1, M.round(c.qa * (N - 1)))); k = 1 - M.exp(-dt * 13); x.x += (M.cos(an) * c.qa * R - x.x) * k; x.z += (M.sin(an) * c.qa * R - x.z) * k; x.y += ((c.qa > 1.04 ? ALTO + .25 : meta[ia]) - x.y) * (1 - M.exp(-dt * 16)); }
      else { x.x += (-7.5 - x.x) * dt * 1.2; x.y += (9 - x.y) * dt * 1.6; }
      /* taglio */
      var qx = M.hypot(x.x, x.z) / R, ir = M.round(qx * (N - 1)), prim = c.ulti === undefined ? ir : c.ulti, lo = M.max(M.round(R0 * N), M.min(ir, prim) - 5), hi = M.min(N - 1, M.max(ir, prim) + 5); c.ulti = ir;
      if (qx < 1.03 && x.y < ALTO + .1 && !c.reduce) for (i = lo; i <= hi; i++) { var a = dati[i * 4], fatto = dati[i * 4 + 1] > .5, b = !fatto ? meta[i] : (libera ? a : M.max(meta[i] - .42, a - dt * .22 * (1 - M.abs(i - ir) / 6))); if (!fatto || b < a - 1e-5) { tolto += fatto ? .4 : 1; dati[i * 4] = M.min(a, b); dati[i * 4 + 1] = 1; } }
      if (tolto) { c.tex.needsUpdate = true; c.sporco = true; c.imp = 1; } else c.imp *= M.exp(-dt * 9);
      if (!c.fin) { c.fin = true; for (i = M.round(R0 * N) + 2; i < N; i++) if (dati[i * 4 + 1] < .5) { c.fin = false; break; } if (!c.fin && c.qa <= R0) { for (; i < N && dati[i * 4 + 1] < .5; i++); c.qa = M.min(1.06, i / N + .05); } }
      c.u.uUt.value.set(x.x, M.max(0, x.y - 1.0), x.z, 0); c.ut.position.copy(x); c.ut.position.x += M.random() * .012 * c.imp; c.ut.rotation.y = .3;
      c.vr += (((c.fin && libera) ? .1 : 1) - c.vr) * dt * .9; if (!c.reduce) c.giro -= dt * 3.1 * c.vr; c.gira.rotation.y = c.giro;
      /* trucioli: partono lungo la tangente */
      if (c.imp > .3 && !c.reduce) for (var n = 0; n < 2; n++) { var t = c.tv[c.kt = (c.kt + 1) % c.NT], rx = x.x / (qx * R + .01), rz = x.z / (qx * R + .01), ve = 2.5 + M.random() * 3.5; t.v = 1.6; t.p.copy(x); t.p.y += .05; t.d.set(-rz * ve + rx * (M.random() - .1) * 3, 2.6 + M.random() * 3.4, rx * ve + rz * (M.random() - .1) * 3); t.r.set(M.random() * 9, M.random() * 9, M.random() * 9); t.s = .6 + M.random() * 1.3; }
      for (i = 0; i < c.NT; i++) { t = c.tv[i]; if (t.v > 0) { t.v -= dt; t.d.y -= 11 * dt; t.p.addScaledVector(t.d, dt); } c.og.position.copy(t.p); c.og.rotation.set(t.r.x * t.v, t.r.y * t.v, t.r.z); c.og.scale.setScalar(t.v > 0 ? t.s : 0); c.og.updateMatrix(); c.tru.setMatrixAt(i, c.og.matrix); } c.tru.instanceMatrix.needsUpdate = true;
      /* quote */
      var giu = M.max(0, ALTO - dati[M.max(0, M.min(N - 1, ir)) * 4]); c.tq = (c.tq || 0) + dt;
      if (c.tq > .06 || c.reduce) { c.tq = 0; if (c.reduce || (c.fin && libera)) { diam.textContent = nf.format(2100); prof.textContent = 'finito'; } else { diam.textContent = nf.format(M.round(M.min(1, qx) * 2100)); prof.textContent = nf.format(M.round(giu * 210)) + ' mm'; }
        if (c.sporco) { c.sporco = false; var p = 'M', y; for (i = 0; i < 130; i++) { var u = i / 129, e = M.min(N - 1, M.round((R0 + (1 - R0) * u) * (N - 1))); y = 46 - dati[e * 4] * 26; p += (i ? 'L' : '') + (u * 300).toFixed(1) + ' ' + y.toFixed(1); } sez.setAttribute('d', p + 'L300 46L0 46Z'); } }
    }
  });
})();
