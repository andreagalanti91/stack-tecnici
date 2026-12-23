/* Arredomec. Una scala elicoidale in tre dimensioni: si gira, si cambiano i gradini, e scorrendo
   si sale a guardarla dall'alto fino alla foto di una scala vera costruita da loro.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta la fotografia. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-scala]'), tela = d.querySelector('canvas'), barra = d.querySelector('.nav');
  var foto = false;
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 90); barra.classList.toggle('chiara', foto || hero.classList.contains('sera')); }
  addEventListener('scroll', su, { passive: true }); su();
  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, premultipliedAlpha: true });
  if (!gl) return;

  var VS = 'in vec3 a,n,u;uniform mat4 V;out vec3 P,N,U;void main(){P=a;N=n;U=u;gl_Position=V*vec4(a,1.);}';
  var FS = `in vec3 P,N,U;uniform vec3 E;uniform float A,B,X,K,L;out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
vec3 studio(vec3 r,float g){            /* stanza chiara con due finestre alte; g: quanto è lucido */
  float y=r.y,az=atan(r.x,r.z); float s=mix(.34,.03,g);
  vec3 c=mix(vec3(.52,.50,.53),vec3(.90,.89,.92),smoothstep(-.6,.6,y));
  c=mix(c,vec3(.24,.22,.25),smoothstep(.16+s*.5,.0,abs(y+.16))*mix(.25,.62,g));
  c*=mix(.70,1.,.5+.5*sin(az*2.+.6));
  float f=smoothstep(.34+s,.30-s*.5,abs(az+.75))+.8*smoothstep(.20+s,.17-s*.5,abs(az-1.75))+.5*smoothstep(.16+s,.12-s*.5,abs(az+2.6));
  c+=vec3(1.,.985,.96)*f*smoothstep(-.35,.1,y)*smoothstep(1.,.7,y)*mix(.42,.9,g);
  return c;}
vec4 gradino(float k,vec3 n,vec3 I,vec3 R){
  float an=atan(P.x,P.z),ra=length(P.xz),bordo=step(abs(n.y),.5);
  vec3 lu=mix(vec3(.62,.6,.63),vec3(1.06,1.05,1.04),.5+.5*n.y);
  if(k<.5){ float fr=.06+.7*pow(1.-abs(dot(n,I)),4.);                    /* cristallo extra chiaro satinato */
    vec3 c=mix(vec3(.80,.89,.88),vec3(.33,.60,.56),bordo)*lu*.82+studio(R,.8)*fr; return vec4(c,mix(.66,.93,bordo)); }
  if(k<1.5){ vec2 q=vec2(ra*2.2,an*ra*26.); float w=v(q+v(q*.35)*3.)*.6+v(q*vec2(3.,2.6))*.4;   /* rovere */
    vec3 c=mix(vec3(.50,.33,.19),vec3(.80,.61,.41),w)*lu; return vec4(c+studio(R,.0)*.05,1.); }
  if(k<2.5){ float w=v(P.xz*7.)*.5+v(P.xz*31.)*.5; vec3 c=vec3(.075,.072,.08)*(.7+.7*w); return vec4(c+studio(R,.45)*(.10+.28*pow(1.-abs(dot(n,I)),3.)),1.); }
  float st=smoothstep(.055,.02,abs(U.y-.5))*smoothstep(.0,.05,U.z-.16)*smoothstep(.0,.05,.88-U.z)*step(.5,n.y);
  return vec4(vec3(1.,.085,.02)*mix(.72,1.25,.5+.5*n.y)*(1.-bordo*.45)+vec3(1.,.55,.38)*st*1.4,1.);}
