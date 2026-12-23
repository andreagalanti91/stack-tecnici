/* Ecos. Ottocento pezzi sparsi: tenendo premuto la pressa scende e ne fa una balla con le reggette.
   La forma della balla viene dai pezzi stessi, schiacciati contro le facce del cubo.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta l'immagine ferma della balla. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-pressa]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Richiesta guidata: le scelte compongono il messaggio, che resta modificabile */
  var guida = d.querySelector('[data-guida]'), msg = d.querySelector('[name="messaggio"]'), scritto = '';
  function componi() {
    var r = $('fieldset', guida).map(function (f) { var c = f.querySelector('input:checked'); return c ? f.querySelector('legend').textContent.trim() + ': ' + c.value : ''; }).filter(Boolean).join('\n');
    if (!msg.value || msg.value === scritto) { msg.value = scritto = r ? r + '\nRifiuto: ' : ''; }
  }
  guida.addEventListener('change', componi);

  /* Le cinque fasi: si accende quella che si sta leggendo */
  if ('IntersectionObserver' in window) {
    var fasi = $('[data-fase]'), figure = $('[data-figura]');
    var oss = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (!e.isIntersecting) return; var k = e.target.dataset.fase;
        fasi.forEach(function (f) { f.classList.toggle('on', f.dataset.fase === k); }); figure.forEach(function (f) { f.classList.toggle('on', f.dataset.figura === k); }); });
    }, { rootMargin: '-46% 0px -46% 0px' });
    fasi.forEach(function (f) { oss.observe(f); });
  }

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true }); if (!gl) { hero.classList.add('statico'); return; }

  /* Tre forme: lamiera accartocciata, fusto, tanica */
  var seme = 7; function caso() { seme = (seme * 16807) % 2147483647; return seme / 2147483647; }
  function foglio() {
    var q = 6, v = [], g = [], i, j; for (i = 0; i <= q; i++) for (j = 0; j <= q; j++) g.push([(i / q - .5) * 2 + (caso() - .5) * .2, (caso() - .5) * .75, (j / q - .5) * 1.6 + (caso() - .5) * .2]);
    for (i = 0; i < q; i++) for (j = 0; j < q; j++) { var a = g[i * (q + 1) + j], b = g[i * (q + 1) + j + 1], c = g[(i + 1) * (q + 1) + j + 1], e = g[(i + 1) * (q + 1) + j]; [a, b, c, a, c, e].forEach(function (p) { v.push(p[0], p[1], p[2], 0); }); }
    return new Float32Array(v);
  }
  function giro(prof, lati, quadro) {                                          /* solido di rivoluzione; quadro lo rende una tanica */
    var v = [], T = Math.PI * 2; function p(k, a) { var c = Math.cos(a), s = Math.sin(a), r = prof[k][0]; if (quadro) { var m = Math.pow(Math.pow(Math.abs(c), 5) + Math.pow(Math.abs(s), 5), -.2); c *= m * 1.15; s *= m * .72; } v.push(r * c, prof[k][1], r * s, 1); }
    for (var k = 0; k < prof.length - 1; k++) for (var i = 0; i < lati; i++) { var a = i / lati * T, b = (i + 1) / lati * T; p(k, a); p(k + 1, a); p(k + 1, b); p(k, a); p(k + 1, b); p(k, b); }
    return new Float32Array(v);
  }
  var fusto = giro([[0, -1.05], [.70, -1.05], [.74, -1], [.70, -.94], [.70, -.38], [.75, -.34], [.70, -.30], [.70, .30], [.75, .34], [.70, .38], [.70, .94], [.74, 1], [.70, 1.05], [.66, .98], [0, .98]], 28);
  var tanica = giro([[0, -1], [.74, -1], [.8, -.92], [.8, .6], [.7, .82], [.3, .9], [.24, .94], [.24, 1.14], [0, 1.14]], 28, true);

  var NX = 10, NY = 8, NZ = 10, N = NX * NY * NZ, B = [1.42, 1.06, 1.42];
  var COL = [[.93, .95, .96, .22], [.60, .66, .71, .22], [.12, .50, .20, .19], [.98, .72, .03, .13], [.05, .07, .10, .08], [.40, .74, .95, .12], [.86, .20, .08, .04]];
  function colore() { var r = caso(), i = 0; while (i < COL.length - 1 && r > COL[i][3]) { r -= COL[i][3]; i++; } return COL[i]; }
  var gruppi = [[], [], []];
  for (var x = 0; x < NX; x++) for (var y = 0; y < NY; y++) for (var z = 0; z < NZ; z++) {
    var h = caso(), f = h < .52 ? 0 : h < .78 ? 1 : 2, c = colore(), an = caso() * Math.PI * 2, al = (caso() * 2 - 1), ra = .7 + 1.75 * Math.pow(caso(), .6), ca = Math.sqrt(1 - al * al), ex = 1.06;
    gruppi[f].push(Math.cos(an) * ca * ra * ex, al * ra * .98, Math.sin(an) * ca * ra * 1.06,
      ((x + .5) / NX * 2 - 1) * B[0], ((y + .5) / NY * 2 - 1) * B[1], ((z + .5) / NZ * 2 - 1) * B[2],
      c[0] * c[0], c[1] * c[1], c[2] * c[2], caso());
  }
  var VS = `layout(location=0) in vec4 a;layout(location=1) in vec3 l;layout(location=2) in vec3 b;layout(location=3) in vec4 c;
uniform mat4 M;uniform float P,T;uniform vec3 B;out vec3 w,k;out float g;
vec3 gira(vec3 v,vec3 x,float a){float c=cos(a),s=sin(a);return v*c+cross(x,v)*s+x*dot(x,v)*(1.-c);}
void main(){float h=c.w,h2=fract(h*91.7),h3=fract(h*417.3);
  float q=clamp(P*1.45-h*.45,0.,1.);q=q*q*(3.-2.*q);
  vec3 x=normalize(vec3(h-.5,h2-.5,h3-.5)+.001);
  vec3 s=vec3(.17+.07*h2)*mix(1.,1.36,q);
  vec3 v=a.xyz;v+=q*.42*vec3(sin(v.y*7.+h*40.),sin(v.x*6.+h2*40.),sin(v.y*5.+v.x*4.+h3*40.))*mix(.5,1.,a.w);
  v=gira(v*s,x,h*6.28+T*(.12+.3*h2)*(1.-q));
  vec3 p=l;p.y+=sin(T*.5+h*30.)*.09;p.x+=cos(T*.37+h2*30.)*.07;
  p=mix(p,b,q)+v;vec3 m=B*(1.03-.10*h3*h3);p=mix(p,clamp(p,-m,m),smoothstep(.55,1.,q));
  w=p;k=c.rgb;g=q;gl_Position=M*vec4(p,1.);}`;
  var FS = `in vec3 w,k;in float g;uniform vec3 O,B;uniform float P,R;out vec4 o;
vec3 amb(vec3 r){vec3 c=mix(vec3(.02,.07,.17),vec3(.16,.34,.62),smoothstep(-.7,.9,r.y));c+=vec3(1.15)*smoothstep(.35,.85,r.y);
  c+=vec3(.9,.95,1.)*smoothstep(.24,.05,abs(r.x+.55))*smoothstep(-.6,.1,r.y);return c;}
void main(){vec3 N=normalize(cross(dFdx(w),dFdy(w))),V=normalize(O-w);if(dot(N,V)<0.)N=-N;
  vec3 L=normalize(vec3(-.5,.9,.62));float df=max(dot(N,L),0.),fr=pow(1.-max(dot(N,V),0.),5.);
  vec3 c=k*(df*1.45+.34+.24*N.y)+amb(reflect(-V,N))*(.075+.5*fr);
  vec3 e=abs(w)/B;float bordo=max(e.x,max(e.y,e.z));c*=mix(1.,mix(.18,1.,smoothstep(.80,1.0,bordo)),g*g);
  vec3 z=normalize(w);c*=mix(1.,.80+.20*smoothstep(-1.,.4,w.y/B.y),g);
  c=c/(1.+c*.24)*1.1;o=vec4(sqrt(clamp(c,0.,1.)),1.);}`;
  var VB = 'layout(location=0) in vec3 a;layout(location=1) in vec3 n;layout(location=2) in vec3 u;uniform mat4 M;uniform vec3 S,D;out vec3 w,q,m;void main(){w=a*S+D;q=n;m=u;gl_Position=M*vec4(w,1.);}';
  var FB = `in vec3 w,q,m;uniform vec3 O,K;uniform float A;out vec4 o;void main(){vec3 N=normalize(q),V=normalize(O-w);vec3 L=normalize(vec3(-.5,.9,.62));
  float df=max(dot(N,L),0.),sp=pow(max(dot(reflect(-L,N),V),0.),24.);vec3 c=K*(df*1.2+.36+.3*N.y)+sp*.35;c=c/(1.+c*.24)*1.1;o=vec4(sqrt(c)*A,A);}`;
  var VO = 'layout(location=0) in vec3 a;uniform mat4 M;uniform vec4 G;out vec2 v;void main(){v=a.xy;gl_Position=M*vec4(a.x*G.x,G.z,a.y*G.y,1.);}';
  var FO = 'in vec2 v;uniform float A;out vec4 o;void main(){float r=length(v);float s=smoothstep(1.,.1,r);o=vec4(vec3(.01,.06,.17)*0.,s*s*A);}';
  var G1, G2, G3; try { G1 = Tre.prog(gl, VS, FS, []); G2 = Tre.prog(gl, VB, FB, []); G3 = Tre.prog(gl, VO, FO, []); } catch (e) { hero.classList.add('statico'); console.warn(e.message); return; }

  var forme = [foglio(), fusto, tanica].map(function (v, i) {
    var o = gl.createVertexArray(); gl.bindVertexArray(o);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, v, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(gruppi[i]), gl.STATIC_DRAW);
    [[1, 3, 0], [2, 3, 12], [3, 4, 24]].forEach(function (a) { gl.enableVertexAttribArray(a[0]); gl.vertexAttribPointer(a[0], a[1], gl.FLOAT, false, 40, a[2]); gl.vertexAttribDivisor(a[0], 1); });
    gl.bindVertexArray(null); return { o: o, n: v.length / 4, q: gruppi[i].length / 10 };
  });
  /* Cubo unitario per piastra e reggette, quadrato per l'ombra */
  var cu = new Tre.Forma(); [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].forEach(function (n) { var u = [n[1], n[2], n[0]], t = Tre.cro(n, u), P = function (a, b) { return [n[0] + u[0] * a + t[0] * b, n[1] + u[1] * a + t[1] * b, n[2] + u[2] * a + t[2] * b]; }; cu.quad(P(-1, -1), P(1, -1), P(1, 1), P(-1, 1), n, [0, 0, 0]); });
  cu = cu.carica(gl); var pia = new Tre.Forma(); pia.quad([-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0], [0, 1, 0], [0, 0, 0]); pia = pia.carica(gl);

  hero.classList.add('vivo');
  var s = { p: 0, v: 0 }, giu = false, btn = hero.querySelector('[data-tieni]'), testo = btn.querySelector('span'), toccato = false, vivo = true, az = -.5, m = [0, 0], mt = [0, 0], reg = 0, colpo = 0;
  function premi(v) { giu = v; btn.classList.toggle('giu', v); }
  btn.addEventListener('pointerdown', function (e) { toccato = true; btn.setPointerCapture(e.pointerId); premi(true); });
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (n) { btn.addEventListener(n, function () { premi(false); }); });
  btn.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  btn.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); if (!e.repeat) { toccato = true; premi(true); } } });
  btn.addEventListener('keyup', function () { premi(false); }); btn.addEventListener('blur', function () { premi(false); });
  /* Si presenta da sola una volta, poi lascia fare */
  setTimeout(function () { if (!toccato) { giu = true; setTimeout(function () { if (!toccato) giu = false; }, 4200); } }, 1100);
  addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.DEPTH_TEST);
  function scatola(M, S, D, K, A) { gl.uniform3fv(G2.u.S, S); gl.uniform3fv(G2.u.D, D); gl.uniform3fv(G2.u.K, K); gl.uniform1f(G2.u.A, A); gl.drawArrays(gl.TRIANGLES, 0, cu.n); }
  gsap.ticker.add(function (t, dt) {
    if (!vivo) return; dt = Math.min(dt, 50) / 1000;
    if (giu) { s.v += (1.0 - s.v) * dt * 2.2; s.p += s.v * dt * .95; if (s.p >= 1) { if (s.v > .05 && reg < .1) colpo = 1; s.p = 1; s.v = 0; } }
    else { s.v += (-s.p * 7 - s.v * 3.4) * dt; s.p += s.v * dt; if (s.p < 0) { s.p = 0; s.v = 0; } }
    colpo *= Math.exp(-dt * 7); reg += ((s.p > .985 ? 1 : 0) - reg) * (1 - Math.exp(-dt * (s.p > .985 ? 9 : 18)));
    m[0] += (mt[0] - m[0]) * .05; m[1] += (mt[1] - m[1]) * .05; az += dt * .10 * (1 - s.p * .4);
    var W = tela.clientWidth, H = tela.clientHeight, tel = W < 800; Tre.misura(tela, 1.6); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(27 / 255, 87 / 255, 166 / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var asp = W / H, a = az + m[0] * .22, el = .30 + m[1] * .07, dist = tel ? 13.6 / Math.max(.52, Math.min(1, asp * 1.35)) * .97 : 9.6, scossa = Math.sin(colpo * 22) * colpo * .035;
    var c = [0, scossa, 0], O = [Math.sin(a) * Math.cos(el) * dist, Math.sin(el) * dist + scossa, Math.cos(a) * Math.cos(el) * dist];
    var M = Tre.mul(Tre.lente(.62, asp, tel ? 0 : .47, tel ? -.07 : -.03, .4, 60), Tre.guarda(O, c, [0, 1, 0]));
    /* ombra a terra */
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); gl.useProgram(G3.p); gl.uniformMatrix4fv(G3.u.M, false, M); var pp = s.p * s.p;
    gl.uniform4f(G3.u.G, 5.2 - pp * 2.5, 4.2 - pp * 1.5, -B[1] - .01 - (1 - pp) * 1.9, 0); gl.uniform1f(G3.u.A, .16 + pp * .66); gl.bindVertexArray(pia.o); gl.drawArrays(gl.TRIANGLES, 0, pia.n); gl.depthMask(true); gl.disable(gl.BLEND);
    /* pezzi */
    gl.useProgram(G1.p); gl.uniformMatrix4fv(G1.u.M, false, M); gl.uniform1f(G1.u.P, s.p); gl.uniform1f(G1.u.T, t); gl.uniform3fv(G1.u.B, B); gl.uniform3fv(G1.u.O, O);
    forme.forEach(function (f) { gl.bindVertexArray(f.o); gl.drawArraysInstanced(gl.TRIANGLES, 0, f.n, f.q); });
    /* pressa e reggette */
    gl.useProgram(G2.p); gl.uniformMatrix4fv(G2.u.M, false, M); gl.uniform3fv(G2.u.O, O); gl.bindVertexArray(cu.o);
    var alza = Math.max(0, 1 - s.p * 1.02), y = B[1] + .17 + (1 - Math.pow(1 - alza, 1.6)) * 6.2;
    if (s.p > .02) { var F = [.62, .66, .70]; scatola(M, [1.62, .11, 1.62], [0, y, 0], F, 1); [-1, 0, 1].forEach(function (k) { scatola(M, [.09, .16, 1.5], [k * 1.05, y + .26, 0], F, 1); }); scatola(M, [.26, 3, .26], [0, y + 3.2, 0], [.012, .055, .17], 1); }
    if (reg > .02) { gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); [-.72, 0, .72].forEach(function (k) { var e = .045; [[[.055, B[1] * 1.0 + e, .012], [k, 0, B[2] * 1.03 + e]], [[.055, B[1] * 1.0 + e, .012], [k, 0, -B[2] * 1.03 - e]], [[.055, .012, B[2] * 1.03 + e], [k, B[1] * 1.03 + e, 0]]].forEach(function (q) { scatola(M, q[0], q[1], [.03, .04, .05], reg); }); }); gl.disable(gl.BLEND); }
  });
})();
