/* Diemig. Il pezzo della foto (tubo flangiato con le finestre fresate) in 3D: il cursore ne fa da uno a cinquecento, tutti uguali.
   Una sola geometria disegnata in copie; oltre i 40 pezzi si usa la versione leggera.
   Senza WebGL2, senza JavaScript o con "riduci movimento" al suo posto resta la foto dei pezzi veri. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-serie]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();
  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true }); if (!gl) return;

  /* Geometria: x,z in pianta, y in altezza */
  function pezzo(NA, NF) {
    var v = [], ix = [], TAU = Math.PI * 2;
    function P(x, y, z, a, b, c) { v.push(x, y, z, a, b, c); return v.length / 6 - 1; }
    function quad(a, b, c, e) { ix.push(a, b, c, a, c, e); }
    function cono(r0, y0, r1, y1, dentro, salta) {                                                  /* parete di rivoluzione */
      var dr = r1 - r0, dy = y1 - y0, l = Math.hypot(dr, dy) || 1, nr = dy / l, ny = -dr / l, s = dentro ? -1 : 1, i;
      for (i = 0; i < NA; i++) { if (salta && salta(i)) continue; var a = i / NA * TAU, b = (i + 1) / NA * TAU, A = Math.cos(a), B = Math.sin(a), C = Math.cos(b), D = Math.sin(b);
        quad(P(r0 * A, y0, r0 * B, nr * A * s, ny * s, nr * B * s), P(r0 * C, y0, r0 * D, nr * C * s, ny * s, nr * D * s), P(r1 * C, y1, r1 * D, nr * C * s, ny * s, nr * D * s), P(r1 * A, y1, r1 * B, nr * A * s, ny * s, nr * B * s)); }
    }
    function corona(r0, r1, y, s) { for (var i = 0; i < NA; i++) { var a = i / NA * TAU, b = (i + 1) / NA * TAU; quad(P(r0 * Math.cos(a), y, r0 * Math.sin(a), 0, s, 0), P(r1 * Math.cos(a), y, r1 * Math.sin(a), 0, s, 0), P(r1 * Math.cos(b), y, r1 * Math.sin(b), 0, s, 0), P(r0 * Math.cos(b), y, r0 * Math.sin(b), 0, s, 0)); } }
    function forata(r0, r1, y, s, n, rc, rh) {                                                      /* faccia della flangia, con i fori */
      for (var k = 0; k < n; k++) { var c = (k + .5) / n * TAU, m = TAU / n / 2, X = rc * Math.cos(c), Z = rc * Math.sin(c), bordo = [], q = Math.max(4, Math.round(NF / 4)), i;
        for (i = 0; i < q; i++) bordo.push([r1, -m + 2 * m * i / q]); for (i = 0; i < q; i++) bordo.push([r1 + (r0 - r1) * i / q, m]); for (i = 0; i < q; i++) bordo.push([r0, m - 2 * m * i / q]); for (i = 0; i < q; i++) bordo.push([r0 + (r1 - r0) * i / q, -m]);
        var pt = bordo.map(function (b) { return [b[0] * Math.cos(c + b[1]), b[0] * Math.sin(c + b[1])]; });
        pt.forEach(function (p, i) { var o = pt[(i + 1) % pt.length], a = Math.atan2(p[1] - Z, p[0] - X), b = Math.atan2(o[1] - Z, o[0] - X); quad(P(X + rh * Math.cos(a), y, Z + rh * Math.sin(a), 0, s, 0), P(p[0], y, p[1], 0, s, 0), P(o[0], y, o[1], 0, s, 0), P(X + rh * Math.cos(b), y, Z + rh * Math.sin(b), 0, s, 0)); }); }
    }
    function fori(y0, y1, n, rc, rh) { for (var k = 0; k < n; k++) { var c = (k + .5) / n * TAU, X = rc * Math.cos(c), Z = rc * Math.sin(c); for (var i = 0; i < NF; i++) { var a = i / NF * TAU, b = (i + 1) / NF * TAU; quad(P(X + rh * Math.cos(a), y0, Z + rh * Math.sin(a), -Math.cos(a), 0, -Math.sin(a)), P(X + rh * Math.cos(b), y0, Z + rh * Math.sin(b), -Math.cos(b), 0, -Math.sin(b)), P(X + rh * Math.cos(b), y1, Z + rh * Math.sin(b), -Math.cos(b), 0, -Math.sin(b)), P(X + rh * Math.cos(a), y1, Z + rh * Math.sin(a), -Math.cos(a), 0, -Math.sin(a))); } } }
    var RI = .36, RO = .50, nw = 4, passo = NA / nw, larg = Math.round(passo * .5), parte = Math.round(passo * .25), W0 = .98, W1 = 2.42;
    function fin(i) { var k = ((i - parte) % passo + passo) % passo; return k < larg; }
    var c = .03;
    corona(RI, .47 - c, 0, -1); cono(.47 - c, 0, .47, c); cono(.47, c, .47, .50);                    /* codolo */
    forata(.47, 1, .50, -1, 6, .76, .085); cono(1, .50, 1, .72 - c); cono(1, .72 - c, 1 - c, .72); forata(RO, 1 - c, .72, 1, 6, .76, .085); fori(.50, .72, 6, .76, .085);
    cono(RO, .72, RO, W0); cono(RO, W0, RO, W1, false, fin); cono(RO, W1, RO, 2.52);                 /* tubo con le finestre */
    corona(RO, .62, 2.52, -1); cono(.62, 2.52, .62, 3 - c); cono(.62, 3 - c, .62 - c, 3); corona(RI + .04, .62 - c, 3, 1); cono(RI + .04, 3, RI, 2.96, true);
    cono(RI, 0, RI, W0, true); cono(RI, W0, RI, W1, true, fin); cono(RI, W1, RI, 2.96, true);
    for (var k = 0; k < nw; k++) { var a0 = (k * passo + parte) / NA * TAU, a1 = (k * passo + parte + larg) / NA * TAU;
      [[a0, -1], [a1, 1]].forEach(function (q) { var A = Math.cos(q[0]), B = Math.sin(q[0]), nx = B * q[1], nz = -A * q[1]; quad(P(RI * A, W0, RI * B, nx, 0, nz), P(RO * A, W0, RO * B, nx, 0, nz), P(RO * A, W1, RO * B, nx, 0, nz), P(RI * A, W1, RI * B, nx, 0, nz)); });
      for (var i = 0; i < larg; i++) { var u = a0 + (a1 - a0) * i / larg, w = a0 + (a1 - a0) * (i + 1) / larg; [[W0, 1], [W1, -1]].forEach(function (q) { quad(P(RI * Math.cos(u), q[0], RI * Math.sin(u), 0, q[1], 0), P(RO * Math.cos(u), q[0], RO * Math.sin(u), 0, q[1], 0), P(RO * Math.cos(w), q[0], RO * Math.sin(w), 0, q[1], 0), P(RI * Math.cos(w), q[0], RI * Math.sin(w), 0, q[1], 0)); }); }
    }
    return { v: new Float32Array(v), i: new Uint32Array(ix) };
  }
  var VS = `in vec3 a;in vec3 n;in vec3 u;uniform mat4 M;uniform float A,N,T;out vec3 w,q;out vec3 l;out float e;
void main(){float s=clamp(N-u.z,0.,1.);s=1.-pow(1.-s,3.);float c=cos(A),k=sin(A);l=a;                /* u: posto nella griglia e turno di ingresso */
  vec3 p=vec3(a.x*c-a.z*k,a.y,a.x*k+a.z*c)*mix(.0,1.,min(1.,s*1.6));p.y+=(1.-s)*(3.2+u.z*.002);p.xz+=u.xy;q=vec3(n.x*c-n.z*k,n.y,n.x*k+n.z*c);w=p;e=s;gl_Position=M*vec4(p,1.);}`;
  var FS = `in vec3 w,q,l;in float e;uniform vec3 O,F,D;uniform float G,Z;out vec4 o;
vec3 amb(vec3 r){vec3 c=mix(vec3(.012,.05,.09),vec3(.10,.20,.29),smoothstep(-.6,.9,r.y));
  c+=vec3(1.0,1.04,1.08)*smoothstep(.12,.75,r.y)*(.55+.45*smoothstep(.8,-.8,r.x));
  c+=vec3(1.7,1.75,1.8)*smoothstep(.26,.04,abs(r.x+.58))*smoothstep(-1.,-.55,r.y);
  c+=vec3(.75,.88,1.)*smoothstep(.16,.03,abs(r.x-.78))*smoothstep(-1.,-.55,r.y);return c;}
void main(){
  vec3 N=normalize(q),V=normalize(O-w);if(dot(N,V)<0.)N=-N;
  float gi=sin(l.y*260.)*.5+.5,la=1.-abs(normalize(q).y);N=normalize(N+vec3(0.,(gi-.5)*.045*la*G,0.));  /* righe di tornitura */
  vec3 R=reflect(-V,N);float df=max(dot(N,normalize(vec3(-.45,.95,.55))),0.),fr=pow(1.-max(dot(N,V),0.),5.);
  vec3 sp=amb(R);if(G<.5)sp=mix(vec3(dot(sp,vec3(.33))),sp,.6);
  vec3 c=D*(df*1.35+.22+.16*N.y)+sp*mix(F,vec3(1.),fr*.55);
  float r=length(l.xz),oc=1.;if(r<.41)oc=mix(.16,.8,smoothstep(1.7,3.0,l.y));                       /* dentro il foro la luce non arriva */
  oc*=mix(.42,1.,smoothstep(.0,.55,l.y));oc*=mix(.72,1.,smoothstep(0.,.30,abs(l.y-.72)+step(r,.52)*0.+step(.62,r)));c*=oc;
  float ne=smoothstep(Z*.95,Z*2.5,length(O-w));c=c/(1.+c*.28)*1.16;c=sqrt(clamp(c,0.,1.));c=mix(c,vec3(5.,38.,64.)/255.,ne);o=vec4(c,1.);}`;
  var VO = 'in vec3 a;in vec3 u;uniform mat4 M;uniform float N;out vec2 v;out float s;void main(){s=clamp(N-u.z,0.,1.);v=a.xy;gl_Position=M*vec4(a.x*1.9+u.x+.18,.002,a.y*1.9+u.y+.12,1.);}';
  var FO = 'in vec2 v;in float s;out vec4 o;void main(){float r=length(v);o=vec4(0.,.012,.03,(.62*smoothstep(1.,.18,r)+.25*smoothstep(.6,.3,r))*s*s);}';
  var A, B; try { A = Tre.prog(gl, VS, FS, ['a', 'n', 'u']); B = Tre.prog(gl, VO, FO, ['a', 'n', 'u']); } catch (e) { return; }

  /* Posti a nido d'ape, dal centro verso fuori */
  var MAX = 500, L = 2.32, g = [], i, j;
  for (i = -16; i <= 16; i++) for (j = -16; j <= 16; j++) { var x = (i + j / 2) * L, z = j * L * .866; g.push([x, z, Math.hypot(x, z * 1.02) + Math.atan2(z, x) * .001]); }
  g.sort(function (a, b) { return a[2] - b[2]; }); g = g.slice(0, MAX); var ist = new Float32Array(MAX * 3); g.forEach(function (p, i) { ist[i * 3] = p[0]; ist[i * 3 + 1] = p[1]; ist[i * 3 + 2] = i; });
  var bi = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bi); gl.bufferData(gl.ARRAY_BUFFER, ist, gl.STATIC_DRAW);
  function vao(v, ix, pas) {
    var o = gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, v, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, pas * 4, 0);
    if (pas > 3) { gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, pas * 4, 12); }
    gl.bindBuffer(gl.ARRAY_BUFFER, bi); gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 3, gl.FLOAT, false, 0, 0); gl.vertexAttribDivisor(2, 1);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW); gl.bindVertexArray(null); return { o: o, n: ix.length };
  }
  var p1 = pezzo(112, 28), p2 = pezzo(24, 8), alto = vao(p1.v, p1.i, 6), basso = vao(p2.v, p2.i, 6), ombra = vao(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), new Uint32Array([0, 1, 2, 0, 2, 3]), 3);

  var MAT = [[[.20, .215, .235], [.030, .034, .040], 1, 'ferro'], [[.80, .82, .84], [.10, .105, .11], 1, 'alluminio'], [[.045, .045, .045], [.62, .025, .045], 0, 'plastica']];
  var F = MAT[1][0].slice(), D = MAT[1][1].slice(), Gg = 1, mat = 1, cur = d.getElementById('qta'), out = hero.querySelector('[data-n]'), n = 1, vista = 1, toccato = false;
  function quanti(v) { return v <= 0 ? 1 : Math.max(1, Math.round(Math.pow(MAX, v / 100))); }
  function tondo(k) { return k > 100 ? Math.round(k / 10) * 10 : k; }
  function leggi() { n = tondo(quanti(+cur.value)); out.textContent = n; cur.setAttribute('aria-valuetext', n + (n === 1 ? ' pezzo' : ' pezzi')); }
  cur.addEventListener('input', function () { toccato = true; if (avvio) avvio.kill(); leggi(); });
  var btn = [].slice.call(hero.querySelectorAll('[data-m]')); btn.forEach(function (b) { b.addEventListener('click', function () { mat = +b.dataset.m; toccato = true; btn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); }); });
  hero.querySelector('[data-usa]').addEventListener('click', function () { var f = d.querySelector('[name="messaggio"]'); if (toccato && !f.value) f.value = 'Quantità: ' + n + '\nMateriale: ' + MAT[mat][3] + '\nPezzo: '; });
  leggi(); hero.classList.add('vivo');
  /* Apertura: un pezzo, poi una piccola serie. Si ferma appena si tocca il cursore */
  var s0 = { v: 0 }, avvio = gsap.to(s0, { v: 58, duration: 3.2, ease: 'power2.inOut', delay: 1.5, onUpdate: function () { cur.value = s0.v; leggi(); } });

  var vivo = true, ang = .3, m = [0, 0], mt = [0, 0], cam = 1; addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.DEPTH_TEST);
  gsap.ticker.add(function (t, dt) {
    if (!vivo) return; dt = Math.min(dt, 60) / 1000; var k = 1 - Math.exp(-dt * 6), i, K = MAT[mat];
    for (i = 0; i < 3; i++) { F[i] += (K[0][i] - F[i]) * k; D[i] += (K[1][i] - D[i]) * k; } Gg += (K[2] - Gg) * k; m[0] += (mt[0] - m[0]) * .05; m[1] += (mt[1] - m[1]) * .05;
    var dif = n - vista; vista += Math.abs(dif) < .02 ? dif : dif * (1 - Math.exp(-dt * 5)) + Math.sign(dif) * Math.min(Math.abs(dif), dt * 1.5); cam += (Math.sqrt(vista) - cam) * (1 - Math.exp(-dt * 3.2)); ang += dt * .42;
    var W = tela.clientWidth, H = tela.clientHeight, tel = W < 800; Tre.misura(tela, vista > 120 ? 1.25 : 1.6); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(5 / 255, 38 / 255, 64 / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var f1 = Math.min(1, (cam - 1) / 4), po = Math.min(1, (cam - 1) / 1.2) * (1 - f1),   /* po: con pochi pezzi il gruppo scende, per non finire sotto il titolo */
      dist = (tel ? 11 : 8.3) + (cam - 1) * (tel ? 5.4 : 3.9) + (tel ? 0 : 6 * Math.min(1, (cam - 1) / 1.2) * (1 - .85 * f1)), el = .40 + f1 * .16 + m[1] * .04, az = .35 + m[0] * .18, c = [0, 1.45 - f1 * .9, 0], occhio = [Math.sin(az) * Math.cos(el) * dist + c[0], Math.sin(el) * dist + c[1], Math.cos(az) * Math.cos(el) * dist + c[2]];
    var M = Tre.mul(Tre.lente(.62, W / H, tel ? 0 : .44 - f1 * .06 + .07 * po, tel ? .04 : .05 - f1 * .27 - .24 * po, .4, 160), Tre.guarda(occhio, c, [0, 1, 0])), q = Math.min(MAX, Math.ceil(vista));
    gl.useProgram(B.p); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); gl.uniformMatrix4fv(B.u.M, false, M); gl.uniform1f(B.u.N, vista); gl.bindVertexArray(ombra.o); gl.drawElementsInstanced(gl.TRIANGLES, 6, gl.UNSIGNED_INT, 0, q); gl.depthMask(true); gl.disable(gl.BLEND);
    var G = vista > 40 ? basso : alto; gl.useProgram(A.p); gl.uniformMatrix4fv(A.u.M, false, M); gl.uniform1f(A.u.A, ang); gl.uniform1f(A.u.N, vista); gl.uniform3fv(A.u.O, occhio); gl.uniform3fv(A.u.F, F); gl.uniform3fv(A.u.D, D); gl.uniform1f(A.u.G, Gg); gl.uniform1f(A.u.Z, dist);
    gl.bindVertexArray(G.o); gl.drawElementsInstanced(gl.TRIANGLES, G.n, gl.UNSIGNED_INT, 0, q);
  });
})();
