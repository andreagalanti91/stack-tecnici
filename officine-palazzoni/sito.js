/* Officine Palazzoni. La pressa scende e il titolo resta coniato nell'acciaio; chi legge può coniare un testo suo.
   Il rilievo è una mappa di altezze ricavata dal testo e illuminata in WebGL2.
   Senza WebGL2, senza JavaScript o con "riduci movimento" il titolo resta testo normale. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-pressa]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav'), passa = d.querySelector('[data-passa]');
  var scuro = false;
  function su() { var y = scrollY; barra.classList.toggle('su', y > hero.offsetHeight - 70 && !scuro); barra.classList.toggle('scu', scuro); }
  addEventListener('scroll', su, { passive: true });

  /* Scelta della pressa: quali piani di lavoro contengono il pezzo */
  (function () {
    var r = d.querySelector('[data-scelta]'), l = r.querySelector('#lun'), a = r.querySelector('#lar'), p = d.querySelectorAll('.piano i'), li = r.querySelectorAll('.lista li'), b = r.querySelector('.piano b'), es = r.querySelector('[data-esito]');
    function fai() {
      var L = +l.value, A = +a.value, n = 0;
      p.forEach(function (x, i) { var W = +x.dataset.l, H = +x.dataset.h, ok = (L <= W && A <= H) || (A <= W && L <= H); x.classList.toggle('ok', ok); li[i].classList.toggle('ok', ok); n += ok; });
      r.querySelector('[data-ol]').textContent = L + ' mm'; r.querySelector('[data-oa]').textContent = A + ' mm';
      b.style.width = L / 20 + '%'; b.style.height = A / 14 + '%'; b.textContent = L > 380 && A > 120 ? 'Il vostro pezzo' : '';
      es.textContent = n === 0 ? 'Fuori misura per i nostri piani: parliamone' : n === 1 ? 'Ci sta su una pressa' : 'Ci sta su ' + n + ' presse';
    }
    l.addEventListener('input', fai); a.addEventListener('input', fai); fai();
  })();

  if (reduce || !window.gsap) { su(); return; }

  /* Dallo stampo al pezzo: la mazza scende, copre lo stampo e risale scoprendo il pezzo */
  passa.classList.add('driven');
  gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: passa, start: 'top top', end: '+=140%', pin: true, scrub: .3, anticipatePin: 1,
    onUpdate: function (s) { scuro = s.isActive && s.progress < .72; su(); }, onToggle: function (s) { scuro = s.isActive && s.progress < .72; su(); } } })
    .to({}, { duration: .22 })
    .fromTo(passa.querySelector('.mazza'), { yPercent: -104, y: 0 }, { yPercent: 0, duration: .26, ease: 'power2.in' })
    .set(passa.querySelector('.prima'), { autoAlpha: 0 })
    .to(passa.querySelector('.mazza'), { yPercent: -104, duration: .34, ease: 'power1.inOut' }, '+=.04')
    .fromTo(passa.querySelector('.dopo img'), { scale: 1.12 }, { scale: 1, duration: .34 }, '<')
    .to({}, { duration: .2 });

  var gl = window.Tre && tela.getContext('webgl2', { antialias: false });
  if (!gl) { su(); return; }
  var VS = 'in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = `uniform vec2 R;uniform sampler2D A;uniform float K,T,Q;uniform vec2 M;out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float al(vec2 u){return texture(A,u).r;}
float luce(vec3 r){                      /* capannone: due file di lampade lunghe e un cielo chiaro */
  float s=.47+.34*smoothstep(-.5,.9,r.y);
  s+=.62*smoothstep(.16,.02,abs(r.y-.34+r.x*.18-M.y*.22))*smoothstep(1.3,.2,abs(r.x-M.x*.5));
  s+=.40*smoothstep(.10,.01,abs(r.y+.30+r.x*.10-M.y*.18));
  s+=.35*smoothstep(.25,.0,abs(r.x-.72-M.x*.3))*smoothstep(-.6,.4,r.y);
  return s;}
