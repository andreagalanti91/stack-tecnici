/* L.G.M. Da un mucchio di sabbia a un pezzo cavo: i grani si compattano nell'anima, il metallo la riempie intorno, la sabbia esce.
   Il cursore porta avanti e indietro la lavorazione. Senza WebGL2, senza JavaScript o con "riduci movimento" resta l'immagine ferma. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-anima]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!gl) { hero.classList.add('statico'); return; }

  /* La stessa forma in JavaScript (per la rete e i grani) e in GLSL (per le normali e il taglio) */
  var hy = Math.hypot, mx = Math.max, mn = Math.min;
  function fus(a, b, k) { var h = mx(k - Math.abs(a - b), 0) / k; return mn(a, b) - h * h * k * .25; }
  function cil(r, l, R, L, t) { var a = r - R + t, b = Math.abs(l) - L + t; return mn(mx(a, b), 0) + hy(mx(a, 0), mx(b, 0)) - t; }
  function anima(x, y, z) { return fus(fus(hy(x * .86, y, z) - .98, cil(hy(y, z), x, .52, 2.75, .04), .55), cil(hy(x, z), y - 1.25, .42, 1.25, .04), .4); }
  function fuori(x, y, z) { var a = fus(fus(hy(x * .86, y, z) - 1.22, cil(hy(y, z), x, .74, 2.2, .04), .6), cil(hy(x, z), y - .95, .64, .95, .04), .45); a = fus(a, cil(hy(y, z), Math.abs(x) - 2.12, 1.16, .15, .05), .12); return fus(a, cil(hy(x, z), y - 1.82, 1.0, .14, .05), .12); }
  var SDF = `float fu(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float ci(float r,float l,float R,float L,float t){vec2 q=vec2(r-R,abs(l)-L)+t;return min(max(q.x,q.y),0.)+length(max(q,0.))-t;}
float an(vec3 p){return fu(fu(length(p*vec3(.86,1.,1.))-.98,ci(length(p.yz),p.x,.52,2.75,.04),.55),ci(length(p.xz),p.y-1.25,.42,1.25,.04),.4);}
float fo(vec3 p){float a=fu(fu(length(p*vec3(.86,1.,1.))-1.22,ci(length(p.yz),p.x,.74,2.2,.04),.6),ci(length(p.xz),p.y-.95,.64,.95,.04),.45);a=fu(a,ci(length(p.yz),abs(p.x)-2.12,1.16,.15,.05),.12);return fu(a,ci(length(p.xz),p.y-1.82,1.,.14,.05),.12);}
vec3 na(vec3 p){vec2 e=vec2(.01,0.);return normalize(vec3(an(p+e.xyy)-an(p-e.xyy),an(p+e.yxy)-an(p-e.yxy),an(p+e.yyx)-an(p-e.yyx)));}
vec3 nf(vec3 p){vec2 e=vec2(.01,0.);return normalize(vec3(fo(p+e.xyy)-fo(p-e.xyy),fo(p+e.yxy)-fo(p-e.yxy),fo(p+e.yyx)-fo(p-e.yyx)));}
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){return h(p.xy+p.z*17.17);}
float v(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
  /* Rete della superficie: un vertice per ogni cubetto attraversato */
  function rete(f, s) {
    var a = [-3, -1.6, -1.6], n = [Math.ceil(6 / s), Math.ceil(4.6 / s), Math.ceil(3.2 / s)], X = n[0] + 1, Y = n[1] + 1, Zz = n[2] + 1, V = new Float32Array(X * Y * Zz), id = new Int32Array(X * Y * Zz).fill(-1), P = [], T = [], i, j, k, q = 0, XY = X * Y;
    for (k = 0; k < Zz; k++) for (j = 0; j < Y; j++) for (i = 0; i < X; i++) V[q++] = f(a[0] + i * s, a[1] + j * s, a[2] + k * s);
    var C = []; for (i = 0; i < 8; i++) C.push([i & 1, i >> 1 & 1, i >> 2]);
    var L = []; for (i = 0; i < 8; i++) for (j = i + 1; j < 8; j++) { var x = i ^ j; if (x === 1 || x === 2 || x === 4) L.push([i, j]); }
    for (k = 0; k < Zz - 1; k++) for (j = 0; j < Y - 1; j++) for (i = 0; i < X - 1; i++) {
      q = i + j * X + k * XY; var v = [], neg = 0; for (var c = 0; c < 8; c++) { v[c] = V[q + C[c][0] + C[c][1] * X + C[c][2] * XY]; if (v[c] < 0) neg++; } if (!neg || neg === 8) continue;
      var m = [0, 0, 0], w = 0; L.forEach(function (l) { var u = v[l[0]], b = v[l[1]]; if (u < 0 === b < 0) return; var t = u / (u - b); w++; for (var g = 0; g < 3; g++) m[g] += C[l[0]][g] + (C[l[1]][g] - C[l[0]][g]) * t; });
      id[q] = P.length / 3; P.push(a[0] + (i + m[0] / w) * s, a[1] + (j + m[1] / w) * s, a[2] + (k + m[2] / w) * s);
    }
    var D = [1, X, XY]; for (k = 1; k < Zz - 1; k++) for (j = 1; j < Y - 1; j++) for (i = 1; i < X - 1; i++) { q = i + j * X + k * XY; for (c = 0; c < 3; c++) { if (V[q] < 0 === V[q + D[c]] < 0) continue; var e = D[(c + 1) % 3], g = D[(c + 2) % 3], A = id[q], B = id[q - e], E = id[q - e - g], G = id[q - g]; T.push(A, B, E, A, E, G); } }
    return { p: new Float32Array(P), t: new Uint32Array(T) };
  }
  var tel0 = innerWidth < 800, rA = rete(anima, .075), rF = rete(fuori, .075), NG = tel0 ? 16000 : 34000;
  /* I grani: un posto sull'anima, uno nel mucchio */
  var area = [], tot = 0, i; for (i = 0; i < rA.t.length; i += 3) { var P = [0, 1, 2].map(function (k) { var q = rA.t[i + k] * 3; return [rA.p[q], rA.p[q + 1], rA.p[q + 2]]; }), u = [0, 1, 2].map(function (k) { return P[1][k] - P[0][k]; }), w = [0, 1, 2].map(function (k) { return P[2][k] - P[0][k]; }), c = Tre.cro(u, w); tot += hy(c[0], c[1], c[2]); area.push(tot); }
  var gr = new Float32Array(NG * 8), t = 0; for (i = 0; i < NG; i++) {
    var z = (i + Math.random()) / NG * tot; while (area[t] < z) t++; var q = t * 3, a = Math.random(), b = Math.random(); if (a + b > 1) { a = 1 - a; b = 1 - b; }
    for (var k = 0; k < 3; k++) { var A0 = rA.p[rA.t[q] * 3 + k], A1 = rA.p[rA.t[q + 1] * 3 + k], A2 = rA.p[rA.t[q + 2] * 3 + k]; gr[i * 8 + k] = A0 + (A1 - A0) * a + (A2 - A0) * b; }
    var R = Math.pow(Math.random(), .62) * 2.7, g = Math.random() * 6.283, al = 1.55 * Math.exp(-R * R / 2.6) + .10 * Math.max(0, 1 - R / 2.7); gr[i * 8 + 3] = Math.cos(g) * R; gr[i * 8 + 4] = -1.72 + al - Math.random() * .03; gr[i * 8 + 5] = Math.sin(g) * R * .8; gr[i * 8 + 6] = Math.random(); gr[i * 8 + 7] = Math.random();
  }
  var LUCE = 'uniform vec3 E;const vec3 S=normalize(vec3(-.55,.95,.62));';
  var VG = `uniform mat4 M;uniform vec3 E;uniform float s,f,px;layout(location=0) in vec3 a;layout(location=1) in vec3 b;layout(location=2) in vec2 r;out vec3 N,c;` + SDF + `
