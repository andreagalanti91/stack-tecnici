/* Unibloc. Un pavimento di masselli veri, uno per uno: si cambia lo schema di posa e ogni pezzo si alza, gira e torna giù.
   "Fate piovere" bagna il pavimento e l'acqua se ne va dai giunti.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta la foto di una piazza finita. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-posa]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, alpha: true, stencil: true, premultipliedAlpha: true }); if (!gl) { hero.classList.add('statico'); return; }

  /* Schemi di posa. Un massello è lungo 2 e largo 1: ogni voce è x, z, angolo */
  var N = 620, H = .62;
  function caso(i) { var s = Math.sin(i * 127.1 + 3.7) * 43758.5453; return s - Math.floor(s); }
  function schema(tipo) {
    var o = [], i, j, m = 36, g = tipo === 0 ? Math.PI / 4 : 0, c = Math.cos(g), s = Math.sin(g);
    function metti(x, z, a) { o.push([x * c - z * s, x * s + z * c, a - g]); }
    if (tipo === 0) for (i = -m; i < m; i++) for (j = -m; j < m; j++) { var k = ((i - j) % 4 + 4) % 4; if (k === 0) metti(i + 1, j + .5, 0); if (k === 3) metti(i + .5, j + 1, Math.PI / 2); }
    if (tipo === 1) for (j = -m; j < m; j++) for (i = -18; i < 18; i++) metti(i * 2 + (j & 1), j + .5, 0);
    if (tipo === 2) for (i = -18; i < 18; i++) for (j = -18; j < 18; j++) for (var q = 0; q < 2; q++) ((i + j) & 1) ? metti(i * 2 + .5 + q, j * 2 + 1, Math.PI / 2) : metti(i * 2 + 1, j * 2 + .5 + q, 0);
    o.forEach(function (b, n) { b[3] = Math.hypot(b[0] / 1.28, b[1]) + caso(n) * 1.5; });
    return o.sort(function (a, b) { return a[3] - b[3]; }).slice(0, N);
  }
  var base = schema(0), S = [base, schema(1), schema(2)];
  /* Ogni pezzo va nel posto libero più vicino, così il cambio di posa resta leggibile */
  for (var p = 1; p < 3; p++) { var lib = S[p].slice(); S[p] = base.map(function (b) { var m = 1e9, k = 0; for (var i = 0; i < lib.length; i++) { var e = lib[i]; if (!e) continue; var q = (e[0] - b[0]) * (e[0] - b[0]) + (e[1] - b[1]) * (e[1] - b[1]); if (q < m) { m = q; k = i; } } var r = lib[k]; lib[k] = null; return r; }); }

  /* Il pezzo: prisma con il bordo smussato */
  var F = new Tre.Forma(), X = .965, Z = .465, B = .055;
  F.quad([-X + B, H, -Z + B], [-X + B, H, Z - B], [X - B, H, Z - B], [X - B, H, -Z + B], [0, 1, 0], [1, 0, 0]);
  [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(function (n) {
    var a = n[0], b = n[1], P = function (e, y, s) { return a ? [a * (X - e), y, a * s * (Z - e)] : [-b * s * (X - e), y, b * (Z - e)]; };
    F.quad(P(0, H - B, 1), P(0, H - B, -1), P(B, H, -1), P(B, H, 1), Tre.nor([a, 1, b]), [1, 0, 0]);
    F.quad(P(0, 0, 1), P(0, 0, -1), P(0, H - B, -1), P(0, H - B, 1), [a, 0, b], [[.25, 0, 0], [.25, 0, 0], [1, 0, 0], [1, 0, 0]]);
  });
  var nF = F.conta(), mesh = new Float32Array(F.v);

  var POSTO = `uniform mat4 M;uniform float T,I,O;layout(location=0) in vec3 a;layout(location=1) in vec3 n;layout(location=2) in vec3 u;layout(location=3) in vec3 A;layout(location=4) in vec3 B;layout(location=5) in vec2 r;
out vec3 w,q,k;out vec2 l;out float s;
vec3 posto(vec3 v){float e=clamp(T-r.x,0.,1.),m=e*e*(3.-2.*e),g=mix(A.z,B.z,m),c=cos(g),f=sin(g),y=sin(e*3.14159)*(1.1+1.5*r.y);
  float j=1.-clamp(I-r.x*.9,0.,1.);y+=j*j*j*9.;float t=sin(e*6.2832)*.22*(r.y-.5)+j*j*(r.y-.5)*1.6;
  v=vec3(v.x,v.y*cos(t)-v.z*sin(t),v.y*sin(t)+v.z*cos(t));v=vec3(v.x*c-v.z*f,v.y,v.x*f+v.z*c);return v+vec3(mix(A.x,B.x,m),y,mix(A.y,B.y,m));}
void main(){s=r.y;k=u;l=a.xz;float e=clamp(T-r.x,0.,1.),m=e*e*(3.-2.*e),g=mix(A.z,B.z,m),c=cos(g),f=sin(g);w=posto(a);q=vec3(n.x*c-n.z*f,n.y,n.x*f+n.z*c);
  if(O>.5){w.xz+=vec2(.62,.42)*w.y;w.y=.012;}gl_Position=M*vec4(w,1.);}`;
  var RUM = `float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}`;
  var FS = `in vec3 w,q,k;in vec2 l;in float s;uniform vec3 E;uniform float O,P,D,W,t;out vec4 o;` + RUM + `
float anelli(vec2 p){float a=0.;for(int i=0;i<2;i++){vec2 g=p*(1.1+float(i)*.7)+float(i)*7.3,c=floor(g),f=fract(g)-.5;float n=h(c),e=fract(t*.9+n*7.),r=length(f-(vec2(h(c+3.),h(c+9.))-.5)*.5);a+=sin((r-e*.42)*52.)*smoothstep(.10,.0,abs(r-e*.42))*(1.-e);}return a;}
void main(){if(O>.5){o=vec4(0.,0.,0.,.34);return;}
  vec3 N=normalize(q),V=normalize(E-w),S=normalize(vec3(-.62,1.05,-.42));vec2 p=l+s*31.;
  float g=v(p*34.),gr=h(floor(p*46.)),m=v(p*3.);
  vec3 c=mix(vec3(.60,.585,.55),vec3(.74,.715,.67),fract(s*7.3));c=mix(c,vec3(.66,.57,.49),step(.82,fract(s*13.7))*.6);c*=.86+.16*g+.10*m;c=mix(c,vec3(.34,.33,.32),step(.955,gr)*.45);c=mix(c,vec3(.93,.91,.87),step(gr,.03)*.45);
  float b=min((.965-abs(l.x)),(.465-abs(l.y))),su=step(.5,N.y);
  float bag=smoothstep(-.12,.12,P*1.5-v(w.xz*1.6)*.55-h(floor(w.xz*9.))*.35-D*smoothstep(.0,.46,b)*.75);
  float film=su*smoothstep(.45,1.,P)*(1.-D*smoothstep(.02,.3,b));
  c=pow(c,vec3(2.2))*mix(1.,.34,bag);float ac=k.x*mix(.62,1.,smoothstep(0.,.10,b));if(su<.5)ac=k.x*.8;
  float df=max(dot(N,S),0.);vec3 u=c*(vec3(1.28,1.2,1.08)*df+vec3(.36,.38,.42)*(.55+.45*N.y))*ac;
  vec3 R=N;float an=anelli(w.xz)*W;R=normalize(R+vec3(an*.35,0.,an*.28)*film);float fr=pow(1.-max(dot(R,V),0.),3.);vec3 H=normalize(S+V);
  u+=film*(fr*vec3(.62,.66,.70)*.9+pow(max(dot(R,H),0.),90.)*vec3(1.)*.8+vec3(.045,.05,.055))+bag*(1.-film)*pow(max(dot(N,H),0.),24.)*.12;
  o=vec4(sqrt(clamp(u/(1.+max(u-.8,0.)*.4),0.,1.)),1.);}`;
  var VL = 'uniform mat4 M;layout(location=0) in vec3 a;out vec3 w;void main(){w=a;gl_Position=M*vec4(a,1.);}';
  var FL = 'in vec3 w;uniform float P,I;out vec4 o;' + RUM + `void main(){float r=length(w.xz*vec2(.78,1.)),a=smoothstep(15.6,14.9,r+v(w.xz*.9)*1.7+v(w.xz*5.)*.4)*smoothstep(0.,.5,I);if(a<.01)discard;vec3 c=mix(vec3(.63,.52,.37),vec3(.78,.67,.50),v(w.xz*16.)*.6+h(floor(w.xz*60.))*.4)*mix(1.,.6,P);o=vec4(c*a,a);}`;
  var VP = `uniform mat4 M;uniform float t;layout(location=0) in vec4 a;void main(){float y=12.-mod(a.y*12.+t*19.*(.8+.4*a.w),12.);gl_Position=M*vec4(a.x+y*.07,y+a.z*.62,a.w*24.-12.,1.);}`;
  var FP = 'uniform float W;out vec4 o;void main(){float a=.42*W;o=vec4(vec3(1.)*a,a);}';
  var G, L, R; try { G = Tre.prog(gl, POSTO, FS, []); L = Tre.prog(gl, VL, FL, []); R = Tre.prog(gl, VP, FP, []); } catch (e) { hero.classList.add('statico'); console.warn(e.message); return; }

  var vao = gl.createVertexArray(), b0 = gl.createBuffer(), b1 = gl.createBuffer(), dati = new Float32Array(N * 8);
  gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, b0); gl.bufferData(gl.ARRAY_BUFFER, mesh, gl.STATIC_DRAW);
  for (var i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12); }
  gl.bindBuffer(gl.ARRAY_BUFFER, b1); gl.bufferData(gl.ARRAY_BUFFER, dati, gl.DYNAMIC_DRAW);
  [[3, 3, 0], [4, 3, 12], [5, 2, 24]].forEach(function (x) { gl.enableVertexAttribArray(x[0]); gl.vertexAttribPointer(x[0], x[1], gl.FLOAT, false, 32, x[2]); gl.vertexAttribDivisor(x[0], 1); });
  var letto = new Tre.Forma(); letto.quad([-26, 0, -20], [-26, 0, 20], [26, 0, 20], [26, 0, -20], [0, 1, 0], [0, 0, 0]); letto = letto.carica(gl);
  var NP = 520, pi = new Float32Array(NP * 8), oP = gl.createVertexArray(); for (i = 0; i < NP; i++) { var x = caso(i) * 40 - 20, y = caso(i + 999), z = caso(i + 5555); pi.set([x, y, 0, z, x, y, 1, z], i * 8); }
  gl.bindVertexArray(oP); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, pi, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null);

  var st = { t: 3, i: 0, p: 0, w: 0, d: 0 }, ora = 0, ora_ = base.map(function (b) { return b.slice(0, 3); });
  function scrivi(da, a, giro) {
    for (var i = 0; i < N; i++) {
      var A = da[i], B = a[i], g = B[2]; while (g - A[2] > Math.PI / 2 + .01) g -= Math.PI; while (g - A[2] < -Math.PI / 2 - .01) g += Math.PI;
      var r = giro ? (A[0] + 18) / 36 * 1.1 + caso(i) * .25 : base[i][3] / 16 * 1.5 + caso(i) * .15; dati.set([A[0], A[1], A[2], B[0], B[1], g, Math.max(0, r), caso(i + 77)], i * 8);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, b1); gl.bufferSubData(gl.ARRAY_BUFFER, 0, dati);
  }
  function dove() { for (var i = 0; i < N; i++) { var q = i * 8, e = Math.min(1, Math.max(0, st.t - dati[q + 6])), m = e * e * (3 - 2 * e); ora_[i] = [0, 1, 2].map(function (k) { return dati[q + k] + (dati[q + 3 + k] - dati[q + k]) * m; }); } return ora_; }
  scrivi(base, base, false);
  var btn = $('[data-schema]');
  btn.forEach(function (b) { b.addEventListener('click', function () { var v = +b.dataset.schema; btn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); if (v === ora) return; ora = v; gsap.killTweensOf(st, 'i,t'); st.i = 9; scrivi(dove().map(function (x) { return x.slice(); }), S[v], true); st.t = 0; gsap.to(st, { t: 2.4, duration: 2.3, ease: 'none' }); }); });
  var pioggia = hero.querySelector('[data-piove]'), dice = hero.querySelector('[data-dice]'), corso = null;
  function piovi() { if (corso) corso.kill(); pioggia.disabled = true; dice.textContent = '';
    corso = gsap.timeline({ onComplete: function () { pioggia.disabled = false; } }).to(st, { d: 0, duration: .1 }, 0).to(st, { w: 1, duration: .6 }, 0).to(st, { p: 1, duration: 2.6, ease: 'power1.in' }, .3).to(st, { w: 0, duration: .8 }, 4.4).add(function () { dice.textContent = 'L’acqua se ne va dai giunti.'; }, 5).to(st, { d: 1, duration: 1.8, ease: 'power2.inOut' }, 5).to(st, { p: 0, duration: 2.6, ease: 'power1.inOut' }, 6.4).add(function () { dice.textContent = ''; }); }
  pioggia.addEventListener('click', piovi);

  hero.classList.add('vivo');
  gsap.to(st, { i: 2.8, duration: 2.6, ease: 'none', delay: .1 });
  var vivo = true, m = [0, 0], mt = [0, 0];
  hero.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  gsap.ticker.add(function (t) {
    if (!vivo) return; m[0] += (mt[0] - m[0]) * .05; m[1] += (mt[1] - m[1]) * .05;
    var asp = tela.clientWidth / tela.clientHeight, tel = tela.clientWidth < 800; Tre.misura(tela, 1.75); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(0, 0, 0, 0); gl.clearStencil(0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT | gl.STENCIL_BUFFER_BIT);
    var az = .34 + m[0] * .07, el = (tel ? .66 : .56) + m[1] * .03, di = tel ? 33 : 25, c = [0, 0, 0], E = [Math.sin(az) * Math.cos(el) * di, Math.sin(el) * di, Math.cos(az) * Math.cos(el) * di];
    var M = Tre.mul(Tre.lente(.62, asp, tel ? .12 : .10, tel ? -.52 : -.66, .5, 120), Tre.guarda(E, c, [0, 1, 0]));
    gl.disable(gl.DEPTH_TEST); gl.useProgram(L.p); gl.uniformMatrix4fv(L.u.M, false, M); gl.uniform1f(L.u.P, st.p); gl.uniform1f(L.u.I, st.i); gl.bindVertexArray(letto.o); gl.drawArrays(gl.TRIANGLES, 0, 6);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.M, false, M); gl.uniform3fv(G.u.E, E); gl.uniform1f(G.u.T, st.t); gl.uniform1f(G.u.I, st.i); gl.uniform1f(G.u.P, st.p); gl.uniform1f(G.u.D, st.d); gl.uniform1f(G.u.W, st.w); gl.uniform1f(G.u.t, t % 100); gl.bindVertexArray(vao);
    gl.uniform1f(G.u.O, 1); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR); gl.drawArraysInstanced(gl.TRIANGLES, 0, nF, N); gl.disable(gl.STENCIL_TEST);
    gl.uniform1f(G.u.O, 0); gl.enable(gl.DEPTH_TEST); gl.drawArraysInstanced(gl.TRIANGLES, 0, nF, N);
    if (st.w > .01) { gl.useProgram(R.p); gl.uniformMatrix4fv(R.u.M, false, M); gl.uniform1f(R.u.t, t % 600); gl.uniform1f(R.u.W, st.w); gl.bindVertexArray(oP); gl.depthMask(false); gl.drawArrays(gl.LINES, 0, NP * 2); gl.depthMask(true); }
  });
})();
