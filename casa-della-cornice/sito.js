/* Casa della Cornice. Una linea di rivestimento: si sceglie il profilo, si sceglie la pelle, e il foglio scende dal rotolo e lo avvolge.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta l'immagine ferma. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-linea]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  var pf = $('[data-profilo]'), pl = $('[data-pelle]'), scelta = [0, 0], tocco = false;
  var alCambio = [function () {}, function () {}];
  [pf, pl].forEach(function (g, n) { g.forEach(function (b, i) { b.addEventListener('click', function () { g.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); scelta[n] = i; tocco = true; alCambio[n](i); }); }); });
  hero.querySelector('[data-usa]').addEventListener('click', function () { var f = d.querySelector('[name="messaggio"]'); if (tocco && !f.value) f.value = 'Profilo: ' + pf[scelta[0]].textContent + '\nRivestimento: ' + pl[scelta[1]].textContent + '\nMetri: '; });

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!gl) { hero.classList.add('statico'); return; }

  /* Profili in sezione, appoggiati sul retro: larghezza e spessore in centimetri. L = linea, A = arco (centro, raggio, da, a in gradi) */
  function traccia(v) { var o = []; v.forEach(function (c) { if (c.length === 2) o.push(c); else for (var i = 0; i <= 18; i++) { var g = (c[3] + (c[4] - c[3]) * i / 18) * Math.PI / 180; o.push([c[0] + Math.cos(g) * c[2], c[1] + Math.sin(g) * c[2]]); } }); return o; }
  var PROF = [
    traccia([[0, 0], [0, 1.45], [.12, 1.6], [4.9, 1.6], [5, 1.45], [5.25, 1.45], [5.6, 1.45, .35, 180, 90], [5.9, 1.42, .38, 90, 20], [6.95, 1.55, .72, 190, 270], [7.2, .75], [7.35, .6], [7.35, 0]]),
    traccia([[0, 0], [0, .85], [.45, .85, .45, 180, 90], [1.2, 1.3], [1.3, 1.15], [1.55, 1.15], [3.6, -.9, 2.95, 128, 52], [5.65, 1.15], [5.9, 1.15], [6, 1.3], [6.75, .85, .45, 90, 0], [7.2, 0]]),
    traccia([[0, 0], [0, 2.7], [.5, 2.7, .5, 180, 0], [1.1, 2.5], [1.35, 2.5], [2.9, 2.6, 1.5, 180, 262], [3.3, 1.05], [3.3, .85], [4.1, .55, .62, 150, 20], [4.9, .6], [5, .45], [5.5, .45], [5.5, 0]]),
    traccia([[0, 0], [0, .7], [1.5, .7, 1.5, 180, 90], [2.3, 2.2], [2.42, 1.7], [2.5, 1.55], [3.1, 1.55], [3.18, 1.7], [3.3, 2.2], [4.1, .7, 1.5, 90, 0], [5.6, 0]])
  ];
  var NP = 110, SC = .36;
  function uguali(p) { /* stesso numero di punti a passo costante, con la normale di ogni punto */
    var l = [0], i, w = p[p.length - 1][0] / 2; for (i = 1; i < p.length; i++) l[i] = l[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]);
    var T = l[l.length - 1], o = [], k = 0; for (i = 0; i < NP; i++) { var s = T * i / (NP - 1); while (k < p.length - 2 && l[k + 1] < s) k++; var u = (s - l[k]) / (l[k + 1] - l[k] || 1); o.push([(p[k][0] + (p[k + 1][0] - p[k][0]) * u - w) * SC, (p[k][1] + (p[k + 1][1] - p[k][1]) * u) * SC]); }
    var r = new Float32Array(NP * 4 + 1); for (i = 0; i < NP; i++) { var a = o[Math.max(0, i - 1)], b = o[Math.min(NP - 1, i + 1)], x = b[0] - a[0], y = b[1] - a[1], m = Math.hypot(x, y) || 1; r.set([o[i][0], o[i][1], -y / m, x / m], i * 4); } r[NP * 4] = T * SC; return r;
  }
  PROF = PROF.map(uguali);

  var LUCE = `uniform vec3 E;const vec3 S=normalize(vec3(-.75,.95,.50));
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fb(vec2 p){return v(p)*.5+v(p*2.1+7.)*.28+v(p*4.3+3.)*.22;}
/* pelli: 0 rovere, 1 noce, 2 bianco, 3 alluminio, 4 pino grezzo */
vec4 pelle(int m,vec2 p){
  if(m==2)return vec4(vec3(.90,.895,.87)*(.985+.015*v(p*60.)),.30);
  if(m==3){float r=v(vec2(p.x*240.,p.y*.35))*.6+v(vec2(p.x*90.,p.y*.2))*.4;return vec4(mix(vec3(.60,.62,.64),vec3(.80,.81,.82),r),.95);}
  float on=fb(vec2(p.x*1.1+fb(p*vec2(.5,.10))*1.4,p.y*.09)),an=.5+.5*sin((p.x*7.+on*15.)*2.2),po=v(vec2(p.x*120.,p.y*3.2)),fi=v(vec2(p.x*46.,p.y*.8));
  vec3 a,b;if(m==0){a=vec3(.80,.63,.42);b=vec3(.66,.47,.28);}else if(m==1){a=vec3(.44,.28,.18);b=vec3(.25,.145,.09);}else{a=vec3(.90,.79,.60);b=vec3(.84,.68,.45);}
  vec3 c=mix(a,b,an*.55+fi*.35);c*=1.-smoothstep(.70,.95,po)*(m==4?.05:.26);return vec4(c,m==4?.03:.16);}
vec3 luce(vec4 c,vec3 N,vec3 w,float oc){vec3 V=normalize(E-w),H=normalize(S+V);float df=max(dot(N,S),0.),al=step(.9,c.a);float fr=pow(1.-max(dot(N,V),0.),4.);
  vec3 R=reflect(-V,N);vec3 am=mix(vec3(.42,.46,.40),vec3(.70,.74,.76),.5+.5*N.y);vec3 u=c.rgb*c.rgb*(vec3(1.28,1.2,1.06)*df+am*.62)*oc*mix(1.,.62,al);
  u+=pow(max(dot(N,H),0.),mix(34.,16.,al))*c.a*mix(.9,.65,al)*oc+fr*c.a*.35*oc+al*smoothstep(.1,.9,R.y)*.22*oc;return sqrt(clamp(u/(1.+max(u-.8,0.)*.45),0.,1.));}`;
  /* a = indice sul profilo, lungo, tipo (0 anima di legno, 1 foglio, 2 testa) */
  var VS = `uniform mat4 M;uniform vec4 P[${NP}];uniform float K,LU,F,Z0;layout(location=0) in vec3 a;out vec3 w,q;out vec2 l;out float k,tes;
vec3 foglio(int i,float z){vec4 p=P[i];vec3 A=vec3(p.xy+p.zw*.016,z);float s=(a.x/${(NP - 1).toFixed(1)}-.5)*LU,x=max(0.,z-F),m=smoothstep(0.,4.6,x);vec3 B=vec3(s,1.35+.0*x,z);
  float t=clamp((x-3.6)/3.4,0.,1.)*1.45;if(x>3.6){float R=2.35;B.y+=R*(1.-cos(t));B.z=F+3.6+R*sin(t);}return mix(A,B,m);}
void main(){int i=int(a.x+.5);vec4 p=P[i];tes=0.;k=0.;l=vec2(a.x/${(NP - 1).toFixed(1)}*LU,a.y);
  if(K<.5){w=vec3(p.xy,a.y);q=vec3(p.zw,0.);}
  else if(K<1.5){w=foglio(i,a.y);int g=min(i+1,${NP - 1}),e=max(i-1,0);vec3 dz=foglio(i,a.y+.05)-w;
    float da=.5/${(NP - 1).toFixed(1)};vec4 r=P[g],s=P[e];float x=max(0.,a.y-F),m=smoothstep(0.,4.6,x);vec3 dx=mix(vec3(r.xy-s.xy,0.),vec3(LU/${(NP - 1).toFixed(1)}*float(g-e),0.,0.),m);q=normalize(cross(dz,dx));k=m;}
  else{w=vec3(p.x,p.y*a.z,Z0);q=vec3(0.,0.,1.);tes=p.y*(1.-a.z);l=vec2(p.x,p.y*a.z);}
  gl_Position=M*vec4(w,1.);}`;
  var FS = `in vec3 w,q;in vec2 l;in float k,tes;uniform float K,F,Z0,Zm;uniform int A,B;out vec4 o;` + LUCE + `
void main(){vec3 N=normalize(q);float oc=mix(.55,1.,smoothstep(-.02,.30,w.y));
  if(K<.5){vec3 V=E-w;if(w.z>F+.02&&A!=9){}int m=A;float om=1.;if(w.z>F)om=mix(.62,1.,smoothstep(0.,3.2,w.z-F)*.0+.55);o=vec4(luce(pelle(m,l),N,w,oc*(w.z>F?om:1.)),1.);return;}
  if(K<1.5){if(w.z<Z0||l.y>Zm)discard;bool ro=dot(N,E-w)<0.;vec4 c=pelle(B,l);if(ro){N=-N;c=vec4(mix(c.rgb,vec3(.86,.83,.76),.75),.02);}o=vec4(luce(c,N,w,mix(oc,1.,k)),1.);return;}
  vec4 c=vec4(mix(vec3(.80,.66,.47),vec3(.70,.54,.35),v(l*vec2(9.,9.))*.5+h(floor(l*70.))*.5),.02);if(tes<.022){c=pelle(B,vec2(l.x*3.,w.z));}o=vec4(luce(c,vec3(0.,.25,.97),w,mix(.7,1.,smoothstep(0.,.4,w.y))),1.);}`;
  var VO = 'uniform mat4 M;layout(location=0) in vec3 a;out vec3 w;void main(){w=a;gl_Position=M*vec4(a,1.);}';
  var FO = 'in vec3 w;uniform vec2 L;uniform float Z0,F;out vec4 o;void main(){float x=abs(w.x-.16)-L.x,z=w.z-Z0-.12,a=smoothstep(.85,-.15,x)*smoothstep(.75,-.25,z)*.40;a*=smoothstep(-26.,-12.,w.z)*.4+.6;o=vec4(vec3(.05,.14,.07)*a,a);}';
  var VR = 'uniform mat4 M;uniform float F,LU;layout(location=0) in vec3 a;out vec3 w,q;out vec2 l;out float t;void main(){float c=cos(a.x),s=sin(a.x);float R=a.z*1.05;w=vec3(a.y*LU*.5,1.35+2.35+c*R,F+3.6+2.35+1.0+s*R);q=a.z>.99&&abs(a.y)<1.01?vec3(0.,c,s):vec3(sign(a.y),0.,0.);l=vec2((a.y*.5+.5)*LU,a.x*1.05);t=a.z;gl_Position=M*vec4(w,1.);}';
  var G, O; try { G = Tre.prog(gl, VS, FS, []); O = Tre.prog(gl, VO, FO, []); } catch (e) { hero.classList.add('statico'); console.warn(e.message); return; }
  var ZA = 7.2, ZB = -26;
  function striscia(nz, z0, z1) { var v = [], id = [], i, j; for (j = 0; j <= nz; j++) for (i = 0; i < NP; i++) v.push(i, z0 + (z1 - z0) * j / nz, 0); for (j = 0; j < nz; j++) for (i = 0; i < NP - 1; i++) { var q = j * NP + i; id.push(q, q + 1, q + NP + 1, q, q + NP + 1, q + NP); } return monta(v, id); }
  function monta(v, id) { var o = gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(id), gl.STATIC_DRAW); gl.bindVertexArray(null); return { o: o, n: id.length }; }
  var legno = striscia(1, ZA, ZB), foglio = striscia(260, ZA + 7, ZB), tv = [], ti = []; for (var i = 0; i < NP; i++) tv.push(i, 0, 1, i, 0, 0); for (i = 0; i < NP - 1; i++) { var q = i * 2; ti.push(q, q + 1, q + 3, q, q + 3, q + 2); }
  var testa = monta(tv, ti), terra = monta([-9, 0, 12, 9, 0, 12, 9, 0, -28, -9, 0, -28], [0, 1, 2, 0, 2, 3]);

  hero.classList.add('vivo');
  /* Il foglio avanza dal fondo verso di noi: F è il punto in cui aderisce. "sotto" è la pelle di prima */
  var st = { m: 1, f: ZB, z: ZA + 7 }, da = PROF[0], a_ = PROF[0], P = new Float32Array(PROF[0]), sotto = 4, sopra = 0, vivo = true, m = [0, 0], mt = [0, 0], tw;
  function avvolgi(s) { if (tw) tw.kill(); st.f = ZB + 8; st.z = ZA + 7; tw = gsap.timeline().to(st, { f: ZA + .3, duration: s, ease: 'power2.inOut' }).to(st, { z: ZA, duration: .35, ease: 'power2.out' }, '-=.12'); }
  alCambio[0] = function (i) { da = new Float32Array(P); a_ = PROF[i]; st.m = 0; gsap.killTweensOf(st, 'm'); gsap.to(st, { m: 1, duration: .9, ease: 'power3.inOut' }); };
  alCambio[1] = function (i) { if (i === sopra) return; if (st.f > ZA - 6) sotto = sopra; sopra = i; avvolgi(2.4); };
  gsap.delayedCall(.5, function () { avvolgi(3.4); });
  hero.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  gl.enable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  gsap.ticker.add(function () {
    if (!vivo) return; m[0] += (mt[0] - m[0]) * .05; m[1] += (mt[1] - m[1]) * .05; for (var i = 0; i < P.length; i++) P[i] = da[i] + (a_[i] - da[i]) * st.m;
    var W = tela.clientWidth, H = tela.clientHeight, tel = W < 800; Tre.misura(tela, 1.75); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var az = (tel ? .50 : .62) + m[0] * .07, el = (tel ? .50 : .36) + m[1] * .04, di = tel ? 13 : 10.5, c = [0, .3, ZA - 1], E = [c[0] + Math.sin(az) * Math.cos(el) * di, c[1] + Math.sin(el) * di, c[2] + Math.cos(az) * Math.cos(el) * di];
    var M = Tre.mul(Tre.lente(.52, W / H, tel ? .05 : .22, tel ? -.22 : -.36, .5, 80), Tre.guarda(E, c, [0, 1, 0])), LU = P[NP * 4], F = -st.f;
    /* in scena il foglio arriva dal fondo: z crescente verso chi guarda, quindi specchiamo il verso della posa */
    gl.enable(gl.BLEND); gl.depthMask(false); gl.useProgram(O.p); gl.uniformMatrix4fv(O.u.M, false, M); gl.uniform2f(O.u.L, Math.abs(P[0]), 0); gl.uniform1f(O.u.Z0, ZA); gl.bindVertexArray(terra.o); gl.drawElements(gl.TRIANGLES, 6, gl.UNSIGNED_INT, 0); gl.depthMask(true); gl.disable(gl.BLEND);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.M, false, M); gl.uniform3fv(G.u.E, E); gl.uniform4fv(G.u.P, P.subarray(0, NP * 4)); gl.uniform1f(G.u.LU, LU); gl.uniform1f(G.u.F, st.f); gl.uniform1f(G.u.Z0, st.f > ZA ? ZA : ZB); gl.uniform1i(G.u.A, sotto); gl.uniform1i(G.u.B, sopra);
    gl.uniform1f(G.u.K, 0); gl.bindVertexArray(legno.o); gl.drawElements(gl.TRIANGLES, legno.n, gl.UNSIGNED_INT, 0);
    gl.uniform1f(G.u.Z0, ZA); gl.uniform1i(G.u.B, st.f > ZA ? sopra : sotto); gl.uniform1f(G.u.K, 2); gl.bindVertexArray(testa.o); gl.drawElements(gl.TRIANGLES, testa.n, gl.UNSIGNED_INT, 0);
    if (st.f > ZB + .1) { gl.uniform1f(G.u.Z0, st.f > ZA ? -99 : -99); gl.uniform1i(G.u.B, sopra); gl.uniform1f(G.u.Zm, st.z); gl.uniform1f(G.u.K, 1); gl.bindVertexArray(foglio.o); gl.drawElements(gl.TRIANGLES, foglio.n, gl.UNSIGNED_INT, 0); }
  });
})();