void main(){float e=clamp(s*1.75-(a.y+1.2)*.10-r.x*.35,0.,1.);e=e*e*(3.-2.*e);vec3 p=mix(b,a,e);float o=sin(e*3.1416);p+=vec3(sin(r.x*40.+e*5.),.55+r.y,cos(r.x*31.+e*4.))*o*vec3(.7,.9,.7);
  float g=max(0.,f*2.1-r.x*.55-(2.6-a.y)*.10),y=a.y-g*g*4.6;if(f>0.){float tz=-1.72+1.05*exp(-dot(b.xz,b.xz)/4.5);p=vec3(mix(a.xz,b.xz,clamp(g*.75,0.,1.)),0.).xzy;p.y=max(y,min(tz,a.y));}
  vec3 heap=normalize(vec3(b.x*.55,1.,b.z*.55));N=mix(heap,na(a),f>0.?clamp(1.-g*2.,0.,1.):e);
  vec3 sab=mix(vec3(.93,.80,.56),vec3(.80,.62,.38),r.y),cot=mix(vec3(.62,.37,.23),vec3(.47,.26,.16),r.y);c=mix(sab,cot,smoothstep(.75,1.,e));if(r.y>.95)c*=.7;
  gl_Position=M*vec4(p,1.);gl_PointSize=px*(.72+.5*r.y)/gl_Position.w;}`;
  var FG = 'in vec3 N,c;out vec4 o;' + LUCE + 'void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.)discard;vec3 n=normalize(normalize(N)+vec3(q.x,-q.y,sqrt(1.-r))*.42);float df=max(dot(n,S),0.);vec3 u=c*c*(vec3(1.5,1.4,1.2)*df+vec3(.30,.27,.24)*(.6+.4*n.y));o=vec4(sqrt(clamp(u,0.,1.)),1.);}';
  var VM = 'uniform mat4 M;layout(location=0) in vec3 a;out vec3 w;void main(){w=a;gl_Position=M*vec4(a,1.);}';
  var FM = 'in vec3 w;uniform float K,s,f,liv,tag,cal;out vec4 o;' + LUCE + SDF + `
