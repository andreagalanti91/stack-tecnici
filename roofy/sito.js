/* Roofy. Un tetto a due falde fatto con la tegola Toscana, tegola per tegola.
   Dove passa il dito le tegole si sollevano e tornano a posto; il colore si cambia per tutto il tetto.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta la foto di un tetto vero. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-tetto]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Colori della gamma RoofyHobby: tinta base, seconda tinta della fiammatura, quanto si vede */
  var GAMMA = [['Terracotta', [.76, .44, .27], [.68, .37, .22], .25], ['Terre Senesi', [.86, .63, .38], [.76, .47, .27], .55], ['Terre Volterrane', [.74, .50, .27], [.58, .34, .18], .6], ['Rosso Siena', [.66, .29, .21], [.55, .22, .17], .35], ['Terre Livornesi', [.60, .27, .19], [.30, .16, .15], .85], ['Ardesia', [.25, .27, .31], [.18, .20, .23], .3]];
  var scelto = 0, tocco = false, cambia = function () {}, btn = $('[data-colore]'), nome = d.querySelector('[data-nome]');
  btn.forEach(function (b) { b.addEventListener('click', function () { tocco = true; scelto = +b.dataset.colore; btn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); nome.textContent = GAMMA[scelto][0]; cambia(); }); });
  hero.querySelector('[data-usa]').addEventListener('click', function () { var f = d.querySelector('[name="messaggio"]'); if (tocco && !f.value) f.value = 'Colore: ' + GAMMA[scelto][0] + '\nMisure del tetto: '; });

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!gl) { hero.classList.add('statico'); return; }

  var COL = 13, RIG = 8, LU = 1.2, PA = 1.02, ALFA = .50, SA = Math.sin(ALFA), CA = Math.cos(ALFA), MX = COL / 2, CIMA = 2.3;
  /* Profilo della Toscana: un coppo e un piano. z va dal colmo alla gronda */
  function prof(x, z) {
    var c = .32, r = .235 + z / LU * .035, dx = x - c, h = 0, nx = 0, ny = 1;
    if (Math.abs(dx) < r) { h = Math.sqrt(r * r - dx * dx) * 1.04; nx = dx / r; ny = Math.max(.02, h / r); }
    else { var b = Math.min(1, Math.max(0, 1 - Math.abs(x - .955) / .035)); h = b * .05; nx = (x > .955 ? 1 : -1) * (b > 0 && b < 1 ? .7 : 0); }
    var l = Math.hypot(nx, ny); return [h, nx / l, ny / l];
  }
  var xs = []; (function () { var i, c = .32, r = .27; for (i = 0; i <= 3; i++) xs.push(.05 * i / 3); for (i = 0; i <= 22; i++) xs.push(c - r * Math.cos(Math.PI * i / 22)); for (i = 1; i <= 8; i++) xs.push(c + r + (.915 - c - r) * i / 8); for (i = 1; i <= 6; i++) xs.push(.915 + .085 * i / 6); xs.sort(function (a, b) { return a - b; }); })();
  var F = new Tre.Forma(), q = 5, i, j;
  function ombra(x, z) { var o = 1, a = x - .59; if (a > 0) o = .52 + .48 * Math.min(1, a / .20); if (x < .06) o = .62 + .38 * x / .06; return o; }
  for (i = 0; i < xs.length - 1; i++) for (j = 0; j < q; j++) {
    var P = [[i, j], [i, j + 1], [i + 1, j + 1], [i + 1, j]].map(function (k) { var x = xs[k[0]], z = k[1] / q * LU, p = prof(x, z); return [[x, p[0] + z * .055, z], [p[1], p[2], 0], [ombra(x, z), z / LU, 0]]; });
    F.quad(P[0][0], P[1][0], P[2][0], P[3][0], [P[0][1], P[1][1], P[2][1], P[3][1]], [P[0][2], P[1][2], P[2][2], P[3][2]]);
  }
  for (i = 0; i < xs.length - 1; i++) { var a = prof(xs[i], LU), b = prof(xs[i + 1], LU), y = LU * .055; F.quad([xs[i], a[0] + y, LU], [xs[i], a[0] + y - .05, LU], [xs[i + 1], b[0] + y - .05, LU], [xs[i + 1], b[0] + y, LU], [0, .15, .98], [[1, 1, 1], [.7, 1, 1], [.7, 1, 1], [1, 1, 1]]); }
  var nT = F.conta(), vT = new Float32Array(F.v);
  /* Colmo: mezzo coppo coricato sulla cresta */
  var K = new Tre.Forma(); for (i = 0; i < 20; i++) { var t0 = Math.PI * (i / 20 * 1.16 - .08), t1 = Math.PI * ((i + 1) / 20 * 1.16 - .08), R0 = .30, R1 = .335, u = function (t, r, x) { return [x, Math.sin(t) * r, Math.cos(t) * r]; }, m = function (t) { return [0, Math.sin(t), Math.cos(t)]; };
    K.quad(u(t0, R0, 0), u(t1, R0, 0), u(t1, R1, 1.12), u(t0, R1, 1.12), [m(t0), m(t1), m(t1), m(t0)], [[1, .5, 0], [1, .5, 0], [1, .9, 0], [1, .9, 0]]); K.quad(u(t0, R1, 1.12), u(t1, R1, 1.12), u(t1, R1 - .05, 1.12), u(t0, R1 - .05, 1.12), [1, .1, 0], [[1, 1, 1], [1, 1, 1], [.7, 1, 1], [.7, 1, 1]]); }
  var nK = K.conta(), vK = new Float32Array(K.v);
  /* Legno: tavolato, listelli, travetti e la mantovana del timpano */
  var L = new Tre.Forma();
  function asse(c, s, falda) { var pts = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]; pts.forEach(function (n) { var e = [n[1], n[2], n[0]], f = Tre.cro(n, e), V = function (p, o) { var v = [(n[0] + e[0] * p + f[0] * o) * s[0] + c[0], (n[1] + e[1] * p + f[1] * o) * s[1] + c[1], (n[2] + e[2] * p + f[2] * o) * s[2] + c[2]]; return falda ? inclina(v, falda) : v; }; var N = falda ? [n[0], n[1] * CA - n[2] * SA, (n[1] * SA + n[2] * CA) * falda] : n; L.quad(V(-1, -1), V(1, -1), V(1, 1), V(-1, 1), N, [s[0] > 2 ? 0 : 1, 0, 0]); }); }
  function inclina(v, f) { return [v[0], CIMA + v[1] * CA - v[2] * SA, (v[1] * SA + v[2] * CA) * f]; }
  var lung = RIG * PA + .1;
  [1, -1].forEach(function (f) { asse([0, -.20, lung / 2], [MX, .035, lung / 2], f); for (var k = 0; k <= RIG; k++) asse([0, -.10, .16 + k * PA], [MX, .06, .05], f); for (k = 0; k < 7; k++) asse([-MX + .3 + k * (COL - .6) / 6, -.42, lung / 2 + .15], [.09, .17, lung / 2 + .25], f); asse([-MX - .05, -.22, lung / 2], [.05, .24, lung / 2 + .05], f); asse([MX + .05, -.22, lung / 2], [.05, .24, lung / 2 + .05], f); });
  var legno = L.carica(gl);

  var VS = `uniform mat4 M;uniform float T,I;uniform vec4 Q;layout(location=0) in vec3 a;layout(location=1) in vec3 n;layout(location=2) in vec3 u;layout(location=3) in vec4 p;layout(location=4) in float z;
out vec3 w,q,k;out vec2 l;out float s,al,on;
vec3 gx(vec3 v,float t){float c=cos(t),e=sin(t);return vec3(v.x,v.y*c-v.z*e,v.y*e+v.z*c);}
vec3 gz(vec3 v,float t){float c=cos(t),e=sin(t);return vec3(v.x*c-v.y*e,v.x*e+v.y*c,v.z);}
void main(){float r=fract(sin(dot(p.xyz,vec3(12.9,78.2,37.7)))*43758.5),r2=fract(r*91.3);s=r;k=u;l=a.xz;
  float e=clamp(I*1.0-(p.w),0.,1.);e=1.-pow(1.-e,3.);float alza=z+(1.-e)*(5.+3.*r);al=alza;
  vec3 v=a-vec3(.5,0.,.6);float gi=min(alza,1.4);v=gz(gx(v,-gi*(.28+.3*r2)),gi*(r-.5)*.8);vec3 N=gz(gx(n,-gi*(.28+.3*r2)),gi*(r-.5)*.8);
  float f=p.z;
  if(f==0.){v+=vec3(p.x+.5,p.y+alza*1.1,.6);w=v;q=N;}
  else{v+=vec3(.5,alza*1.05,.6);v.x=(f<0.?1.-v.x:v.x)+p.x;v.z+=p.y;if(f<0.)N.x=-N.x;
    w=vec3(v.x,Q.x+v.y*Q.z-v.z*Q.y,(v.y*Q.y+v.z*Q.z)*f);q=vec3(N.x,N.y*Q.z-N.z*Q.y,(N.y*Q.y+N.z*Q.z)*f);}
  on=p.x*.075+p.y*.05+.5;gl_Position=M*vec4(w,1.);}`;
  var LUCE = `uniform vec3 O;const vec3 S=normalize(vec3(-.62,.86,.55));
vec3 luce(vec3 c,vec3 N,vec3 w,float occ,float lu){vec3 V=normalize(O-w);float df=max(dot(N,S),0.),h=.5+.5*N.y,sp=pow(max(dot(reflect(-S,N),V),0.),22.);
  vec3 k=c*(vec3(1.32,1.24,1.10)*df*mix(.45,1.,occ)+mix(vec3(.24,.17,.13),vec3(.40,.50,.62),h)*occ)+sp*lu*vec3(1.,.97,.9)*occ;return sqrt(clamp(k/(1.+max(k-.75,0.)*.5),0.,1.));}`;
  var FS = `in vec3 w,q,k;in vec2 l;in float s,al,on;uniform vec3 A1,A2,B1,B2;uniform vec2 F;uniform float C;out vec4 o;` + LUCE + `
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){vec3 N=normalize(q);bool dietro=!gl_FrontFacing;if(dot(N,O-w)<0.)N=-N;
  vec2 t=l+s*17.;float m=smoothstep(.32,.74,v(t*vec2(2.6,1.7))*.65+v(t*vec2(9.,5.))*.35),g=v(l*vec2(150.,60.)+s*40.);
  vec3 a=mix(A1,A2,m*F.x+(s-.5)*.35*F.x),b=mix(B1,B2,m*F.y+(s-.5)*.35*F.y);float on2=smoothstep(on-.03,on+.03,C*1.9-.3);
  vec3 c=mix(a,b,on2)*(.90+.16*s+.10*(g-.5));c*=c;
  float giu=1.-smoothstep(.0,.5,al),occ=k.x*mix(1.,mix(.34,1.,smoothstep(.12,.34,k.y)),giu*(1.-k.z));
  if(k.y<0.)occ=1.;o=vec4(luce(c,N,w,occ,.10),1.);}`;
  var VL = 'uniform mat4 M;layout(location=0) in vec3 a;layout(location=1) in vec3 n;layout(location=2) in vec3 u;out vec3 w,q,k;void main(){w=a;q=n;k=u;gl_Position=M*vec4(a,1.);}';
  var FL = 'in vec3 w,q,k;out vec4 o;' + LUCE + 'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}void main(){vec3 N=normalize(q);if(dot(N,O-w)<0.)N=-N;vec2 t=k.x<.5?w.xz*vec2(1.5,34.):vec2(w.x*30.,(w.z+w.y)*1.5);vec2 i=floor(t),f=fract(t);f=f*f*(3.-2.*f);float v=mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);vec3 c=mix(vec3(.72,.50,.30),vec3(.86,.66,.43),v);o=vec4(luce(c*c,N,w,.78,.02),1.);}';
  var G, GL; try { G = Tre.prog(gl, VS, FS, []); GL = Tre.prog(gl, VL, FL, []); } catch (e) { hero.classList.add('statico'); console.warn(e.message); return; }

  /* Posti: x, distanza dal colmo, falda, turno di posa (dalla gronda in su, come si fa in cantiere) */
  var posti = [], colmi = [], f; [1, -1].forEach(function (f) { for (j = 0; j < RIG; j++) for (i = 0; i < COL; i++) posti.push(i - MX, j * PA + .02, f, (RIG - 1 - j) * .20 + (f > 0 ? i : COL - i) * .045); });
  for (i = 0; i < COL; i++) colmi.push(i - MX, CIMA + .12, 0, RIG * .20 + i * .06 + .3);
  var NP = posti.length / 4, alz = new Float32Array(NP), vel = new Float32Array(NP), alzK = new Float32Array(COL), bA = gl.createBuffer();
  function monta(v, ist, al) {
    var o = gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, v, gl.STATIC_DRAW);
    for (var i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12); }
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(ist), gl.STATIC_DRAW); gl.enableVertexAttribArray(3); gl.vertexAttribPointer(3, 4, gl.FLOAT, false, 0, 0); gl.vertexAttribDivisor(3, 1);
    gl.bindBuffer(gl.ARRAY_BUFFER, al.b); gl.bufferData(gl.ARRAY_BUFFER, al.v, gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(4); gl.vertexAttribPointer(4, 1, gl.FLOAT, false, 0, 0); gl.vertexAttribDivisor(4, 1); gl.bindVertexArray(null); return o;
  }
  var oT = monta(vT, posti, { b: bA, v: alz }), oK = monta(vK, colmi, { b: gl.createBuffer(), v: alzK });

  hero.classList.add('vivo');
  var s = { i: 0, c: 0 }, da = 0, a_ = 0, vivo = true, m = [0, 0], mt = [0, 0], punta = null, O = [0, 0, 0], raggio = null, raf = 0;
  gsap.to(s, { i: 3.6, duration: 2.7, ease: 'none', delay: .15 });
  cambia = function () { if (s.c > .5) da = a_; a_ = scelto; s.c = 0; gsap.killTweensOf(s, 'c'); gsap.to(s, { c: 1, duration: 1.1, ease: 'power1.inOut', onComplete: function () { da = a_; s.c = 0; } }); };
  function muovi(e) { var r = tela.getBoundingClientRect(); punta = [(e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2]; if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; }
  hero.addEventListener('pointermove', muovi); hero.addEventListener('pointerdown', muovi); hero.addEventListener('pointerleave', function () { punta = null; }); hero.addEventListener('pointerup', function (e) { if (e.pointerType !== 'mouse') punta = null; }); hero.addEventListener('pointercancel', function () { punta = null; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.DEPTH_TEST);
  gsap.ticker.add(function (t, dt) {
    if (!vivo) return; dt = Math.min(dt, 40) / 1000; m[0] += (mt[0] - m[0]) * .05; m[1] += (mt[1] - m[1]) * .05;
    var W = tela.clientWidth, H = tela.clientHeight, asp = W / H, tel = W < 800; Tre.misura(tela, 1.75); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var az = (tel ? -.50 : -.46) + m[0] * .10, el = .50 + m[1] * .05, dist = tel ? 25 : 17.5, c = tel ? [-.6, 0, 1.2] : [-1.1, .2, 1.4]; O = [Math.sin(az) * Math.cos(el) * dist + c[0], Math.sin(el) * dist + c[1], Math.cos(az) * Math.cos(el) * dist + c[2]];
    var fv = .52, dx = tel ? .16 : .36, dy = tel ? -.12 : -.34, V = Tre.guarda(O, c, [0, 1, 0]), M = Tre.mul(Tre.lente(fv, asp, dx, dy, .5, 80), V);
    /* dove il dito tocca la falda davanti */
    var X = null, S = null; if (punta) { var th = Math.tan(fv / 2), rx = (punta[0] - dx) * th * asp, ry = (punta[1] - dy) * th, D = [V[0] * rx + V[1] * ry - V[2], V[4] * rx + V[5] * ry - V[6], V[8] * rx + V[9] * ry - V[10]], n = [0, CA, SA], de = Tre.dot(D, n); if (de < 0) { var kk = (Tre.dot([0, CIMA + .2, 0], n) - Tre.dot(O, n)) / de; X = O[0] + D[0] * kk; S = ((O[2] + D[2] * kk) * CA - (O[1] + D[1] * kk - CIMA) * SA); } }
    var pronto = s.i > 3.2;
    for (var i = 0; i < NP; i++) {
      var px = posti[i * 4] + .5, ps = posti[i * 4 + 1] + .55, fa = posti[i * 4 + 2], b = 0;
      if (X !== null && fa > 0 && pronto) { var r2 = (px - X) * (px - X) + (ps - S) * (ps - S) * .9; b = Math.exp(-r2 / 1.7) * 1.15; if (b < .03) b = 0; }
      if (pronto) { var on = ((t * .32) % 2.2) * 14 - 10 - (px + ps * .4); b += .16 * Math.exp(-on * on * .5); }   /* un soffio di vento ogni tanto */
      vel[i] += ((b - alz[i]) * 95 - vel[i] * 11) * dt; alz[i] = Math.max(-.015, alz[i] + vel[i] * dt);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, bA); gl.bufferSubData(gl.ARRAY_BUFFER, 0, alz);
    gl.useProgram(GL.p); gl.uniformMatrix4fv(GL.u.M, false, M); gl.uniform3fv(GL.u.O, O); gl.bindVertexArray(legno.o); gl.drawArrays(gl.TRIANGLES, 0, legno.n);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.M, false, M); gl.uniform3fv(G.u.O, O); gl.uniform1f(G.u.I, s.i); gl.uniform4f(G.u.Q, CIMA, SA, CA, 0); gl.uniform1f(G.u.C, s.c);
    var A = GAMMA[da], B = GAMMA[a_]; gl.uniform3fv(G.u.A1, A[1]); gl.uniform3fv(G.u.A2, A[2]); gl.uniform3fv(G.u.B1, B[1]); gl.uniform3fv(G.u.B2, B[2]); gl.uniform2f(G.u.F, A[3], B[3]);
    gl.bindVertexArray(oT); gl.drawArraysInstanced(gl.TRIANGLES, 0, nT, NP); gl.bindVertexArray(oK); gl.drawArraysInstanced(gl.TRIANGLES, 0, nK, COL);
  });
})();

