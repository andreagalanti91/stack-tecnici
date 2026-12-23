/* Ortimini. L'alluminio liquido prende la forma di un getto vero, si raffredda e diventa la sua foto.
   Passando sopra col puntatore il pezzo torna a sciogliersi in quel punto. Senza WebGL2, senza JavaScript
   o con "riduci movimento" resta la foto del getto. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-colata]');

  var VS = '#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = `#version 300 es
precision highp float;
uniform sampler2D uC,uF; uniform vec2 uR,uM; uniform vec3 uP; uniform float uT,uS,uK,uH,uO,uI,uE; out vec4 o;
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
float smx(float a,float b,float k){float h=clamp(.5+.5*(a-b)/k,0.,1.);return mix(b,a,h)+k*h*(1.-h);}
float gocce(vec2 p){
  float t=uT*.55,e=-9.;
  for(int i=0;i<7;i++){float f=float(i);
    vec2 c=vec2(sin(t*(.7+f*.13)+f*2.1)*(.13+.035*f),cos(t*(.55+f*.11)+f*1.7)*(.10+.028*f));
    e=smx(e,(.17-.014*f)-length(p-c),.13);}
  return smx(e,.075*uE-length(p-uM),.16);}
float forma(vec2 p){vec2 q=clamp(p,vec2(-.495),vec2(.495));float v=texture(uF,vec2((q.x+.5+uI)/3.,.5-q.y)).r;return v-length(p-q);}
float campo(vec2 p){
  float w=1.-uS; vec2 g=p+w*uS*.09*(vec2(ns(p*5.+uT*.7),ns(p*5.+9.-uT*.6))-.5);
  return mix(gocce(p),forma(g),uS);}
float alt(vec2 p){
  float x=campo(p),r=mix(.13,.055,uS),s=clamp(x/r,0.,1.);
  float w=(ns(p*4.2+vec2(uT*.35,-uT*.22))+.5*ns(p*8.5-uT*.3))*mix(.6,.32,uS);
  return (sqrt(1.-(1.-s)*(1.-s))+w*s)*mix(.075,.036,uS);}
vec3 studio(vec3 r){
  float y=r.y+.18*r.x;
  float v=mix(.16,.74,smoothstep(-.55,.75,y));
  v=mix(v,.10,smoothstep(.10,.0,abs(y+.10))*.75);
  v+=.95*smoothstep(.17,.09,abs(y-.44))*smoothstep(-.95,-.1,r.x);
  v+=.55*smoothstep(.09,.03,abs(r.x-.62+.2*r.y));
  v+=.22*smoothstep(.12,.04,abs(y+.52));
  return v*vec3(.965,.985,1.);}
void main(){
  vec2 p=(gl_FragCoord.xy-uP.xy)/uP.z; float x=campo(p),aa=1.4/uP.z;
  float a=smoothstep(-aa,aa,x);
  float sh=smoothstep(-.10,.07,campo(p+vec2(-.018,.062)))*.30*uO;
  if(a<=0.){o=vec4(vec3(.05,.07,.09)*sh,sh);return;}
  float e=.007; vec2 g=vec2(alt(p+vec2(e,0))-alt(p-vec2(e,0)),alt(p+vec2(0,e))-alt(p-vec2(0,e)))/(2.*e);
  vec3 n=normalize(vec3(-g*1.9,1.)),r=reflect(vec3(p*.35,-1.),n);
  vec3 c=studio(normalize(r)); c*=mix(.82,1.,n.z);
  float front=uK*1.5-.25, q=p.y+.5+(ns(p*9.)-.5)*.22;
  float m=length(p-uM)-(ns(p*7.+uT)-.5)*.05, sciolto=uE*smoothstep(.16,.05,m);
  float k=smoothstep(front+.10,front-.10,q)*(1.-sciolto);
  float caldo=uH*(.55+.6*ns(p*3.+uT*.4));
  caldo=max(caldo,smoothstep(.16,.0,abs(q-front))*step(.001,uK)*step(uK,.999)*.9);
  caldo=max(caldo,uE*uK*smoothstep(.055,.0,abs(m-.105))*.85);
  float lu=c.g; vec3 brace=mix(vec3(.95,.24,.02),vec3(1.,.66,.18),smoothstep(.12,.6,lu));
  c=mix(c,brace,clamp(caldo,0.,1.)*(1.-.88*smoothstep(.34,.74,lu)));
  vec3 f=texture(uC,vec2((clamp(p.x,-.499,.499)+.5+uI)/3.,.5-p.y)).rgb;
  c=mix(c,f,k);
  a*=uO; o=vec4(c*a+vec3(.05,.07,.09)*sh*(1.-a),a+sh*(1.-a));
}`;

  function carica(src) { var i = new Image(); i.src = src; return i.decode().then(function () { return i; }); }

  function avvia() {
    var cv = hero.querySelector('canvas'), box = hero.querySelector('[data-pezzo]'), btns = Array.prototype.slice.call(hero.querySelectorAll('[data-getto]'));
    var gl = cv.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false });
    if (!gl) return;
    function sh(t, s) { var x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; }
    var pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { console.warn(gl.getProgramInfoLog(pr)); return; }
    hero.classList.add('viva'); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(pr, 'a'), 2, gl.FLOAT, false, 0, 0);
    var U = {}; ['uC', 'uF', 'uR', 'uM', 'uP', 'uT', 'uS', 'uK', 'uH', 'uO', 'uI', 'uE'].forEach(function (n) { U[n] = gl.getUniformLocation(pr, n); });
    function tex(unit) {
      gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });
    }
    var s = { forma: 0, foto: 0, caldo: 1, op: 0, tocco: 0 }, i = 0, m = [0, 0], mt = [0, 0], P = [0, 0, 1], t0 = performance.now(), run = false, seen = true, tl, scelto = false, pronto = false, sopra = false;

    function misura() {
      var dpr = Math.min(devicePixelRatio || 1, 1.6), H = hero.getBoundingClientRect(), b = box.getBoundingClientRect();
      cv.width = Math.round(H.width * dpr); cv.height = Math.round(H.height * dpr); gl.viewport(0, 0, cv.width, cv.height);
      P = [(b.left - H.left + b.width / 2) * dpr, (H.bottom - b.top - b.height / 2) * dpr, Math.min(b.width, b.height) * dpr];
      if (pronto) disegna();
    }
    function disegna() {
      gl.uniform2f(U.uR, cv.width, cv.height); gl.uniform2f(U.uM, m[0], m[1]); gl.uniform3f(U.uP, P[0], P[1], P[2]);
      gl.uniform1f(U.uT, (performance.now() - t0) / 1000); gl.uniform1f(U.uS, s.forma); gl.uniform1f(U.uK, s.foto); gl.uniform1f(U.uH, s.caldo);
      gl.uniform1f(U.uO, s.op); gl.uniform1f(U.uI, i); gl.uniform1f(U.uE, s.tocco); gl.uniform1i(U.uC, 0); gl.uniform1i(U.uF, 1);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    function giro() {
      if (!seen) { run = false; return; }
      m[0] += (mt[0] - m[0]) * 0.14; m[1] += (mt[1] - m[1]) * 0.14;
      disegna();
      if ((tl && tl.isActive()) || sopra || s.tocco > 0.001 || s.foto < 1) requestAnimationFrame(giro); else run = false;
    }
    function vai() { if (!run && seen && pronto) { run = true; requestAnimationFrame(giro); } }
    function nome(n) { btns.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.getto === n); }); }
    function cola(n, poi) {
      if (tl) tl.kill();
      tl = gsap.timeline();
      if (s.foto > 0) tl.to(s, { foto: 0, duration: 0.55, ease: 'power2.in' }).to(s, { caldo: 0.85, duration: 0.45 }, 0.15);
      if (s.forma > 0) tl.to(s, { forma: 0, duration: 0.85, ease: 'power2.inOut' });
      else tl.to(s, { op: 1, duration: 0.7 }).to(s, { caldo: 0.85, duration: 0.5 }, 0);
      tl.add(function () { i = n; nome(n); })
        .to(s, { forma: 1, duration: 1.7, ease: 'power3.inOut' }, '+=0.35')
        .to(s, { caldo: 0, duration: 1.3, ease: 'power1.out' }, '-=0.75')
        .to(s, { foto: 1, duration: 1.5, ease: 'power1.inOut' }, '-=0.55');
      if (poi) tl.call(poi, null, '+=3.2');
      vai();
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { scelto = true; cola(+b.dataset.getto); }); });
    if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
      hero.addEventListener('pointermove', function (e) {
        var H = cv.getBoundingClientRect(), k = cv.width / H.width;
        mt = [((e.clientX - H.left) * k - P[0]) / P[2], ((H.bottom - e.clientY) * k - P[1]) / P[2]];
        var on = Math.abs(mt[0]) < 0.6 && Math.abs(mt[1]) < 0.6;
        if (on !== sopra) { if (on) m = mt.slice(); sopra = on; gsap.to(s, { tocco: on ? 1 : 0, duration: on ? 0.35 : 0.7, ease: 'power2.out', overwrite: 'auto' }); }
        if (on) vai();
      });
      hero.addEventListener('pointerleave', function () { sopra = false; gsap.to(s, { tocco: 0, duration: 0.7, overwrite: 'auto' }); });
    }
    new IntersectionObserver(function (e) { seen = e[0].isIntersecting; vai(); }).observe(hero);
    new ResizeObserver(misura).observe(hero);
    Promise.all([carica('img/pezzi.webp'), carica('img/forma.png')]).then(function (r) {
      tex(0); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, r[0]);
      var c = d.createElement('canvas'), w = c.width = r[1].naturalWidth, h = c.height = r[1].naturalHeight, x = c.getContext('2d'); x.drawImage(r[1], 0, 0);
      var px = x.getImageData(0, 0, w, h).data, f = new Float32Array(w * h);
      for (var j = 0; j < f.length; j++) f[j] = (px[j * 4] * 256 + px[j * 4 + 1]) / 65535 - 0.5;
      tex(1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, w, h, 0, gl.RED, gl.FLOAT, f);
      pronto = true; misura();
      /* Un giro dei tre getti, poi ci si ferma sul primo */
      cola(0, function () { if (!scelto) cola(1, function () { if (!scelto) cola(2, function () { if (!scelto) cola(0); }); }); });
    }).catch(function () { hero.classList.remove('viva'); });
  }
  if (hero && !reduce && window.gsap && window.IntersectionObserver) avvia();
  else if (hero) { // senza animazione i pulsanti cambiano la foto
    var f0 = hero.querySelector('[data-pezzo] img');
    hero.querySelectorAll('[data-getto]').forEach(function (b, n, all) {
      b.addEventListener('click', function () { f0.src = b.dataset.foto; f0.alt = b.textContent; all.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); });
    });
  }

  /* Come volete il getto: le scelte finiscono nella richiesta */
  var f = d.querySelector('[data-consegna]');
  if (f) {
    var scelte = Array.prototype.slice.call(f.querySelectorAll('input')), out = f.querySelector('[data-frase]'), a = f.querySelector('a');
    var say = function () {
      var x = scelte.filter(function (i) { return i.checked; }).map(function (i) { return i.value; });
      var txt = x.length ? 'Getti ' + (x.length > 1 ? x.slice(0, -1).join(', ') + ' e ' : '') + x[x.length - 1] : 'Getti grezzi, come escono dalla fonderia';
      out.textContent = txt + '.'; a.dataset.oggetto = 'Vorremmo un’offerta. ' + txt + '.';
    };
    f.addEventListener('change', say); say();
  }
})();

/* La barra prende uno sfondo appena si lascia l'apertura */
(function () {
  var n = document.querySelector('.nav'); if (!n) return;
  function f() { n.classList.toggle('giu', scrollY > 40); }
  addEventListener('scroll', f, { passive: true }); f();
})();