void main(){
  vec2 u=gl_FragCoord.xy/R,g=gl_FragCoord.xy/R.y;float asp=R.x/R.y;vec2 e=vec2(1.6/(1024.*asp/ max(asp,.001)),0.);
  vec2 px=1.5/vec2(textureSize(A,0));
  float a=al(u),dx=al(u+vec2(px.x,0.))-al(u-vec2(px.x,0.)),dy=al(u+vec2(0.,px.y))-al(u-vec2(0.,px.y));
  float sp=n(vec2(g.x*3.,g.y*520.))*.55+n(vec2(g.x*9.,g.y*1100.))*.45;                             /* spazzolatura orizzontale */
  float on=n(g*1.7+3.)-.5;
  vec3 N=normalize(vec3(-dx*K*Q+(on)*.10,-dy*K*Q+(sp-.5)*.075+(n(g*vec2(2.3,1.1)+9.)-.5)*.16,1.));
  vec3 V=normalize(vec3((u.x-.5)*asp*.55,(u.y-.5)*.55,-1.6));
  float s=0.;for(int i=-2;i<=2;i++){vec3 q=normalize(N+vec3(0.,float(i)*.035,0.));s+=luce(reflect(V,q)*vec3(1.,1.,1.));}s/=5.;
  vec3 L=normalize(vec3(-.35+M.x*.5,.75+M.y*.2,.62));float df=max(dot(N,L),0.);
  float top=smoothstep(.72,.98,a)*K,om=0.;                                                           /* faccia lucidata e ombra del rilievo */
  for(int i=1;i<=5;i++)om=max(om,al(u+normalize(vec2(-L.x,L.y))*vec2(1./asp,1.)*float(i)*Q*.11/float(textureSize(A,0).y))-a);
  float c=s*.80+df*.24;c=mix(c,c*.72+.42,top);c*=1.-.42*K*clamp(om,0.,1.);c*=.965+.07*sp;c*=1.-.16*K*smoothstep(.02,.35,a)*(1.-smoothstep(.55,1.,a));
  c*=1.-.22*smoothstep(.55,1.25,length((u-.5)*vec2(1.1,1.25)));
  vec3 col=c*vec3(.955,.985,1.02);col=col/(1.+max(col-.86,0.)*.7);
  o=vec4(clamp(col,0.,1.),1.);}`;
  var G; try { G = Tre.prog(gl, VS, FS); } catch (e) { su(); return; }
  var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.useProgram(G.p);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });

  /* Dal testo alla mappa di altezze: due sfocature sommate fanno lo smusso e la spalla */
  var foglio = d.createElement('canvas'), ctx = foglio.getContext('2d', { willReadFrequently: true });
  function media(v, w, h, r) {
    var o = new Float32Array(v.length), k = 1 / (2 * r + 1), x, y, i, s;
    for (y = 0; y < h; y++) { i = y * w; s = 0; for (x = -r; x <= r; x++) s += v[i + Math.min(w - 1, Math.max(0, x))]; for (x = 0; x < w; x++) { o[i + x] = s * k; s += v[i + Math.min(w - 1, x + r + 1)] - v[i + Math.max(0, x - r)]; } }
    for (x = 0; x < w; x++) { s = 0; for (y = -r; y <= r; y++) s += o[x + w * Math.min(h - 1, Math.max(0, y))]; for (y = 0; y < h; y++) { v[x + y * w] = s * k; s += o[x + w * Math.min(h - 1, y + r + 1)] - o[x + w * Math.max(0, y - r)]; } }
    return v;
  }
  var righe = innerWidth < 700 ? ['Diamo', 'forma alla', 'lamiera'] : ['Diamo forma', 'alla lamiera'], Qs = 1;
  function conia() {
    var w = Math.min(1400, Math.round(tela.clientWidth * (innerWidth < 800 ? 1.6 : 1))), k = w / tela.clientWidth, h = Math.round(tela.clientHeight * k);
    foglio.width = w; foglio.height = h; var gut = parseFloat(getComputedStyle(hero.querySelector('.banco')).left) * k;
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, w, h); ctx.fillStyle = '#fff';
    var f = 100; ctx.font = '800 100px "Rethink Sans",Arial'; if ('letterSpacing' in ctx) ctx.letterSpacing = '-3px';
    var m = Math.max.apply(null, righe.map(function (r) { return ctx.measureText(r).width; }));
    f = Math.min(100 * (w - 2 * gut) / m, h * (righe.length > 2 ? .2 : righe.length > 1 ? .30 : .40)); if ('letterSpacing' in ctx) ctx.letterSpacing = -f * .03 + 'px';
    ctx.font = '800 ' + f + 'px "Rethink Sans",Arial'; var passo = f * .93, y0 = h * (innerWidth < 700 ? .42 : .46) - passo * righe.length / 2 + f * .76;
    righe.forEach(function (r, i) { ctx.fillText(r, gut - f * .03, y0 + i * passo); });
    var q = ctx.getImageData(0, 0, w, h).data, v = new Float32Array(w * h), i, x, y;
    for (y = 0; y < h; y++) for (x = 0; x < w; x++) v[(h - 1 - y) * w + x] = q[(y * w + x) * 4] / 255;
    var s = Math.max(1, Math.round(f * .010)), a = media(media(v.slice(), w, h, s), w, h, s), c = media(media(v, w, h, s * 4), w, h, s * 3);
    for (i = 0; i < a.length; i++) a[i] = a[i] * .62 + c[i] * .38;
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 4); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, w, h, 0, gl.RED, gl.FLOAT, a); Qs = Math.max(2.2, f * .022);
  }
  var st = { k: 0, scossa: 0 }, mazza = hero.querySelector('.mazza'), vivo = true, m = [0, 0], mt = [0, 0], tl;
  function colpo(nuove) {
    if (tl) tl.kill();
    tl = gsap.timeline().fromTo(mazza, { y: 0, yPercent: tl ? undefined : -104 }, { yPercent: 0, duration: .42, ease: 'power3.in' })
      .add(function () { righe = nuove; conia(); st.k = 1; })
      .fromTo(hero, { y: 0 }, { keyframes: { y: [0, 9, -4, 0] }, duration: .3, ease: 'power2.out' })
      .to(mazza, { yPercent: -104, duration: .9, ease: 'power3.inOut' }, '<.12');
  }
  gsap.set(mazza, { yPercent: -104, y: 0 });
  hero.querySelector('[data-conia]').addEventListener('submit', function (e) {
    e.preventDefault(); var t = d.getElementById('conio').value.trim(); if (!t) { d.getElementById('conio').focus(); return; }
    d.activeElement.blur(); var p = t.split(/\s+/), r = [t];
    if (t.length > 9 && p.length > 1) { var i = 1, best = 1, diff = 1e9; for (; i < p.length; i++) { var g = Math.abs(p.slice(0, i).join(' ').length - p.slice(i).join(' ').length); if (g < diff) { diff = g; best = i; } } r = [p.slice(0, best).join(' '), p.slice(best).join(' ')]; }
    colpo(r);
  });
  function avvia() {
    conia(); hero.classList.add('vivo'); colpo(righe);
    var w0 = innerWidth; addEventListener('resize', function () { if (innerWidth !== w0) { w0 = innerWidth; conia(); } });
    addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2]; });
    gsap.ticker.add(function (t) {
      if (!vivo) return;
      if (!matchMedia('(hover:hover)').matches) mt = [Math.sin(t * .5) * .8, Math.cos(t * .37) * .7];
      m[0] += (mt[0] - m[0]) * .06; m[1] += (mt[1] - m[1]) * .06;
      Tre.misura(tela, 1.5); gl.viewport(0, 0, tela.width, tela.height);
      gl.uniform2f(G.u.R, tela.width, tela.height); gl.uniform1f(G.u.K, st.k); gl.uniform1f(G.u.Q, Qs); gl.uniform2f(G.u.M, m[0], m[1]); gl.uniform1f(G.u.T, t);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    });
    new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  }
  var pronto = d.fonts && d.fonts.load ? d.fonts.load('800 100px "Rethink Sans"') : Promise.resolve();
  pronto.then(avvia, avvia); su();
})();