/* Misura del tetto: due cursori, un disegno, i metri quadri. Funziona anche senza WebGL */
(function () {
  'use strict';
  var r = document.querySelector('[data-calcolo]'); if (!r) return;
  var q = function (s) { return r.querySelector(s); }, L = q('#lung'), F = q('#fal'), M = q('#mod'), tipo = 'due', btn = Array.prototype.slice.call(r.querySelectorAll('[data-tipo]')), testo = '';
  /* dal catalogo 2026: tegole al metro quadro, tegole per pacco, chili al metro quadro */
  var CAT = { toscana: [9.6, 10, 4.5], medicea: [8.4, 10, 3.82], marsigliese: [14.6, 10, 5.7], senese: [7.1, 10, 4.22], 'canada-t': [8, 10, 3.6], etrusca: [8.7, 17, 4] };
  function n(v) { return String(v).replace('.', ','); }
  function p(a) { return 'M' + a.map(function (x) { return x[0].toFixed(1) + ' ' + x[1].toFixed(1); }).join('L') + 'Z'; }
  function disegna() {
    var l = +L.value, f = +F.value, g = tipo === 'gazebo', mq = tipo === 'due' ? 2 * l * f : tipo === 'una' ? l * f : 2 * l * f / 2 * 1;
    /* assonometria: x lungo il colmo, z verso di noi */
    var s = Math.min(26, 430 / (l + f * 1.1)), P = function (x, y, z) { return [320 + (x - l / 2) * s * .92 - z * s * .52, 262 - y * s * .9 + (x - l / 2) * s * .22 + z * s * .34]; }, h = Math.max(1.6, f * .34), al = 2.2;
    if (tipo === 'due') { var w = f * .88; q('[data-dietro]').setAttribute('d', p([P(0, h, 0), P(l, h, 0), P(l, 0, -w), P(0, 0, -w)])); q('[data-falda]').setAttribute('d', p([P(0, h, 0), P(l, h, 0), P(l, 0, w), P(0, 0, w)])); q('[data-muro]').setAttribute('d', p([P(0, h * .92, 0), P(0, 0, w * .92), P(0, -al, w * .92), P(0, -al, -w * .92), P(0, 0, -w * .92)]) + p([P(0, 0, w * .92), P(l, 0, w * .92), P(l, -al, w * .92), P(0, -al, w * .92)])); }
    if (tipo === 'una') { q('[data-dietro]').setAttribute('d', ''); q('[data-falda]').setAttribute('d', p([P(0, h, -f / 2), P(l, h, -f / 2), P(l, 0, f / 2), P(0, 0, f / 2)])); q('[data-muro]').setAttribute('d', [[.02, f * .42], [.98, f * .42], [.02, -f * .42], [.98, -f * .42]].map(function (c) { var x = c[0] * l, e = .16, y = h * (.5 - c[1] / f); return p([P(x - e, y, c[1]), P(x + e, y, c[1]), P(x + e, -al, c[1]), P(x - e, -al, c[1])]); }).join('')); }
    if (g) { var a = l / 2, b = f / 2, ha = Math.max(1.2, Math.min(a, b) * .7), c = [a, ha, 0], A = Math.sqrt(b * b + ha * ha), B = Math.sqrt(a * a + ha * ha); mq = l * A + f * B; q('[data-dietro]').setAttribute('d', p([P(0, 0, -b), P(l, 0, -b), P.apply(null, c)]) + p([P(l, 0, -b), P(l, 0, b), P.apply(null, c)])); q('[data-falda]').setAttribute('d', p([P(0, 0, b), P(l, 0, b), P.apply(null, c)]) + p([P(0, 0, -b), P(0, 0, b), P.apply(null, c)])); q('[data-muro]').setAttribute('d', [[.06, b * .88], [.94, b * .88], [.06, -b * .88], [.94, -b * .88]].map(function (k) { var x = k[0] * l, e = .14; return p([P(x - e, .2, k[1]), P(x + e, .2, k[1]), P(x + e, -al, k[1]), P(x - e, -al, k[1])]); }).join('')); }
    q('[data-nf]').textContent = tipo === 'due' ? 'Falda, dal colmo alla gronda' : tipo === 'una' ? 'Profondità' : 'Larghezza';
    q('[data-ol]').textContent = n(l) + ' m'; q('[data-of]').textContent = n(f) + ' m'; q('[data-mq]').textContent = Math.round(mq) + ' m²';
    var c = CAT[M.value], pacchi = Math.ceil(mq * c[0] / c[1]), nome = M.options[M.selectedIndex].text;
    q('[data-pacchi]').textContent = 'Circa ' + pacchi + ' pacchi, ' + Math.round(mq * c[2]) + ' kg in tutto. Colmi e pezzi speciali si contano a parte.';
    testo = { due: 'Tetto a due falde', una: 'Tettoia', gazebo: 'Gazebo' }[tipo] + ', ' + n(l) + ' x ' + n(f) + ' metri, circa ' + Math.round(mq) + ' m² da coprire, modello ' + nome + ', circa ' + pacchi + ' pacchi.';
  }
  btn.forEach(function (b) { b.addEventListener('click', function () { tipo = b.dataset.tipo; btn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); disegna(); }); });
  [L, F, M].forEach(function (i) { i.addEventListener('input', disegna); });
  q('[data-manda]').addEventListener('click', function () { var f = document.querySelector('[name="messaggio"]'); f.value = testo + (f.value && f.value.indexOf('m²') < 0 ? '\n' + f.value : ''); });
  disegna();
})();
