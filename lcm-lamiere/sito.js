/* Apertura: un foglio di lamiera viene tagliato dal laser, lo sfrido cade, i lembi si piegano.
   L'angolo di piega resta in mano a chi guarda, trascinando il pezzo o la barra.
   I fori sulla faccia sono il marchio LCM. */
(function () {
  'use strict';
  var d = document, tela = d.querySelector('[data-lamiera]'), barra = d.querySelector('[data-angolo]'), gradi = d.querySelector('[data-gradi]'), titolo = d.querySelector('[data-largo]');
  var mat = Array.prototype.slice.call(d.querySelectorAll('[data-metallo]'));
  var toccata = 0;
  function segna(b) { mat.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); }
  function largo(a) { var q = Math.max(0, Math.min(1, a / 90)); titolo.style.setProperty('--w', ((innerWidth < 961 ? 108 : 118) - (innerWidth < 961 ? 16 : 32) * q).toFixed(1)); gradi.textContent = Math.round(a) + '°'; barra.style.setProperty('--q', q); if (Date.now() - toccata > 500) barra.value = a; }
  largo(90);
  if (!window.Scena3D || !tela) return;

  /* Misure dello sviluppo: base, quattro lembi e due bordi ripiegati */
  var W = 5.4, H = 4.4, D = 1.45, L = .24, B = .5, G = .12, t = .085, RAG = L / (Math.PI / 2);
  var FW = W - .3, FH = H - .3;   /* larghezza dei lembi sopra/sotto e ai lati */
  var LOGO = [[[12,617],[34,617],[34,838],[166,838],[166,855],[12,855]], [[52,615],[167,615],[167,660],[150,660],[150,633],[72,633],[72,803],[150,803],[150,773],[167,773],[167,820],[52,820]], [[87,662],[103,662],[118.5,696],[134,662],[150,662],[150,772],[133,772],[133,708],[118.5,738],[104,708],[104,772],[87,772]]]
    .map(function (p) { return p.map(function (q) { return [(q[0] - 89) * .0122 - 1.05, (735 - q[1]) * .0122]; }); });
  function cerchio(x, y, r, n) { var a = []; n = n || 28; for (var i = 0; i < n; i++) { var k = -i / n * Math.PI * 2; a.push([x + r * Math.cos(k), y + r * Math.sin(k)]); } return a; }
  function asola(x, y, w, h) { var a = [], r = w / 2, i; for (i = 0; i <= 10; i++) a.push([x + r * Math.cos(i / 10 * Math.PI), y + h / 2 - r + r * Math.sin(i / 10 * Math.PI)]); for (i = 0; i <= 10; i++) a.push([x - r * Math.cos(i / 10 * Math.PI), y - h / 2 + r - r * Math.sin(i / 10 * Math.PI)]); return a; }
  var foriBase = LOGO.slice(); for (var i = 0; i < 6; i++) foriBase.push(asola(.95 + i * .27, 0, .13, 2.5));
  [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(function (s) { foriBase.push(cerchio(s[0] * (W / 2 - .3), s[1] * (H / 2 - .3), .085)); });
  /* lembo: contorno e fori in coordinate proprie, x verso l'esterno */
  function lembo(w, prof, fori) { return { w: w, prof: prof, fori: fori }; }
  var alto = lembo(FW, D, [cerchio(D / 2, -2, .13), cerchio(D / 2, 2, .13), cerchio(D / 2, 0, .36, 44)]), lato = lembo(FH, D, [asola(D / 2, 1.1, .26, 1.1), asola(D / 2, -1.1, .26, 1.1)]), bordo = lembo(FH - .5, B, [cerchio(B / 2, 1.2, .09), cerchio(B / 2, -1.2, .09)]);
  var LEMBI = [{ l: alto, a: Math.PI / 2, e: H / 2 }, { l: alto, a: -Math.PI / 2, e: H / 2 }, { l: lato, a: 0, e: W / 2, b: bordo }, { l: lato, a: Math.PI, e: W / 2, b: bordo }];

  Scena3D(tela, {
    fov: 28, luce: 1.0, ombre: true,
    studio: { alto: '#f4f6f7', basso: '#c4b5b0', luci: [['#ffffff', 5, -7, 4, 7, 6, 5, .1], ['#ffffff', 4, 9, 2, 4, 1, 9, .1], ['#ffffff', 3, 0, 1, 12, 10, .8, .1], ['#24282b', 1, 4, 4, 9, 1.6, 6, .1], ['#ff6a45', 1.6, 0, -9, 3, 12, 2, .1]] },
    crea: function (c) {
      var T = c.T, s = c.scena, bottoni = mat;
      c.m = new T.MeshPhysicalMaterial({ metalness: 1, roughness: .34, color: '#aab0b4', side: T.DoubleSide });
      c.m.onBeforeCompile = function (o) {
        o.vertexShader = o.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aF;varying vec2 vF;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvF=aF;');
        o.fragmentShader = o.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vF;float cs(float x){return fract(sin(x*127.1)*43758.5453);}float ln(vec2 p){float y=p.y*70.,i=floor(y),f=fract(y);float a=mix(cs(i+floor(p.x*.7)*7.),cs(i+1.+floor(p.x*.7)*7.),f),b=mix(cs(i+floor(p.x*.7+1.)*7.),cs(i+1.+floor(p.x*.7+1.)*7.),f);return mix(a,b,smoothstep(0.,1.,fract(p.x*.7)));}')
          .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nfloat sp=ln(vF);roughnessFactor=clamp(roughnessFactor+(sp-.5)*.2,.08,1.);')
          .replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb*=.93+.1*ln(vF*vec2(1.,1.7)+9.);');
      };
      function sagoma(p, fori) { var sh = new T.Shape(p.map(function (q) { return new T.Vector2(q[0], q[1]); })); (fori || []).forEach(function (f) { sh.holes.push(new T.Path(f.map(function (q) { return new T.Vector2(q[0], q[1]); }))); }); return sh; }
      function piano(geo, f) { var P = geo.attributes.position, a = new Float32Array(P.count * 2); for (var i = 0; i < P.count; i++) { var q = f(P.getX(i), P.getY(i)); a[i * 2] = q[0]; a[i * 2 + 1] = q[1]; } geo.setAttribute('aF', new T.BufferAttribute(a, 2)); return geo; }
      function pezzo(p, fori, f) { var g = new T.ExtrudeGeometry(sagoma(p, fori), { depth: t - .02, bevelEnabled: true, bevelSize: .008, bevelThickness: .01, bevelSegments: 2, curveSegments: 8 }); g.translate(0, 0, -t / 2 + .01); var m = new T.Mesh(piano(g, f || function (x, y) { return [x, y]; }), c.m); m.castShadow = m.receiveShadow = true; return m; }
      function rett(x0, x1, y0, y1) { return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]; }

      c.tutto = new T.Group(); s.add(c.tutto); c.finito = new T.Group(); c.tutto.add(c.finito);
      c.finito.add(pezzo(rett(-W / 2, W / 2, -H / 2, H / 2), foriBase));
      c.pieghe = [];
      /* la striscia che si curva: arco di lunghezza fissa, raggio che cambia con l'angolo */
      function curva(w, aF) {
        var N = 12, g = new T.BufferGeometry(), v = (N + 1) * 8, ix = [], i;
        g.setAttribute('position', new T.BufferAttribute(new Float32Array(v * 3), 3)); g.setAttribute('normal', new T.BufferAttribute(new Float32Array(v * 3), 3));
        for (i = 0; i < N; i++) for (var k = 0; k < 4; k++) { var a = i * 8 + k * 2; ix.push(a, a + 8, a + 1, a + 1, a + 8, a + 9); }
        g.setIndex(ix); var f = new Float32Array(v * 2); for (i = 0; i <= N; i++) for (k = 0; k < 8; k++) { var q = aF(L * i / N, (k % 2 ? 1 : -1) * w / 2); f[(i * 8 + k) * 2] = q[0]; f[(i * 8 + k) * 2 + 1] = q[1]; } g.setAttribute('aF', new T.BufferAttribute(f, 2));
        var m = new T.Mesh(g, c.m); m.castShadow = m.receiveShadow = true; m.frustumCulled = false;
        m.userData.piega = function (th) {
          var P = g.attributes.position.array, Q = g.attributes.normal.array, R = th > .001 ? L / th : 1e4;
          for (var i = 0; i <= N; i++) { var f = th * i / N, x = th > .001 ? R * Math.sin(f) : L * i / N, z = th > .001 ? -R * (1 - Math.cos(f)) : 0, nx = Math.sin(f), nz = Math.cos(f);
            for (var k = 0; k < 8; k++) { var o = (i * 8 + k) * 3, y = (k % 2 ? 1 : -1) * w / 2, su = k < 2 ? 1 : k < 4 ? -1 : (k % 2 ? 1 : -1), yy = k < 4 ? y : (k < 6 ? -w / 2 : w / 2);
              P[o] = x + nx * su * t / 2; P[o + 1] = yy; P[o + 2] = z + nz * su * t / 2; Q[o] = k < 4 ? nx * su : 0; Q[o + 1] = k < 4 ? 0 : (k < 6 ? -1 : 1); Q[o + 2] = k < 4 ? nz * su : 0; } }
          g.attributes.position.needsUpdate = g.attributes.normal.needsUpdate = true;
        };
        return m;
      }
      function piega(padre, x, l, aF) {
        var a = new T.Group(); a.position.x = x; padre.add(a); var st = curva(l.w, function (u, v) { return aF(u, v); }); a.add(st);
        var f = new T.Group(); a.add(f); f.add(pezzo(rett(0, l.prof, -l.w / 2, l.w / 2), l.fori, function (u, v) { return aF(u + L, v); }));
        return { f: f, set: function (th) { st.userData.piega(th); var R = th > .001 ? L / th : 1e4; f.position.set(th > .001 ? R * Math.sin(th) : L, 0, th > .001 ? -R * (1 - Math.cos(th)) : 0); f.rotation.y = th; } };
      }
      LEMBI.forEach(function (o) {
        var g = new T.Group(); g.rotation.z = o.a; c.finito.add(g); var ca = Math.cos(o.a), sa = Math.sin(o.a);
        function mondo(e) { return function (u, v) { var x = e + u; return [x * ca - v * sa, x * sa + v * ca]; }; }
        var p = piega(g, o.e, o.l, mondo(o.e)), q = o.b && piega(p.f, o.l.prof, o.b, mondo(o.e + L + o.l.prof)); c.pieghe.push({ p: p, q: q });
      });

      /* percorsi del laser: prima i fori, poi il contorno */
      var perc = foriBase.map(function (p) { return p; });
      LEMBI.forEach(function (o) { var ca = Math.cos(o.a), sa = Math.sin(o.a); function gira(e) { return function (q) { var x = q[0] + e; return [x * ca - q[1] * sa, x * sa + q[1] * ca]; }; } perc = perc.concat(o.l.fori.map(function (f) { return f.map(gira(o.e + L)); })); if (o.b) perc = perc.concat(o.b.fori.map(function (f) { return f.map(gira(o.e + 2 * L + o.l.prof)); })); });
      var X = W / 2, Y = H / 2, a = FW / 2, b = FH / 2, e = bordo.w / 2, X1 = X + L + D, X2 = X1 + L + B, Y1 = Y + L + D;
      var cont = [[-a, Y], [-a, Y1], [a, Y1], [a, Y], [X, Y], [X, b], [X1, b], [X1, e], [X2, e], [X2, -e], [X1, -e], [X1, -b], [X, -b], [X, -Y], [a, -Y], [a, -Y1], [-a, -Y1], [-a, -Y], [-X, -Y], [-X, -b], [-X1, -b], [-X1, -e], [-X2, -e], [-X2, e], [-X1, e], [-X1, b], [-X, b], [-X, Y]];
      perc.push(cont); c.X2 = X2; c.Y1 = Y1;
      var pos = [], ss = [], ix = [], tot = 0; c.punti = [];
      perc.forEach(function (p) {
        for (var i = 0; i < p.length; i++) { var u = p[i], v = p[(i + 1) % p.length], l = Math.hypot(v[0] - u[0], v[1] - u[1]) || 1e-6, nx = -(v[1] - u[1]) / l * .024, ny = (v[0] - u[0]) / l * .024, k = pos.length / 3;
          pos.push(u[0] + nx, u[1] + ny, 0, u[0] - nx, u[1] - ny, 0, v[0] + nx, v[1] + ny, 0, v[0] - nx, v[1] - ny, 0); ss.push(tot, tot, tot + l, tot + l); ix.push(k, k + 1, k + 2, k + 2, k + 1, k + 3); c.punti.push([tot, u, v, l]); tot += l; }
        tot += .5;   /* il salto a vuoto tra un taglio e l'altro */
      });
      c.tot = tot; var gr = new T.BufferGeometry(); gr.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); gr.setAttribute('s', new T.Float32BufferAttribute(ss, 1)); gr.setIndex(ix);
      c.solco = new T.Mesh(gr, new T.ShaderMaterial({ transparent: true, side: T.DoubleSide, depthWrite: false, uniforms: { uS: { value: 0 } }, vertexShader: 'attribute float s;varying float vS;void main(){vS=s;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying float vS;uniform float uS;void main(){float e=uS-vS;if(e<0.)discard;float k=exp(-e*.35);vec3 c=mix(vec3(.05,.03,.03),mix(vec3(1.,.28,.05),vec3(1.,.95,.8),smoothstep(.6,1.,k)),smoothstep(.03,.5,k));gl_FragColor=vec4(c,.95);}' }));
      c.solco.position.z = t / 2 + .012; c.tutto.add(c.solco);
      /* foglio intero, telaio di sfrido, tondelli */
      var FX = X2 + .32, FY = Y1 + .32; c.foglio = pezzo(rett(-FX, FX, -FY, FY)); c.tutto.add(c.foglio);
      c.sfrido = [pezzo(rett(-FX, FX, -FY, FY), [cont])].concat(perc.slice(0, -1).map(function (p) { return pezzo(p); })); c.sfrido.forEach(function (m, i) { m.userData.v = [(Math.random() - .5) * (i ? 2.2 : .5), (Math.random() - .5) * 1.5, Math.random() * 6.3]; c.tutto.add(m); });
      /* testa del laser, luce e scintille */
      c.testa = new T.Group(); var ug = new T.MeshPhysicalMaterial({ color: '#1b1d1f', metalness: .3, roughness: .35, clearcoat: .6 }), ot = new T.MeshStandardMaterial({ color: '#d59a4a', metalness: 1, roughness: .25 });
      [[.05, .2, .34, .3, ot], [.24, .24, .5, .72, ug], [.34, .34, 1.4, 1.7, ug]].forEach(function (q) { var m = new T.Mesh(new T.CylinderGeometry(q[1], q[0], q[2], 28), q[4]); m.rotation.x = Math.PI / 2; m.position.z = q[3]; m.castShadow = true; c.testa.add(m); });
      c.luce = new T.PointLight('#ffb46a', 0, 5, 1.6); c.luce.position.z = .35; c.testa.add(c.luce); c.tutto.add(c.testa);
      var N = 260, sg = c.sg = new T.BufferGeometry(); c.sp = new Float32Array(N * 3).fill(99); c.sv = new Float32Array(N * 3); c.sa = new Float32Array(N); c.sk = 0; sg.setAttribute('position', new T.BufferAttribute(c.sp, 3)); sg.setAttribute('a', new T.BufferAttribute(c.sa, 1)); c.px = { value: 4 };
      c.scin = new T.Points(sg, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { p: c.px }, vertexShader: 'attribute float a;uniform float p;varying float v;void main(){v=a;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=p*(.4+a);}', fragmentShader: 'varying float v;void main(){if(v<=0.)discard;float r=length(gl_PointCoord-.5);gl_FragColor=vec4(mix(vec3(1.,.8,.35),vec3(1.,1.,.92),v),smoothstep(.5,.15,r)*min(1.,v*2.));}' })); c.scin.frustumCulled = false; c.tutto.add(c.scin);

      var l = new T.DirectionalLight('#ffffff', 2.1); l.position.set(-5, 8, 10); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 5; l.shadow.bias = -.0006; l.shadow.normalBias = .02; var k = l.shadow.camera; k.left = -9; k.right = 9; k.top = 9; k.bottom = -9; k.near = 1; k.far = 32; s.add(l);
      var om = new T.Mesh(new T.PlaneGeometry(60, 40), new T.ShadowMaterial({ color: '#5a0a00', opacity: .42 })); om.position.z = -4.2; om.receiveShadow = true; s.add(om);

      c.ang = 0; c.detto = 90; c.meta = 90; c.fase = 'taglio'; c.att = 0; c.mx = c.my = 0; c.vel = 1; c.muro = om;
      function metallo(b) { segna(b); c.m.color.set(b.dataset.col); c.m.roughness = +b.dataset.rug; }
      metallo(bottoni[0]);
      bottoni.forEach(function (b) { b.addEventListener('click', function () { metallo(b); if (c.reduce) { c.passo(.01); return; } c.fase = 'taglio'; c.att = 0; c.vel = 1.5; c.meta = 90; }); });
      barra.addEventListener('input', function () { toccata = Date.now(); c.meta = +barra.value; if (c.fase === 'taglio') { c.fase = 'cade'; c.att = .6; } if (c.reduce) { c.ang = c.meta; c.passo(.01); } });
      var giu = null; tela.addEventListener('pointerdown', function (e) { giu = [e.clientX, c.meta]; tela.setPointerCapture(e.pointerId); });
      tela.addEventListener('pointermove', function (e) { if (giu && c.fase === 'pezzo') { c.meta = Math.max(0, Math.min(90, giu[1] + (e.clientX - giu[0]) * .3)); } });
      ['pointerup', 'pointercancel'].forEach(function (n) { tela.addEventListener(n, function () { giu = null; }); });
      addEventListener('pointermove', function (e) { c.mx = e.clientX / innerWidth - .5; c.my = e.clientY / innerHeight - .5; }, { passive: true });
      if (c.reduce) { c.fase = 'pezzo'; c.ang = 90; c.giro = 1; c.testa.position.z = 16; }
    },
    inquadra: function (c) {
      var z = c.stretto ? 25 : Math.max(20.5, 34 / c.cam.aspect); c.cam.position.set(0, 0, z); c.px.value = c.r.getPixelRatio() * (c.stretto ? 5 : 8);
      var L2 = 2 * z * Math.tan(14 * Math.PI / 180) * c.cam.aspect; c.centro = c.stretto ? [0, 0] : [L2 * .2, .55]; c.scala = c.stretto ? Math.min(1, L2 / 11.4) : 1;
    },
    muovi: function (c, dt) {
      var M = Math, tu = c.tutto; c.att += dt; if (c.giro === undefined) c.giro = 0;
      var tagl = c.fase === 'taglio', S = tagl ? c.att * c.tot / 3.9 * c.vel : c.tot;
      if (tagl && S >= c.tot) { c.fase = 'cade'; c.att = 0; c.sfrido.forEach(function (m) { m.position.set(0, 0, 0); m.rotation.set(0, 0, 0); }); }
      if (c.fase === 'cade' && c.att > 1.15) { c.fase = 'pezzo'; }
      var intero = tagl; c.foglio.visible = intero; c.solco.visible = tagl; c.solco.material.uniforms.uS.value = S; c.finito.visible = !intero;
      c.sfrido.forEach(function (m, i) { m.visible = c.fase === 'cade' || (c.fase === 'pezzo' && !c.reduce && c.att < 3); if (m.visible) { var q = c.att, v = m.userData.v; m.position.set(v[0] * q * .35, -4.6 * q * q * (i ? 1.25 : 1), -(i ? 1.3 : 1.1) * M.min(1, q * 2.4) - q * .6); m.rotation.set(v[1] * q * (i ? 2 : .35), v[0] * q * (i ? 2 : .3), v[1] * q * .5); } });
      /* posizione della testa */
      if (tagl) { var p = c.punti, a = 0, b = p.length - 1; while (a < b) { var m = (a + b + 1) >> 1; if (p[m][0] <= S) a = m; else b = m - 1; } var q = M.min(1, (S - p[a][0]) / p[a][3]), vivo = S - p[a][0] <= p[a][3], x = p[a][1][0] + (p[a][2][0] - p[a][1][0]) * q, y = p[a][1][1] + (p[a][2][1] - p[a][1][1]) * q;
        c.testa.position.x += (x - c.testa.position.x) * (vivo ? .85 : .5); c.testa.position.y += (y - c.testa.position.y) * (vivo ? .85 : .5); c.testa.position.z += (.12 - c.testa.position.z) * M.min(1, dt * 8); c.luce.intensity = vivo ? 14 + 8 * M.random() : 0;
        if (vivo && !c.reduce) for (var n = 0; n < 5; n++) { var k = c.sk = (c.sk + 1) % c.sa.length, an = M.random() * 6.28, ve = 1.5 + M.random() * 4.5; c.sp[k * 3] = x; c.sp[k * 3 + 1] = y; c.sp[k * 3 + 2] = .1; c.sv[k * 3] = M.cos(an) * ve; c.sv[k * 3 + 1] = M.sin(an) * ve + 1.5; c.sv[k * 3 + 2] = M.random() * 3; c.sa[k] = 1; }
      } else { c.testa.position.z += (16 - c.testa.position.z) * M.min(1, dt * 2.2); c.luce.intensity = 0; }
      c.testa.visible = c.testa.position.z < 12;
      for (n = 0; n < c.sa.length; n++) if (c.sa[n] > 0) { c.sa[n] -= dt * 1.9; c.sv[n * 3 + 1] -= 11 * dt; c.sp[n * 3] += c.sv[n * 3] * dt; c.sp[n * 3 + 1] += c.sv[n * 3 + 1] * dt; c.sp[n * 3 + 2] += c.sv[n * 3 + 2] * dt; } c.sg.attributes.position.needsUpdate = c.sg.attributes.a.needsUpdate = true;
      /* piega */
      var mira = c.fase === 'pezzo' ? c.meta : 0; if (!c.reduce) c.ang += (mira - c.ang) * (1 - M.exp(-dt * (tagl ? 30 : 5.2)));
      var g = c.ang / 90; c.pieghe.forEach(function (o, i) { var f = M.max(0, M.min(1, g * 1.12 - (i > 1 ? .12 : 0))); if (o.q) { o.q.set(M.min(1, g * 1.6) * M.PI / 2); } o.p.set(f * M.PI / 2); });
      if (M.abs(c.ang - (c.detto || 0)) > .2) { c.detto = c.ang; largo(c.ang); }
      /* il foglio nasce sdraiato sul banco, poi si alza verso chi guarda */
      c.giro += ((c.fase === 'pezzo' ? 1 : 0) - c.giro) * (1 - M.exp(-dt * 3)); var r = c.giro, sc = c.scala * (c.stretto ? .82 + .3 * r * g : .8 + .28 * r * g);
      tu.scale.setScalar(sc); tu.position.set(c.centro[0], c.centro[1], .4);
      tu.rotation.set(-.52 * (1 - r) + .3 * r + c.my * .18 + M.sin(c.t * .6) * .015, .26 * (1 - r) - .62 * r + c.mx * .3 + M.sin(c.t * .45) * .03, -.1 * (1 - r) + .02 * r);
    }
  });
})();
