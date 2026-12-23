/* Colorificio San Gimignano. La lente legge il colore di una foto, la vernice si versa da lì e tinge la pagina.
   Le foto di chi visita restano sul suo dispositivo: si leggono in un canvas, non partono mai.
   Senza WebGL2 o con "riduci movimento" la vernice è una campitura piatta, ma la lettura funziona lo stesso. */
(function () {
  'use strict';
  var d = document, root = d.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-hero]'), foto = hero.querySelector('.foto'), im = foto.querySelector('img'), lente = hero.querySelector('.lente'), letto = hero.querySelector('[data-letto]'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Lettura: media di un cerchietto di pixel, poi coordinate CIE L*a*b* */
  var lav = d.createElement('canvas'), ctx = lav.getContext('2d', { willReadFrequently: true }), pos = [.25, .5], ox = 0, rgb = [31, 111, 115];
  function carica() { var k = Math.min(1, 700 / im.naturalWidth); lav.width = Math.round(im.naturalWidth * k); lav.height = Math.round(im.naturalHeight * k); ctx.drawImage(im, 0, 0, lav.width, lav.height); }
  function lin(v) { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }
  function lab(c) {
    var r = lin(c[0]), g = lin(c[1]), b = lin(c[2]), f = function (t) { return t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116; };
    var x = f((.4124 * r + .3576 * g + .1805 * b) / .95047), y = f(.2126 * r + .7152 * g + .0722 * b), z = f((.0193 * r + .1192 * g + .9505 * b) / 1.08883);
    return [116 * y - 16, 500 * (x - y), 200 * (y - z)].map(Math.round);
  }
  function hex(c) { return '#' + c.map(function (v) { return ('0' + Math.round(v).toString(16)).slice(-2); }).join(''); }
  function leggi() {
    if (!lav.width) return; var r = foto.getBoundingClientRect(), k = Math.max(r.width / lav.width, r.height / lav.height);
    var x = (pos[0] * r.width - (r.width - lav.width * k) * ox) / k, y = (pos[1] * r.height - r.height / 2) / k + lav.height / 2, n = 9;
    var q = ctx.getImageData(Math.max(0, Math.min(lav.width - n, Math.round(x - n / 2))), Math.max(0, Math.min(lav.height - n, Math.round(y - n / 2))), n, n).data, s = [0, 0, 0];
    for (var i = 0; i < q.length; i += 4) { s[0] += q[i]; s[1] += q[i + 1]; s[2] += q[i + 2]; }
    rgb = s.map(function (v) { return v / (n * n); }); tingi();
  }
  function tingi() {
    var Y = .2126 * lin(rgb[0]) + .7152 * lin(rgb[1]) + .0722 * lin(rgb[2]), L = lab(rgb), bianco = 1.05 / (Y + .05) > (Y + .05) / .058;
    root.style.setProperty('--tinta', hex(rgb)); root.style.setProperty('--su', bianco ? '#fff' : '#17171c');
    var t = 'L* ' + L[0] + '  a* ' + L[1] + '  b* ' + L[2]; letto.textContent = t; var c = d.getElementById('colore-letto'); if (c) c.value = t + ' (' + hex(rgb) + ')';
    lente.setAttribute('aria-valuetext', t);
  }
  var campo = d.querySelector('form [name="colore"]'); if (campo) { d.querySelector('label[for="colore"]').htmlFor = 'colore-letto'; campo.id = 'colore-letto'; campo.setAttribute('aria-describedby', 'colore-e'); }
  function metti() { var r = foto.getBoundingClientRect(), h = hero.getBoundingClientRect(); lente.style.transform = 'translate(' + (r.left - h.left + pos[0] * r.width) + 'px,' + (r.top - h.top + pos[1] * r.height) + 'px)'; }
  var presa = false, versa = function () {};
  function muovi(e) { var r = foto.getBoundingClientRect(); pos = [Math.max(.06, Math.min(.96, (e.clientX - r.left) / r.width)), Math.max(.05, Math.min(.95, (e.clientY - r.top) / r.height))]; metti(); leggi(); }
  lente.addEventListener('pointerdown', function (e) { presa = true; lente.setPointerCapture(e.pointerId); });
  lente.addEventListener('pointermove', function (e) { if (presa) muovi(e); });
  ['pointerup', 'pointercancel'].forEach(function (k) { lente.addEventListener(k, function () { presa = false; }); });
  foto.addEventListener('click', function (e) { muovi(e); });
  lente.addEventListener('keydown', function (e) { var k = { ArrowLeft: [-.03, 0], ArrowRight: [.03, 0], ArrowUp: [0, -.03], ArrowDown: [0, .03] }[e.key]; if (!k) return; e.preventDefault(); pos = [Math.max(.06, Math.min(.96, pos[0] + k[0])), Math.max(.05, Math.min(.95, pos[1] + k[1]))]; metti(); leggi(); });
  function cambia(src, p, b) {
    ox = b ? +b.dataset.ox : .5; im.style.objectPosition = ox * 100 + '% 50%';
    hero.querySelectorAll('[data-foto]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    im.onload = function () { pos = p; carica(); metti(); leggi(); }; im.src = src; if (b) im.alt = b.getAttribute('aria-label'); else im.alt = 'La foto che avete scelto';
  }
  hero.querySelectorAll('[data-foto]').forEach(function (b) { b.addEventListener('click', function () { cambia(b.dataset.foto, punto(b), b); }); });
  /* Il punto è dato sulla foto intera: qui diventa un punto della parte visibile */
  function punto(b) { var r = foto.getBoundingClientRect(), w = +b.dataset.w, k = Math.max(r.width / w, r.height); return [Math.max(.1, Math.min(.9, (+b.dataset.x * w * k + (r.width - w * k) * b.dataset.ox) / r.width)), Math.max(.1, Math.min(.78, ((+b.dataset.y - .5) * k + r.height / 2) / r.height))]; }
  hero.querySelector('[data-file]').addEventListener('change', function (e) { var f = e.target.files[0]; if (f) cambia(URL.createObjectURL(f), [.5, .5], null); });
  function primo() { pos = punto(hero.querySelector('[data-foto]')); carica(); metti(); leggi(); }
  if (im.complete && im.naturalWidth) primo(); else im.addEventListener('load', primo, { once: true });
  addEventListener('resize', function () { metti(); leggi(); });

  /* Brillantezza */
  var gs = d.querySelector('[data-gloss]'), cur = gs.querySelector('input'), ou = gs.querySelector('output'), G = .62;
  function lucido() { var v = +cur.value; G = v / 100; ou.textContent = v + ', ' + (v < 10 ? 'opaco' : v < 35 ? 'satinato' : v < 70 ? 'semilucido' : 'lucido'); }
  cur.addEventListener('input', lucido); lucido();

  if (reduce || !window.gsap || !window.Tre) return;
  var VS = 'in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var RUM = `float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
`;
  function scena(tela, fs, alfa) {
    var gl = tela.getContext('webgl2', { antialias: false, alpha: alfa, premultipliedAlpha: true }); if (!gl) return null;
    var g; try { g = Tre.prog(gl, VS, fs); } catch (e) { return null; }
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.useProgram(g.p);
    var s = { gl: gl, u: g.u, vivo: true }; new IntersectionObserver(function (e) { s.vivo = e[0].isIntersecting; }).observe(tela); return s;
  }
  /* Vernice densa: un bordo che cola sulla foto e uno strato nuovo che si allarga dal punto letto */
  var A = scena(hero.querySelector('canvas'), RUM + `uniform vec2 R,P,M;uniform vec3 C0,C1;uniform float T,E,V,F;out vec4 o;
float bordo(vec2 g){                      /* distanza dal bordo: positiva dentro la vernice */
  float a=V>.5?g.x:g.y,q=V>.5?1.-g.y:g.x;                                                        /* q corre lungo il bordo */
  float w=(n(vec2(q*3.1+1.7,T*.10))-.5)*.16+(n(vec2(q*7.5,T*.13+4.))-.5)*.075;
  float gc=0.;for(int i=0;i<5;i++){float f=float(i),c=(f+.5+.55*(h(vec2(f,2.))-.5))/5.*(V>.5?1.:R.x/R.y),l=.05+.10*h(vec2(f,7.))+.03*sin(T*.3+f*2.);gc+=l*exp(-pow((q-c)*(V>.5?17.:24.),2.));}
  return V>.5?E+w+gc-a:a-(E-w*.55-gc*.7);}
float strato(vec2 g){return F-length((g-P)*vec2(1.,1.12))+(n(g*3.2+7.)-.5)*.34+(n(g*8.)-.5)*.08;}
float alt(vec2 g){float b=max(bordo(g),0.),s=strato(g);
  float z=.115*(1.-exp(-b*17.));z+=.030*(n(g*2.1+vec2(T*.05,-T*.07))-.5)+.018*(n(g*vec2(3.2,5.)+vec2(-T*.06,T*.04)+3.)-.5);
  z+=.042*(1.-exp(-max(s,0.)*20.));vec2 m=g-M;z+=.03*exp(-dot(m,m)*42.);return z;}
float luce(vec3 r){                       /* grande finestra da studio, con i montanti */
  vec2 w=r.xy-vec2(-.30,.50);float f=smoothstep(.36,.31,abs(w.x))*smoothstep(.30,.25,abs(w.y));f*=1.-.85*smoothstep(.022,.010,abs(w.x));f*=1.-.85*smoothstep(.022,.010,abs(w.y));
  float l=smoothstep(.09,.02,abs(r.x-.66))*smoothstep(.7,.2,abs(r.y-.1));return f+l*.55;}
void main(){
  vec2 g=gl_FragCoord.xy/R.y;float b=bordo(g),px=1./R.y;
  float sh=.42*smoothstep(-.075,.02,b)*smoothstep(.0,-.004,b);                                    /* ombra della vernice sulla foto */
  if(b<-.09){o=vec4(0.);return;}
  float e=.0035;vec3 N=normalize(vec3(-(alt(g+vec2(e,0.))-alt(g-vec2(e,0.)))/(2.*e),-(alt(g+vec2(0.,e))-alt(g-vec2(0.,e)))/(2.*e),1.));
  vec3 c=mix(C0,C1,smoothstep(-.003,.003,strato(g)));c*=c;
  vec3 V3=normalize(vec3((g-vec2(R.x/R.y*.5,.5))*.35,-1.));vec3 r=reflect(V3,N);vec3 L=normalize(vec3(-.45,.62,.65));
  float df=max(dot(N,L),0.);vec3 k=c*(.42+.80*df);float fr=.05+.95*pow(1.-max(dot(-V3,N),0.),5.);
  k+=(luce(r)*2.1+.16*smoothstep(-.2,1.,r.y))*fr+vec3(.55)*pow(max(dot(r,L),0.),70.)*.5;
  k=sqrt(clamp(k,0.,1.));float a=smoothstep(-px,px,b);o=vec4(k*a,max(a,sh));}`, true);
  var B = scena(gs.querySelector('canvas'), RUM + `uniform vec2 R;uniform vec3 C1;uniform float T,G;uniform vec2 M;out vec4 o;
float fin(vec2 p,float s){                /* finestra riflessa, sfocata dalla ruvidità */
  float f=0.;for(int i=0;i<3;i++){float x=float(i)*1.02-1.02;vec2 q=p-vec2(x,0.);float a=(smoothstep(-s,s,.42-abs(q.x)))*(smoothstep(-s,s,.86-abs(q.y)));float cr=max(smoothstep(.02+s,.02-s,abs(q.x)),smoothstep(.02+s,.02-s,abs(q.y-.22)));f+=a*(1.-cr*clamp(1.2-s*2.2,0.,1.));}return f;}
void main(){
  vec2 g=(gl_FragCoord.xy-.5*R)/R.y;vec3 c=C1*C1;float ru=pow(1.-G,1.6);
  vec2 u=g+vec2(M.x*.06,M.y*.03);float s=.004+ru*.62;
  float bu=(n(g*vec2(5.,3.)+2.)-.5)*.010+(n(g*170.)-.5)*.004*(1.-G)*6.;                             /* buccia: la superficie non è mai perfetta */
  vec2 p=vec2(u.x*1.15+u.y*.30,(u.y-.20)*1.35)*vec2(1.25,1.15)+bu;
  float f=fin(p,s)*mix(.04,.86,pow(G,1.4))*smoothstep(-.42,.12,g.y);
  vec3 k=c*(.62+.50*smoothstep(-.6,.6,g.y+g.x*-.25));k+=vec3(f)*mix(.55,.9,G);k+=.02*(1.-G);k*=1.-.05*(h(gl_FragCoord.xy)-.5)*(1.2-G);
  o=vec4(sqrt(clamp(k,0.,1.)),1.);}`, false);
  if (!A) return;
  var c0 = null, c1 = null, F = 0, attesa = 0, ult = '', avvio = { v: 0 }, m = [0, 0], mt = [0, 0], g3 = .62, cg = [.12, .43, .45];
  hero.style.background = 'none'; gsap.to(avvio, { v: 1, duration: 1.7, ease: 'power3.out', delay: .1 });
  addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2]; });
  gsap.ticker.add(function (t, dt) {
    dt = Math.min(dt, 60) / 1000; var obj = rgb.map(function (v) { return v / 255; });
    m[0] += (mt[0] - m[0]) * .07; m[1] += (mt[1] - m[1]) * .07;
    if (!c1) { c0 = obj.slice(); c1 = obj.slice(); F = 9; }
    var dif = Math.abs(c1[0] - obj[0]) + Math.abs(c1[1] - obj[1]) + Math.abs(c1[2] - obj[2]);
    if (dif > .012) { if (F > 1.0) { c0 = c1; c1 = obj.slice(); F = -.12; } else for (var i = 0; i < 3; i++) c1[i] += (obj[i] - c1[i]) * .25; }
    F = Math.min(9, F + dt * (.5 + Math.max(F, 0) * 2.1));
    if (A.vivo) {
      var tela = A.gl.canvas, h = tela.clientHeight, w = tela.clientWidth, mob = matchMedia('(max-width:960px)').matches, r = foto.getBoundingClientRect(), q = hero.getBoundingClientRect(), gl = A.gl; Tre.misura(tela, mob ? 1.5 : 1.25); gl.viewport(0, 0, tela.width, tela.height);
      gl.uniform2f(A.u.R, tela.width, tela.height); gl.uniform1f(A.u.T, t); gl.uniform1f(A.u.V, mob ? 0 : 1); gl.uniform1f(A.u.E, mob ? 1.15 - (1.15 - (1 - (r.top - q.top) / h)) * avvio.v : -.25 + ((r.left - q.left) / h + .25) * avvio.v);
      gl.uniform2f(A.u.P, (r.left - q.left + pos[0] * r.width) / h, 1 - (r.top - q.top + pos[1] * r.height) / h); gl.uniform1f(A.u.F, F); gl.uniform3fv(A.u.C0, c0); gl.uniform3fv(A.u.C1, c1); gl.uniform2f(A.u.M, (m[0] * .5 + .5) * w / h, m[1] * .5 + .5); gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    if (B && B.vivo) { gl = B.gl; tela = gl.canvas; g3 += (G - g3) * .12; for (i = 0; i < 3; i++) cg[i] += (obj[i] - cg[i]) * .1; Tre.misura(tela, 1.25); gl.viewport(0, 0, tela.width, tela.height); gl.uniform2f(B.u.R, tela.width, tela.height); gl.uniform1f(B.u.T, t); gl.uniform1f(B.u.G, g3); gl.uniform3fv(B.u.C1, cg); gl.uniform2f(B.u.M, m[0], m[1]); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  });
})();
