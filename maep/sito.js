/* Maep. Un utensile in metallo duro calcolato dal profilo: quattro punti da tirare, eliche e taglienti si rifanno in tempo reale.
   Senza WebGL2, senza JavaScript o con "riduci movimento" al suo posto c'è la foto di un utensile vero. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-utensile]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Rastrelliera: si scorre anche trascinando con il mouse */
  (function () {
    var f = d.querySelector('[data-fila]'), x0 = 0, s0 = 0, giu = false;
    f.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; giu = true; x0 = e.clientX; s0 = f.scrollLeft; f.setPointerCapture(e.pointerId); f.classList.add('tira'); });
    f.addEventListener('pointermove', function (e) { if (giu) f.scrollLeft = s0 - (e.clientX - x0); });
    ['pointerup', 'pointercancel'].forEach(function (k) { f.addEventListener(k, function () { giu = false; f.classList.remove('tira'); }); });
    d.querySelectorAll('[data-filter]').forEach(function (b) { b.addEventListener('click', function () { f.scrollLeft = 0; }); });
  })();

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true });
  if (!gl) { hero.classList.add('senza'); return; }

  /* Lunghezze in unità di scena: 1 unità = 10 mm di raggio. Lo stelo ha diametro 20 mm. */
  var CAP = .5, LT = 5.2, LS = 13;
  var LIB = `uniform vec4 X,H;uniform float D,NT;
const float PI=3.14159265;
float pr(float x){                       /* raggio del profilo: retta spezzata tra i quattro punti, poi lo stelo */
  if(x<X.x)return H.x;if(x<X.y)return mix(H.x,H.y,(x-X.x)/(X.y-X.x));if(x<X.z)return mix(H.y,H.z,(x-X.y)/(X.z-X.y));if(x<X.w)return mix(H.z,H.w,(x-X.z)/(X.w-X.z));
  if(x<X.w+.55)return H.w;return mix(H.w,1.,clamp((x-X.w-.55)/.3,0.,1.));}
float sez(float f,float x){              /* sezione: tagliente vivo, spoglia, gola per il truciolo */
  float c=fract(f/(2.*PI)*NT);
  float r=1.;r=mix(r,.93,smoothstep(.07,.10,c));r=mix(r,.84,smoothstep(.1,.42,c));r=mix(r,.46,smoothstep(.36,.66,c));r=mix(r,.60,smoothstep(.70,.95,c));r=mix(r,1.,smoothstep(.965,.995,c));
  float fine=smoothstep(X.w+.9,X.w-.5,x);return mix(1.,r,fine);}
vec3 pos(float s,float f){               /* s<0: testa del tagliente; oltre LS: fondo dello stelo */
  float x=max(s,0.),k=s<0.?max(0.,1.+s/${CAP.toFixed(2)}):1.;if(s>${LS.toFixed(1)}){k=max(0.,1.-(s-${LS.toFixed(1)})/.4);x=${LS.toFixed(1)};}
  float r=pr(x)*sez(f,x)*k;if(s>${(LS - .12).toFixed(2)}&&s<=${LS.toFixed(1)})r*=1.-.08*smoothstep(${(LS - .12).toFixed(2)},${LS.toFixed(1)},s);
  float in_=s<0.?(1.-k)*.16*pr(0.)+(1.-sez(f,0.))*.22:0.;float g=f-x*D;return vec3(x+in_,r*cos(g),r*sin(g));}          /* f gira con l'elica: i taglienti restano netti */
`;
  var VS = 'in vec3 a;uniform mat4 M;uniform mat3 G;out vec2 v;out vec3 w;' + LIB + 'void main(){v=a.xy;vec3 p=pos(a.x,a.y);w=G*p;gl_Position=M*vec4(w,1.);}';
  var AMB = `
vec3 amb(vec3 r,vec3 aria){              /* studio arancione: pannelli luminosi sopra e di lato, fondo scuro sotto */
  vec3 c=mix(vec3(.30,.085,.02),aria*.92,smoothstep(-.75,.35,r.y));
  c=mix(c,vec3(.05,.03,.03),smoothstep(-.05,-.8,r.y)*.48);
  float p=smoothstep(.22,.44,r.y)*smoothstep(.92,.70,r.y)*smoothstep(1.3,.8,abs(r.x+.1));c+=vec3(1.35,1.37,1.40)*p;
  float q=smoothstep(-.06,.0,r.y)*smoothstep(.16,.08,r.y);c+=vec3(.7,.69,.67)*q*smoothstep(-.2,.6,r.z);
  float l=smoothstep(.62,.70,-r.x)*smoothstep(-.3,.5,r.y);c+=vec3(1.2,1.15,1.1)*l;return c;}
`;
  var FS = 'in vec2 v;in vec3 w;uniform mat3 G;uniform vec3 O,C;uniform float B;out vec4 o;' + LIB + AMB + `
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){
  float e=.004;vec3 a=pos(v.x+e,v.y)-pos(v.x-e,v.y),b=pos(v.x,v.y+e)-pos(v.x,v.y-e);vec3 n=normalize(cross(a,b));if(dot(n,n)<.5)n=vec3(-1.,0.,0.);
  float mola=h(vec2(floor(v.x*90.),3.))-.5;n=normalize(n+vec3(mola*.05,0.,0.));             /* righe lasciate dalla mola */
  vec3 N=normalize(G*n),V=normalize(w-O);if(dot(N,V)>0.)N=-N;vec3 R=reflect(V,N);
  float s=smoothstep(X.w+.62,X.w+.52,v.x);                                                        /* dove finisce il rivestimento */
  vec3 F0=mix(vec3(.72,.745,.77),C,s*B);float fr=pow(1.-max(dot(-V,N),0.),5.);
  vec3 c=amb(R,vec3(1.,.415,.12))*mix(F0,vec3(1.),fr*.6);
  float gola=mix(1.,smoothstep(.44,.9,sez(v.y,max(v.x,0.)))*.62+.38,step(v.x,X.w+.5));c*=gola;
  c+=F0*.14*max(dot(N,normalize(vec3(-.3,.9,.5))),0.);
  c=c/(1.+c*.32)*1.22;o=vec4(pow(clamp(c,0.,1.),vec3(.92)),1.);}`;
  /* Fondo: piano arancione con l'ombra morbida dell'utensile */
  var VF = 'in vec3 a;void main(){gl_Position=vec4(a.xy,.9999,1.);}';
  var FF = 'uniform vec2 Z;uniform mat3 I;uniform vec3 T;out vec4 o;' + LIB + `
void main(){vec2 u=gl_FragCoord.xy/Z;vec3 q=I*vec3(gl_FragCoord.xy,1.);float x=q.x,y=q.y+1.45;           /* q: coordinate del disegno, asse e raggio */
  float r=pr(clamp(x,0.,20.))*.9,dd=abs(y)-r;dd=max(dd,-x);float sh=smoothstep(1.7,-1.1,dd);
  vec3 c=vec3(1.,.415,.12);c=mix(c,vec3(1.,.50,.19),smoothstep(.2,1.,u.y)*.55);c=mix(c,vec3(.70,.215,.03),sh*.62);o=vec4(c,1.);}`;
  var A, F; try { A = Tre.prog(gl, VS, FS); F = Tre.prog(gl, VF, FF); } catch (e) { hero.classList.add('senza'); return; }

  /* Reticolo: fitto vicino alla punta, rado sullo stelo */
  var NS = 300, NF = 220, v = [], ix = [], i, j, S = [];
  for (i = 0; i <= 14; i++) S.push(-CAP + CAP * i / 14);
  for (i = 1; i <= NS - 60; i++) S.push(LT * i / (NS - 60)); for (i = 1; i <= 40; i++) S.push(LT + (LS - LT) * i / 40); for (i = 1; i <= 6; i++) S.push(LS + .4 * i / 6);
  S.forEach(function (s) { for (j = 0; j <= NF; j++) v.push(s, j / NF * Math.PI * 2, 0); });
  for (i = 0; i < S.length - 1; i++) for (j = 0; j < NF; j++) { var p = i * (NF + 1) + j, q = p + NF + 1; ix.push(p, q, p + 1, p + 1, q, q + 1); }
  function vao(dati, ind) { var o = gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(dati), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0); if (ind) { gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(ind), gl.STATIC_DRAW); } gl.bindVertexArray(null); return o; }
  var corpo = vao(v, ix), piano = vao([-1, -1, 0, 3, -1, 0, -1, 3, 0]);

  var X = [0, 1.25, 1.95, 3.7], H = [.52, .52, 1.12, 1.12], Hv = [.05, .05, .05, .05], ang = 0, vel = 0, B = { v: 1 }, C = [.98, .74, .20], Cv = C.slice();
  var COL = [[[.72, .745, .77], 'Senza rivestimento'], [[.98, .73, .19], 'Oro'], [[.50, .235, .20], 'Bruno'], [[.135, .15, .185], 'Nero']];
  var punti = [].slice.call(hero.querySelectorAll('.pt')), nome = hero.querySelector('[data-nome]'), scelto = 1, toccato = false;
  function colore(k) { scelto = k; C = COL[k][0]; nome.textContent = COL[k][1]; hero.querySelectorAll('[data-c]').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.c === k); }); }
  hero.querySelectorAll('[data-c]').forEach(function (b) { b.addEventListener('click', function () { colore(+b.dataset.c); }); }); colore(1);
  function mm(i) { return (H[i] * 20).toFixed(1).replace('.', ','); }
  function scrivi() { punti.forEach(function (b, i) { b.querySelector('b').textContent = '\u00d8 ' + mm(i); b.setAttribute('aria-valuenow', (H[i] * 20).toFixed(1)); b.setAttribute('aria-valuetext', mm(i) + ' millimetri'); }); }
  scrivi();
  var E = {}, px = 100, presa = -1, ps = null;
  function lim(i) { H[i] = Math.max(.2, Math.min(1.9, H[i])); var a = i ? X[i - 1] + .06 : 0, b = i < 3 ? X[i + 1] - .06 : 4.2; X[i] = i ? Math.max(a, Math.min(b, X[i])) : 0; }
  punti.forEach(function (b, i) {
    b.addEventListener('pointerdown', function (e) { presa = i; ps = [e.clientX, e.clientY, X[i], H[i]]; b.setPointerCapture(e.pointerId); toccato = true; });
    b.addEventListener('pointermove', function (e) { if (presa !== i) return; var c = Math.cos(E.g), s = Math.sin(E.g), x = (e.clientX - ps[0]) / px, y = -(e.clientY - ps[1]) / px; X[i] = ps[2] + (x * c + y * s) / E.cy; H[i] = ps[3] + (-x * s + y * c); lim(i); scrivi(); });
    ['pointerup', 'pointercancel'].forEach(function (k) { b.addEventListener(k, function () { presa = -1; }); });
    b.addEventListener('keydown', function (e) { var k = { ArrowUp: [0, .05], ArrowDown: [0, -.05], ArrowRight: [.08, 0], ArrowLeft: [-.08, 0] }[e.key]; if (!k) return; e.preventDefault(); toccato = true; X[i] += k[0]; H[i] += k[1]; lim(i); scrivi(); });
  });
  /* Il profilo disegnato finisce nella richiesta */
  hero.querySelector('[data-usa]').addEventListener('click', function () {
    var f = d.querySelector('[name="messaggio"]'); if (!toccato || f.value) return;
    f.value = 'Profilo provato sul sito, dalla punta: ' + [0, 1, 2, 3].map(function (i) { return '\u00d8 ' + mm(i) + ' mm a ' + (X[i] * 10).toFixed(0) + ' mm'; }).join(', ') + '. Finitura: ' + COL[scelto][1].toLowerCase() + '.\nMateriale da lavorare: ';
  });

  hero.classList.add('vivo'); if (ScrollTrigger) ScrollTrigger.refresh();
  gsap.to(Hv, { 0: H[0], 1: H[1], 2: H[2], 3: H[3], duration: 1.5, ease: 'expo.inOut', delay: .15, onComplete: function () { pronto = true; } });
  var pronto = false, vivo = true, sy = scrollY; vel = 16;
  gl.enable(gl.DEPTH_TEST);
  function rot(z, y, x) { /* colonne di Rz*Ry*Rx */
    var a = Math.cos(z), b = Math.sin(z), c = Math.cos(y), e = Math.sin(y), f = Math.cos(x), g = Math.sin(x);
    return [a * c, b * c, -e, a * e * g - b * f, b * e * g + a * f, c * g, a * e * f + b * g, b * e * f - a * g, c * f]; }
  gsap.ticker.add(function (t, dt) {
    if (!vivo) return; dt = Math.min(dt, 60) / 1000;
    var k = 1 - Math.pow(.0005, dt), i; if (pronto) for (i = 0; i < 4; i++) Hv[i] += (H[i] - Hv[i]) * Math.min(1, k * 1.6); for (i = 0; i < 3; i++) Cv[i] += (C[i] - Cv[i]) * k;
    vel += (.75 - vel) * (1 - Math.pow(.16, dt)); vel += Math.abs(scrollY - sy) * .012; sy = scrollY; ang -= Math.min(vel, 24) * dt;
    Tre.misura(tela, 1.75); var W = tela.width, Q = tela.height, cw = tela.clientWidth, ch = tela.clientHeight, tel = cw < 800;
    /* Lente lunga: l'utensile quasi parallelo allo schermo, la punta a sinistra */
    var gz = tel ? .60 : .115, gy = tel ? .10 : .16, dist = 46; E.g = gz; E.cy = Math.cos(gy);
    px = tel ? Math.min(cw * .2, ch * .092) : Math.min(cw * .087, ch * .142); var fov = 2 * Math.atan(ch / px / 2 / dist);
    var cx = tel ? cw * .13 : cw * .115, cyy = tel ? ch * .70 : ch * .685;                          /* dove sta la punta, in pixel */
    var tx = (cw / 2 - cx) / px, ty = (cyy - ch / 2) / px, occhio = [tx, ty, dist];
    var M = Tre.mul(Tre.lente(fov, W / Q, 0, 0, 5, 90), Tre.guarda(occhio, [tx, ty, 0], [0, 1, 0]));
    var G = rot(gz, gy, 0);
    gl.viewport(0, 0, W, Q); gl.clear(gl.DEPTH_BUFFER_BIT);
    /* Pixel -> coordinate del disegno (asse, distanza dall'asse) */
    var r = W / cw, c = Math.cos(gz), s = Math.sin(gz), y0 = Q - cyy * r, x0 = cx * r, m = 1 / (px * r), n = m / Math.cos(gy);
    var I = [c * n, -s * m, 0, s * n, c * m, 0, -(c * x0 + s * y0) * n, -(-s * x0 + c * y0) * m, 1];
    gl.useProgram(F.p); gl.depthMask(false); gl.uniform2f(F.u.Z, W, Q); gl.uniformMatrix3fv(F.u.I, false, I); gl.uniform4fv(F.u.X, X); gl.uniform4fv(F.u.H, Hv); gl.bindVertexArray(piano); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.depthMask(true);
    gl.useProgram(A.p); gl.uniformMatrix4fv(A.u.M, false, M); gl.uniformMatrix3fv(A.u.G, false, rot(gz, gy, ang)); gl.uniform4fv(A.u.X, X); gl.uniform4fv(A.u.H, Hv); gl.uniform1f(A.u.D, .95); gl.uniform1f(A.u.NT, 3); gl.uniform3fv(A.u.O, occhio); gl.uniform3fv(A.u.C, Cv); gl.uniform1f(A.u.B, 1);
    gl.bindVertexArray(corpo); gl.drawElements(gl.TRIANGLES, ix.length, gl.UNSIGNED_INT, 0);
    for (i = 0; i < 4; i++) { var a = X[i] * E.cy, b = Hv[i]; punti[i].style.transform = 'translate(' + (cx + (a * c - b * s) * px).toFixed(1) + 'px,' + (cyy - (a * s + b * c) * px).toFixed(1) + 'px)'; }
  });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
})();