void main(){
  vec3 n=normalize(N),I=normalize(E-P); if(dot(n,I)<0.)n=-n;
  vec3 R=reflect(-I,n); float m=U.x; vec4 c;
  if(m<.5){ c=mix(gradino(A,n,I,R),gradino(B,n,I,R),smoothstep(-.1,.1,X*3.4-.15-P.y)); }
  else if(m<3.5){
    float g=m<1.5?.18:(m<2.5?.86:.3);
    float riga=v(vec2(P.y*190.+U.y*3.,U.y*6.))-.5; vec3 q=n; if(m<1.5||m>2.5){q=normalize(n+vec3(0.,riga*.10,0.));R=reflect(-I,q);}
    vec3 k=studio(R,g)*(m<1.5?vec3(.80,.79,.81):vec3(.93,.92,.94)); k+=riga*.03*(1.-g);
    k*=mix(.8,1.,smoothstep(-.1,1.,P.y)); c=vec4(k,1.); }
  else c=vec4(0.);
  c.rgb=mix(c.rgb,c.rgb*vec3(.20,.16,.18),L*step(.5,m)+0.);
  float s=.0; if(m>.5){float an=atan(P.x,P.z),y=P.y; s=.5+.5*sin(y*35.7); vec3 giu=vec3(1.,.09,.03); c.rgb+=giu*L*(.20+.30*s)*(m<1.5?1.:.8)*(.6+.5*max(-n.y,0.)+.4*step(length(P.xz),.99));}
  c.rgb=clamp(c.rgb,0.,1.); c.rgb*=c.a; o=c*K;}`;
  var FO = 'in vec3 P,N,U;uniform float K,L;out vec4 o;void main(){float r=length(P.xz);float s=.42*smoothstep(1.75,.15,r)*(1.-L*.4);vec3 c=mix(vec3(.10,.08,.11),vec3(0.),L);float g=L*.55*smoothstep(2.3,.3,r);o=vec4(c*s+vec3(1.,.09,.03)*g*.5,max(s,g*.5))*K;}';

  var T = Tre, G, S; try { G = T.prog(gl, VS, FS); S = T.prog(gl, VS, FO); } catch (e) { return; }
  /* La scala: 17 gradini, un giro e un quarto, alzata di 17,6 cm */
  var NG = 17, ALZ = .176, TOT = NG * ALZ, GIRO = Math.PI * 2 * 1.22, RE = 1, a0 = -.9;
  function el(r, dy) { return function (t) { var a = a0 + GIRO * t; return [r * Math.sin(a), TOT * t + dy, r * Math.cos(a)]; }; }
  var ferro = new T.Forma(), i, j;
  function fascia(r, h, sp, dy) {
    var n = 150, m = 1;
    for (var i = 0; i < n; i++) {
      var t0 = i / n, t1 = (i + 1) / n, q = [t0, t1].map(function (t) { var a = a0 + GIRO * t, s = Math.sin(a), c = Math.cos(a), y = TOT * t + dy; return { e: [s, 0, c], i: [-s, 0, -c], A: [(r + sp) * s, y, (r + sp) * c], B: [(r + sp) * s, y + h, (r + sp) * c], C: [r * s, y + h, r * c], D: [r * s, y, r * c], t: t }; });
      var p = q[0], w = q[1], u0 = [m, t0, 0], u1 = [m, t1, 0];
      ferro.quad(p.A, w.A, w.B, p.B, [p.e, w.e, w.e, p.e], [u0, u1, u1, u0]); ferro.quad(p.D, w.D, w.C, p.C, [p.i, w.i, w.i, p.i], [u0, u1, u1, u0]);
      ferro.quad(p.B, w.B, w.C, p.C, [0, 1, 0], [u0, u1, u1, u0]); ferro.quad(p.A, w.A, w.D, p.D, [0, -1, 0], [u0, u1, u1, u0]);
    }
  }
  fascia(RE, .27, .014, -.12); fascia(.2, .20, .012, -.10);
  ferro.tubo(el(RE + .02, 1.06), .024, 190, 12, 2);
  [.34, .50, .66, .82].forEach(function (y) { ferro.tubo(el(RE + .02, y), .0075, 170, 6, 2); });
  for (i = 0; i <= 9; i++) (function (t) { var p = el(RE + .02, 0)(t); ferro.tubo(function (s) { return [p[0], p[1] + .02 + s * 1.04, p[2]]; }, .014, 1, 8, 2); })(i / 9);
  var acciaio = ferro.carica(gl);
  var gr = new T.Forma(), pezzi = [];
  for (i = 0; i < NG; i++) {
    var p0 = gr.conta(), am = a0 + GIRO * (i + .5) / NG, dA = GIRO / NG * .62, y1 = ALZ * (i + 1), y0 = y1 - .042, K = 8, r0 = .214, r1 = .995;
    var pt = function (s, r, y) { var a = am - dA + 2 * dA * s; return [r * Math.sin(a), y, r * Math.cos(a)]; };
    for (j = 0; j < K; j++) {
      var s0 = j / K, s1 = (j + 1) / K, U = [[0, s0, 0], [0, s1, 0], [0, s1, 1], [0, s0, 1]];
      gr.quad(pt(s0, r0, y1), pt(s1, r0, y1), pt(s1, r1, y1), pt(s0, r1, y1), [0, 1, 0], U); gr.quad(pt(s0, r0, y0), pt(s1, r0, y0), pt(s1, r1, y0), pt(s0, r1, y0), [0, -1, 0], U);
      var e = T.nor([pt(s0, 1, 0)[0], 0, pt(s0, 1, 0)[2]]); gr.quad(pt(s0, r1, y0), pt(s1, r1, y0), pt(s1, r1, y1), pt(s0, r1, y1), e, [0, .5, 1]);
    }
    [0, 1].forEach(function (s) { var a = am - dA + 2 * dA * s, z = s ? 1 : -1; gr.quad(pt(s, r0, y0), pt(s, r1, y0), pt(s, r1, y1), pt(s, r0, y1), [Math.cos(a) * z, 0, -Math.sin(a) * z], [0, s, .5]); });
    pezzi.push({ da: p0, n: gr.conta() - p0, c: [.62 * Math.sin(am), y1, .62 * Math.cos(am)] });
  }
  var gradini = gr.carica(gl);
  var pav = new T.Forma(); pav.quad([-3, -.125, -3], [3, -.125, -3], [3, -.125, 3], [-3, -.125, 3], [0, 1, 0], [0, 0, 0]); pav = pav.carica(gl);

  var s = { su: 0, on: 0, mix: 0, luce: 0 }, giro = -2.4, vel = 0, alt = 0, vivo = true, A = 0, B = 0;
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  function M(a, b, t) { return a + (b - a) * t; }
  function disegna(t) {
    if (!vivo) return; T.misura(tela, innerWidth < 800 ? 2 : 1.75);
    var w = tela.width, hh = tela.height, asp = w / hh, st = asp < .95, u = s.su, yaw = giro + t * .07 + u * 2.6;
    var pit = M(.16 + alt, 1.42, u), R = st ? M(8.7, 9.6, u) : M(Math.max(8.3, 10.4 / asp), 7.2, u), cy = M(1.98, 2.5, u);
    var e = [R * Math.sin(yaw) * Math.cos(pit), cy + R * Math.sin(pit), R * Math.cos(yaw) * Math.cos(pit)];
    var up = u > .001 ? T.nor([-Math.sin(yaw) * Math.sin(pit), Math.cos(pit), -Math.cos(yaw) * Math.sin(pit)]) : [0, 1, 0];
    var m = T.mul(T.lente(.62, asp, st ? 0 : M(.42, .0, u), st ? M(-.30, 0, u) : 0), T.guarda(e, [0, cy, 0], up));
    gl.viewport(0, 0, w, hh); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.useProgram(S.p); gl.uniformMatrix4fv(S.u.V, false, m); gl.uniform1f(S.u.K, s.on); gl.uniform1f(S.u.L, s.luce); gl.depthMask(false); gl.bindVertexArray(pav.o); gl.drawArrays(gl.TRIANGLES, 0, pav.n); gl.depthMask(true);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.V, false, m); gl.uniform3fv(G.u.E, e); gl.uniform1f(G.u.A, A); gl.uniform1f(G.u.B, B); gl.uniform1f(G.u.X, s.mix); gl.uniform1f(G.u.K, s.on); gl.uniform1f(G.u.L, s.luce);
    gl.bindVertexArray(acciaio.o); gl.drawArrays(gl.TRIANGLES, 0, acciaio.n); gl.bindVertexArray(gradini.o);
    pezzi.slice().sort(function (p, q) { return Math.hypot(q.c[0] - e[0], q.c[1] - e[1], q.c[2] - e[2]) - Math.hypot(p.c[0] - e[0], p.c[1] - e[1], p.c[2] - e[2]); }).forEach(function (p) { gl.drawArrays(gl.TRIANGLES, p.da, p.n); });
  }

  var bot = $('[data-gradino]');
  bot.forEach(function (b, n) {
    b.addEventListener('click', function () {
      bot.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); hero.classList.toggle('sera', n === 3); su();
      if (s.mix > .5) A = B; B = n; gsap.killTweensOf(s, 'mix,luce'); s.mix = 0;
      gsap.to(s, { mix: 1, duration: 1.3, ease: 'power2.inOut', onComplete: function () { A = B; s.mix = 0; } }); gsap.to(s, { luce: n === 3 ? 1 : 0, duration: 1 });
    });
  });
  hero.classList.add('vivo'); ScrollTrigger.refresh();
  gsap.to(s, { on: 1, duration: .8, ease: 'power2.out' }); vel = .05;
  gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .5, onUpdate: function (x) { var f = x.progress > .74; if (f !== foto) { foto = f; su(); } } } })
    .to(hero.querySelector('[data-testo]'), { yPercent: -16, autoAlpha: 0, duration: .16 }, .02).to(s, { su: 1, duration: .62, ease: 'power1.inOut' }, .02)
    .to(hero.querySelector('[data-comandi]'), { autoAlpha: 0, duration: .06 }, .48)
    .fromTo(hero.querySelector('[data-vera]'), { clipPath: 'circle(0% at 50% 50%)' }, { clipPath: 'circle(75% at 50% 50%)', duration: .28, ease: 'power1.in' }, .56)
    .fromTo(hero.querySelector('[data-vera] img'), { scale: 1.35, rotation: 14 }, { scale: 1, rotation: 0, duration: .40, ease: 'power1.out' }, .56)
    .fromTo(hero.querySelector('[data-vera] p'), { autoAlpha: 0 }, { autoAlpha: 1, duration: .08 }, .84).to({}, { duration: .06 });
  var presa = null;
  tela.addEventListener('pointerdown', function (e) { presa = { x: e.clientX, y: e.clientY, g: giro, a: alt }; vel = 0; tela.setPointerCapture(e.pointerId); });
  tela.addEventListener('pointermove', function (e) { if (!presa) return; var n = presa.g - (e.clientX - presa.x) * .008; vel = n - giro; giro = n; if (e.pointerType === 'mouse') alt = Math.max(-.12, Math.min(.7, presa.a + (e.clientY - presa.y) * .004)); });
  ['pointerup', 'pointercancel'].forEach(function (k) { tela.addEventListener(k, function () { presa = null; }); });
  gsap.ticker.add(function (t) { if (!presa) { giro += vel; vel *= .95; if (Math.abs(vel) < .0002) vel = 0; } disegna(t); });
  new IntersectionObserver(function (x) { vivo = x[0].isIntersecting; }).observe(tela);
})();