void main(){vec3 n,c;float g=.2,q=v(w*26.),q2=h(floor(gl_FragCoord.xy*.5));vec3 V=normalize(E-w);
  if(K<.5){ /* anima piena */ if(h3(floor(w*22.))>smoothstep(.72,1.,s)||f>0.)discard;n=na(w);c=mix(vec3(.55,.32,.20),vec3(.47,.26,.16),q);g=.02;}
  else if(K<1.5){ /* getto */ if(w.z>tag||w.y>liv)discard;n=nf(w);c=vec3(.40,.415,.43)*(.82+.24*q+.10*v(w*70.));g=.30;
    vec2 p=w.yz;float a=atan(p.y,p.x);if(abs(abs(w.x)-2.12)<.22&&abs(n.x)>.8){a=mod(a,1.0472)-.5236;float r=length(p)*sin(a),l=length(p)*cos(a)-.95;if(length(vec2(r,l))<.10)c*=.12;}
    }
  else if(K<2.5){ /* faccia del taglio */ if(w.y>liv||fo(w)>0.||an(w)<0.||tag>1.3)discard;n=vec3(0.,0.,1.);c=vec3(.74,.75,.76)*(.93+.07*sin(w.x*5.+w.y*190.));g=.55;}
  else{ /* parete interna, quella lasciata dalla sabbia */ if(w.z>tag||w.y>liv||fo(w)>0.)discard;n=-na(w);c=vec3(.33,.34,.35)*(.75+.35*q);g=.12;}
  float df=max(dot(n,S),0.);vec3 H=normalize(S+V);float sp=pow(max(dot(n,H),0.),K<.5?6.:38.)*g,oc=K>2.5?.55+.45*smoothstep(-1.2,0.,w.z):1.;
  vec3 u=c*c*(vec3(1.55,1.45,1.3)*df+mix(vec3(.30,.24,.17),vec3(.62,.66,.70),.5+.5*n.y)*.8)*oc+sp*vec3(1.,.97,.9)*oc;
  if(K>.5){float e=clamp(cal*(.62+.38*q)*(.55+.45*df)+smoothstep(.55,0.,liv-w.y)*.7*step(liv,2.3),0.,1.);vec3 br=mix(vec3(.55,.03,.0),vec3(1.25,.22,.015),smoothstep(.2,.6,e));br=mix(br,vec3(1.9,.95,.2),smoothstep(.72,1.,e));u=mix(u,br,smoothstep(0.,.35,e));}
  o=vec4(sqrt(clamp(u/(1.+max(u-.8,0.)*.45),0.,1.)),1.);}`;
  var FO = 'in vec3 w;uniform float K,s,f,liv;out vec4 o;void main(){float r=length(w.xz*vec2(.27,.42)),a=smoothstep(1.,.05,r)*mix(.10,.34,smoothstep(.3,1.,s));o=vec4(vec3(.22,.11,.0)*a,a);}';
  var PG, PM, PO; try { PG = Tre.prog(gl, VG, FG, []); PM = Tre.prog(gl, VM, FM, []); PO = Tre.prog(gl, VM, FO, []); } catch (e) { hero.classList.add('statico'); console.warn(e.message); return; }
  function carica(m) { var o = gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, m.p, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.t, gl.STATIC_DRAW); gl.bindVertexArray(null); return { o: o, n: m.t.length }; }
  function piano(a) { return carica({ p: new Float32Array(a), t: new Uint32Array([0, 1, 2, 0, 2, 3]) }); }
  var oA = carica(rA), oF = carica(rF), oT = piano([-2.6, -1.6, 0, 2.6, -1.6, 0, 2.6, 2.4, 0, -2.6, 2.4, 0]), oO = piano([-4.4, -1.73, -3, -4.4, -1.73, 3, 4.4, -1.73, 3, 4.4, -1.73, -3]), oG = gl.createVertexArray();
  gl.bindVertexArray(oG); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, gr, gl.STATIC_DRAW); [[0, 3, 0], [1, 3, 12], [2, 2, 24]].forEach(function (x) { gl.enableVertexAttribArray(x[0]); gl.vertexAttribPointer(x[0], x[1], gl.FLOAT, false, 32, x[2]); }); gl.bindVertexArray(null);

  hero.classList.add('vivo');
  var st = { v: 0 }, cur = hero.querySelector('[data-corsa]'), passi = $('[data-passo]'), giro = 0, gir = 0, vivo = true, preso = null, tw;
  function segna() { cur.value = st.v; cur.style.setProperty('--q', st.v / 3); var k = Math.round(st.v); passi.forEach(function (b, i) { b.setAttribute('aria-pressed', i === k); }); cur.setAttribute('aria-valuetext', passi[k].textContent); }
  function vai(v, s) { if (tw) tw.kill(); tw = gsap.to(st, { v: v, duration: s, ease: 'power1.inOut', onUpdate: segna }); }
  cur.addEventListener('input', function () { if (tw) tw.kill(); st.v = +cur.value; segna(); });
  passi.forEach(function (b, i) { b.addEventListener('click', function () { vai(i, .5 + Math.abs(i - st.v) * 1.5); }); });
  tw = gsap.timeline({ delay: .7, onUpdate: segna }).to(st, { v: 1, duration: 2.4, ease: 'power1.inOut' }).to(st, { v: 2, duration: 2.8, ease: 'power1.inOut' }, '+=.7').to(st, { v: 3, duration: 1.9, ease: 'none' }, '+=.8'); segna();
  tela.addEventListener('pointerdown', function (e) { preso = [e.clientX, giro]; }); addEventListener('pointermove', function (e) { if (preso) giro = Math.max(-.9, Math.min(.9, preso[1] - (e.clientX - preso[0]) * .006)); }); addEventListener('pointerup', function () { preso = null; }); addEventListener('pointercancel', function () { preso = null; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  function sm(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  gsap.ticker.add(function (t) {
    if (!vivo) return; gir += (giro - gir) * .08; var W = tela.clientWidth, H = tela.clientHeight, tel = W < 800; Tre.misura(tela, 1.75); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var v = st.v, s = Math.min(1, v), f = Math.max(0, v - 2), liv = -1.7 + 4.5 * sm(1.04, 1.62, v), cal = sm(1.05, 1.3, v) * (1 - sm(1.55, 1.95, v)), tag = 1.7 - 1.7 * sm(1.66, 1.98, v);
    var az = -.42 + gir + Math.sin(t * .35) * .05, el = .26, di = tel ? 18 : 10.6, E = [Math.sin(az) * Math.cos(el) * di, Math.sin(el) * di, Math.cos(az) * Math.cos(el) * di], fv = .56, M = Tre.mul(Tre.lente(fv, W / H, tel ? 0 : .40, tel ? .02 : .06, .5, 60), Tre.guarda(E, [0, .25, 0], [0, 1, 0]));
    gl.enable(gl.BLEND); gl.depthMask(false); gl.useProgram(PO.p); gl.uniformMatrix4fv(PO.u.M, false, M); gl.uniform1f(PO.u.s, s); gl.bindVertexArray(oO.o); gl.drawElements(gl.TRIANGLES, 6, gl.UNSIGNED_INT, 0); gl.depthMask(true); gl.disable(gl.BLEND);
    gl.useProgram(PM.p); gl.uniformMatrix4fv(PM.u.M, false, M); gl.uniform3fv(PM.u.E, E); gl.uniform1f(PM.u.s, s); gl.uniform1f(PM.u.f, f); gl.uniform1f(PM.u.liv, liv); gl.uniform1f(PM.u.cal, cal); gl.uniform1f(PM.u.tag, tag);
    function fai(K, o) { gl.uniform1f(PM.u.K, K); gl.bindVertexArray(o.o); gl.drawElements(gl.TRIANGLES, o.n, gl.UNSIGNED_INT, 0); }
    if (s > .7 && f <= 0) fai(0, oA); if (v > 1.03) { fai(1, oF); if (tag < 1.3) { gl.uniformMatrix4fv(PM.u.M, false, M); fai(2, oT); } if (f > 0) { gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1, 1); fai(3, oA); gl.disable(gl.POLYGON_OFFSET_FILL); } }
    if (v < 1.7 || true) { gl.useProgram(PG.p); gl.uniformMatrix4fv(PG.u.M, false, M); gl.uniform3fv(PG.u.E, E); gl.uniform1f(PG.u.s, s); gl.uniform1f(PG.u.f, f); gl.uniform1f(PG.u.px, .044 * tela.height / (2 * Math.tan(fv / 2)) * (NG < 2e4 ? 1.35 : 1)); gl.bindVertexArray(oG); gl.drawArrays(gl.POINTS, 0, NG); }
  });
})();
