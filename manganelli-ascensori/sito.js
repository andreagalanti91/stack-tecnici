/* Manganelli Ascensori. Un ascensore in tre dimensioni: scorrendo, o premendo i tasti, la cabina va al piano
   e la sua luce accende la parete. Senza WebGL2, senza JavaScript o con "riduci movimento" i piani si leggono in fila. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-corsa]'), tela = d.querySelector('canvas'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 80); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Le colonne di foto si muovono in versi opposti, come cabina e contrappeso */
  if (!reduce && window.gsap) $('[data-colonna]').forEach(function (c, i) {
    var v = i % 2 ? 1 : -1; gsap.fromTo(c, { yPercent: 7 * v }, { yPercent: -7 * v, ease: 'none', scrollTrigger: { trigger: c.parentNode, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true, alpha: false });
  if (!gl) return;
  var T = Tre, H = 1.55, G;
  var VS = 'in vec3 a,n,u;uniform mat4 V;uniform vec3 O;out vec3 P,N,U;void main(){vec3 w=a+O;P=w;N=n;U=u;gl_Position=V*vec4(w,1.);}';
  var FS = `in vec3 P,N,U;uniform vec3 E;uniform float Y,K,A;uniform sampler2D C;out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){
  vec3 n=normalize(N),I=normalize(E-P);if(dot(n,I)<0.)n=-n; float m=U.x;
  vec3 L=vec3(0.,Y+1.02,.0),l=L-P;float q=dot(l,l),nl=max(dot(n,normalize(l)),0.);
  vec3 cald=vec3(1.,.66,.27),notte=mix(vec3(.022,.095,.105),vec3(.075,.235,.25),clamp(P.y*.07+.55,0.,1.));
  float al=1.; vec3 c;
  if(m<.5){                                                       /* parete e solai */
    float g=.86+.22*(v(P.xy*3.)*.5+v(P.xy*22.)*.5); vec3 base=vec3(.78,.70,.62)*g;
    c=notte*g*(.80+.25*n.y)*1.15+base*cald*nl*2.1/(.42+q*1.05);
    float pi=floor(P.y/${H.toFixed(2)}+.0);
    if(U.y>.5&&pi>=0.&&pi<4.){vec2 t=vec2((P.x-.95)/1.30,(P.y-pi*${H.toFixed(2)}-.14)/1.30);if(t.x>0.&&t.x<1.&&t.y>0.&&t.y<1.){float z=texture(C,vec2((t.x+pi)/4.,1.-t.y)).r;c=mix(c,notte*1.6+vec3(1.,.97,.92)*(.10+cald*nl*4.2/(.45+q*.95)),z*.92);}}
  } else if(m<1.5){                                               /* telaio verniciato */
    vec3 R=reflect(-I,n); c=vec3(.05,.085,.09)*(1.+.7*n.y)+vec3(.24,.36,.37)*smoothstep(.2,.9,R.y+R.x*.4)*.5+vec3(.5,.52,.5)*cald*nl*.8/(.25+q*2.2);
  } else if(m<2.5){                                               /* acciaio della cabina */
    vec3 R=reflect(-I,n);float s=v(vec2(P.x*160.+P.z*160.,(P.y-Y)*2.))-.5;
    c=vec3(.94,.84,.68)*(.62+.6*nl)+vec3(1.,.9,.7)*.25*smoothstep(-.3,.8,R.y+s*.2)+s*.02; c*=mix(.62,1.15,smoothstep(0.,1.1,P.y-Y));
  } else if(m<3.5){ c=vec3(1.,.93,.78)*1.25; }                    /* luce del soffitto */
  else if(m<4.5){ c=P.y<-.1?notte*.9+vec3(.5,.42,.34)*cald*nl*1.2/(.4+q):vec3(.62,.44,.28)*(1.+.5*v(P.xz*vec2(4.,30.)))*(.6+nl); }
  else { vec3 R=reflect(-I,n);float f=.05+.75*pow(1.-abs(dot(n,I)),4.);          /* vetri */
    float b=smoothstep(.10,.05,abs(R.x*.7+R.y*.55-.25))*.7+smoothstep(.05,.02,abs(R.x*.7+R.y*.55-.44))*.45;
    c=vec3(.40,.66,.68)*f+vec3(.55,.75,.78)*b*.26; al=clamp(f*.7+b*.22+.055,0.,.8); }
  float neb=smoothstep(3.2,8.5,length(P-vec3(0.,Y+.7,0.))); c=mix(c,vec3(.027,.115,.125),neb*step(m,.5)*.85);
  if(A>0.)c=c*al; c=pow(clamp(c,0.,1.),vec3(.88)); o=vec4(c*K,A>0.?al*K:1.);
  if(A<=0.)o=vec4(mix(vec3(.027,.115,.125),c,K),1.);}`;
  try { G = T.prog(gl, VS, FS); } catch (e) { return; }
  function box(f, x0, x1, y0, y1, z0, z1, m, u) {
    var k = [m, u || 0, 0], p = function (x, y, z) { return [x ? x1 : x0, y ? y1 : y0, z ? z1 : z0]; };
    f.quad(p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1), [0, 0, 1], k); f.quad(p(0, 0, 0), p(1, 0, 0), p(1, 1, 0), p(0, 1, 0), [0, 0, -1], k);
    f.quad(p(0, 1, 0), p(1, 1, 0), p(1, 1, 1), p(0, 1, 1), [0, 1, 0], k); f.quad(p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1), [0, -1, 0], k);
    f.quad(p(1, 0, 0), p(1, 1, 0), p(1, 1, 1), p(1, 0, 1), [1, 0, 0], k); f.quad(p(0, 0, 0), p(0, 1, 0), p(0, 1, 1), p(0, 0, 1), [-1, 0, 0], k);
  }
  var B = .56, D = .56, sz = -.62, top = H * 4 + .55, i, j, F = new T.Forma();
  F.quad([-14, -3, sz], [14, -3, sz], [14, 14, sz], [-14, 14, sz], [0, 0, 1], [0, 1, 0]);
  for (i = 0; i <= 4; i++) { box(F, -14, -B - .02, i * H - .13, i * H - .02, sz, sz + .34, 0); box(F, B + .02, 14, i * H - .13, i * H - .02, sz, sz + .34, 0); }
  box(F, -14, 14, -3, -.13, sz, 4, 0);
  [[-B, -D], [B, -D], [-B, D], [B, D]].forEach(function (p) { box(F, p[0] - .028, p[0] + .028, -.1, top, p[1] - .028, p[1] + .028, 1); });
  for (i = 0; i <= 4; i++) [0, .62].forEach(function (z) {
    var y = i * H - .05 + z * H; if (y > top) return; var s = z ? .016 : .036;
    box(F, -B, B, y - s, y + s, D - s * .6, D + s * .6, 1); box(F, -B, B, y - s, y + s, -D - s * .6, -D + s * .6, 1); box(F, -B - s * .6, -B + s * .6, y - s, y + s, -D, D, 1); box(F, B - s * .6, B + s * .6, y - s, y + s, -D, D, 1);
  });
  box(F, -B - .05, B + .05, top, top + .05, -D - .05, D + .05, 1);
  [-.34, .34].forEach(function (x) { box(F, x - .012, x + .012, -.1, top, -D + .05, -D + .09, 1); });
  var fisso = F.carica(gl);
  var c = .46, C = new T.Forma();
  box(C, -c, c, 0, .035, -c + .06, c, 4); box(C, -c, c, 1.16, 1.2, -c + .06, c, 2); box(C, -c, c, .035, 1.16, -c + .06, -c + .075, 2);
  box(C, -c + .1, c - .1, 1.150, 1.158, -c + .16, c - .12, 3); box(C, -c + .04, c - .04, .50, .525, -c + .10, -c + .125, 1);
  [[-c, c], [c, c], [-c, -c + .07], [c, -c + .07]].forEach(function (p) { box(C, p[0] - .018, p[0] + .018, 0, 1.2, p[1] - .018, p[1] + .018, 2); });
  box(C, .30, .37, .42, .80, -c + .078, -c + .095, 1); [0, 1, 2, 3].forEach(function (k) { box(C, .322, .348, .49 + k * .065, .515 + k * .065, -c + .095, -c + .10, 3); });
  var cab = C.carica(gl);
  var W = new T.Forma(); [-.10, 0, .10].forEach(function (x) { W.tubo(function (t) { return [x, 1.2 + t * 9, 0]; }, .006, 1, 6, 1); }); var funi = W.carica(gl);
  var X = new T.Forma(); box(X, -.26, .26, 0, .8, -D + .10, -D + .17, 1); var contra = X.carica(gl);
  var Z = new T.Forma(); [[[-B, 0, D], [B, 0, D], [0, 0, 1]], [[-B, 0, -D], [-B, 0, D], [-1, 0, 0]], [[B, 0, -D], [B, 0, D], [1, 0, 0]]].forEach(function (q) { Z.quad(q[0], q[1], [q[1][0], top, q[1][2]], [q[0][0], top, q[0][2]], q[2], [5, 0, 0]); });
  var vetri = Z.carica(gl);
  var P = new T.Forma(); P.quad([0, .04, c + .012], [.44, .04, c + .012], [.44, 1.16, c + .012], [0, 1.16, c + .012], [0, 0, 1], [5, 0, 0]); box(P, 0, .02, .03, 1.17, c, c + .02, 5); var anta = P.carica(gl);

  /* I numeri dei piani, dipinti sulla parete */
  var tex = gl.createTexture();
  function numeri() {
    var k = d.createElement('canvas'), x = k.getContext('2d'); k.width = 2048; k.height = 512; x.fillStyle = '#fff'; x.font = '600 560px "Hanken Grotesk",sans-serif'; x.textAlign = 'center'; x.textBaseline = 'alphabetic';
    for (var i = 0; i < 4; i++) x.fillText(i, 256 + i * 512, 460);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, k); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  }
  numeri(); if (d.fonts) d.fonts.load('600 100px "Hanken Grotesk"').then(numeri);

  var s = { y: 3, on: 0, mx: 0, my: 0 }, vivo = true, porte = 0;
  gl.enable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  function dis(o, x, y, z, v) { gl.uniform3f(G.u.O, x, y, z); gl.bindVertexArray(o.o); gl.drawArrays(gl.TRIANGLES, 0, o.n); }
  function disegna(t) {
    if (!vivo) return; T.misura(tela, 1.75); var w = tela.width, h = tela.height, asp = w / h, st = asp < .95, y = s.y * H;
    var vicino = Math.abs(s.y - Math.round(s.y)) < .06 ? 1 : 0; porte += (vicino - porte) * .09;
    var R = st ? 5.4 : Math.max(4.5, 6.6 / asp), a = .46 + s.mx * .22, e = [R * Math.sin(-a), y + .92 + s.my * .35, R * Math.cos(a)];
    var m = T.mul(T.lente(.60, asp, st ? .10 : .30, st ? -.30 : 0), T.guarda(e, [st ? .1 : .12, y + .62, 0], [0, 1, 0]));
    gl.viewport(0, 0, w, h); gl.clearColor(.0486, .149, .1605, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.disable(gl.BLEND);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.V, false, m); gl.uniform3fv(G.u.E, e); gl.uniform1f(G.u.Y, y); gl.uniform1f(G.u.K, s.on); gl.uniform1i(G.u.C, 0); gl.uniform1f(G.u.A, 0);
    dis(fisso, 0, 0, 0); dis(cab, 0, y, 0); dis(funi, 0, y, 0); dis(contra, 0, (3 - s.y) * H + .3, 0);
    gl.enable(gl.BLEND); gl.depthMask(false); gl.uniform1f(G.u.A, 1); dis(anta, -.44 - porte * .36, y, 0); dis(anta, porte * .36, y, 0); dis(vetri, 0, 0, 0); gl.depthMask(true);
  }

  hero.classList.add('vivo'); ScrollTrigger.refresh();
  var piani = $('[data-piano]', hero), tasti = $('[data-tasto]', hero), ora = -1;
  function arriva(n) {
    if (n === ora) return; ora = n;
    piani.forEach(function (p) { var on = +p.dataset.piano === n; p.inert = !on; gsap.to(p, { autoAlpha: on ? 1 : 0, y: on ? 0 : (+p.dataset.piano > n ? -40 : 40), duration: on ? .55 : .22, delay: on ? .12 : 0, ease: 'power3.out', overwrite: true }); });
    tasti.forEach(function (b) { b.setAttribute('aria-current', +b.dataset.tasto === n ? 'true' : 'false'); });
  }
  gsap.set(piani, { autoAlpha: 0, y: 40 }); arriva(3);
  /* La cabina si ferma un momento a ogni piano */
  function corsa(p) { var x = p * 3, k = Math.floor(x), f = Math.min(1, Math.max(0, (x - k - .22) / .56)); return 3 - (k + f * f * (3 - 2 * f)); }
  var dest = { y: 3 };
  ScrollTrigger.create({ trigger: hero, start: 'top top', end: 'bottom bottom', onUpdate: function (x) { dest.y = corsa(Math.min(.9999, x.progress)); arriva(Math.round(dest.y)); } });
  tasti.forEach(function (b) { b.addEventListener('click', function () {
    var n = 3 - b.dataset.tasto, y = hero.offsetTop + (hero.offsetHeight - innerHeight) * Math.min(.995, n / 3); var o = { y: scrollY };
    gsap.to(o, { y: y, duration: Math.min(2.4, .9 + Math.abs(y - scrollY) / innerHeight * .5), ease: 'power2.inOut', onUpdate: function () { scrollTo(0, o.y); } });
  }); });
  gsap.to(s, { on: 1, duration: 1.1, ease: 'power2.out' });
  addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; } }); var mx = 0, my = 0;
  gsap.ticker.add(function (t) { s.y += (dest.y - s.y) * .12; s.mx += (mx - s.mx) * .05; s.my += (my - s.my) * .05; disegna(t); });
  new IntersectionObserver(function (x) { vivo = x[0].isIntersecting; }).observe(tela);
})();
