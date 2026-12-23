/* Medea. Una botte di rovere con i dodici mesi marchiati a fuoco sulle doghe: si fa rotolare e si ferma sul mese scelto.
   Senza WebGL2 o con "riduci movimento" restano i testi dei mesi, con gli stessi pulsanti, sopra una foto. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-botte]'), tela = hero.querySelector('canvas'), barra = d.querySelector('.nav'), art = [].slice.call(hero.querySelectorAll('[data-mese]')), MESI = art.map(function (a) { return a.dataset.mese; });
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Famiglie di prodotti: una aperta alla volta */
  (function () {
    var b = [].slice.call(d.querySelectorAll('[data-banda] button')), mouse = matchMedia('(hover:hover) and (pointer:fine)').matches;
    function apri(x) { b.forEach(function (y) { y.setAttribute('aria-pressed', y === x); }); }
    b.forEach(function (x) { x.addEventListener('click', function () { apri(x); }); if (mouse) x.addEventListener('pointerenter', function () { apri(x); }); });
  })();

  var oggi = new Date().getMonth(), meta = oggi, giro = oggi - 5, visto = -1;                     /* giro: mesi, con la virgola */
  function mostra() { var k = ((Math.round(giro) % 12) + 12) % 12; if (k === visto) return; visto = k; art.forEach(function (a, i) { a.classList.toggle('on', i === k); }); }
  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: true });
  hero.querySelectorAll('[data-gira]').forEach(function (b) { b.addEventListener('click', function () { meta = Math.round(meta) + +b.dataset.gira; if (!gl) { giro = meta; mostra(); } }); });
  function piatto() { gl = null; hero.classList.add('piatto'); giro = meta; mostra(); }
  if (!gl) { piatto(); return; }

  var VS = `in vec3 a;uniform mat4 M;uniform float A;out vec2 v;out vec3 w;out vec3 q;
void main(){v=a.xy;float x=a.x/2.1,r=1.-.19*x*x,g=a.y+A;                                        /* pancia della botte */
  if(a.z>.5)r=(1.-.19)*(a.z-1.);
  vec3 p=vec3(a.x*(a.z>.5?.955:1.),r*sin(g),r*cos(g));vec3 n=a.z>.5?vec3(sign(a.x),0.,0.):normalize(vec3(.19*2.*x/2.1,sin(g),cos(g)));w=p;q=n;gl_Position=M*vec4(p,1.);}`;
  var FS = `in vec2 v;in vec3 w;in vec3 q;uniform sampler2D S;uniform vec3 O;uniform vec2 L2;out vec4 o;
const float PI=3.14159265;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float f3(vec2 p){return n(p)*.55+n(p*2.1+3.)*.3+n(p*4.3+7.)*.15;}
void main(){
  float a=v.y/(2.*PI)*36.+.5,id=mod(floor(a),36.),c=fract(a)-.5,x=v.x,ax=abs(x);vec3 N=normalize(q);
  /* doghe: leggera sfaccettatura, fuga scura, venatura lungo l'asse */
  float sw=h(vec2(id,4.));vec2 g=vec2(x*1.1+id*17.,(c+id*3.)*7.);float on=f3(g*vec2(.9,1.)+f3(g*.7)*1.6);
  float ven=smoothstep(.35,.75,fract(on*5.+c*2.4+sw*3.));float por=n(vec2(x*16.+id*9.,c*170.));
  vec3 le=mix(vec3(.80,.585,.355),vec3(.62,.405,.215),sw*.75);le=mix(le,le*vec3(.70,.60,.50),ven*.46);le*=.90+.20*por;le*=.86+.24*f3(vec2(x*2.+id,id*3.1));
  float fu=smoothstep(.485,.462,abs(c));le*=mix(.13,1.,fu);
  vec3 T=vec3(0.,cos(atan(q.y,q.z)),-sin(atan(q.y,q.z)));N=normalize(N+T*(c*.16)+vec3((por-.5)*.05,0.,0.));
  /* marchio a fuoco */
  float m=0.;vec2 uv=vec2(x/2.6+.5,fract(v.y/(2.*PI)+1./24.));if(ax<1.29)m=texture(S,uv).r;
  float br=smoothstep(.42,.60,m+(n(vec2(x*60.,c*60.))-.5)*.16),al=smoothstep(.05,.5,m);
  le=mix(le,le*vec3(.62,.44,.32),al*.8);le=mix(le,vec3(.062,.034,.022)*(.7+.6*por),br*.95);
  vec3 F0=vec3(.045)*(1.-.85*br);
  /* cerchi in ferro zincato */
  float ce=max(max(step(1.86,ax)*step(ax,2.075),step(1.545,ax)*step(ax,1.70)),step(1.325,ax)*step(ax,1.44));
  float bo=min(min(abs(ax-1.86),abs(ax-2.075)),min(min(abs(ax-1.545),abs(ax-1.70)),min(abs(ax-1.325),abs(ax-1.44))));
  if(ce>.5){float r=n(vec2(x*9.,v.y*26.)),gr=n(vec2(x*240.,v.y*3.));le=vec3(.30,.29,.295)*(.72+.45*r)*(.9+.2*gr);F0=vec3(.62,.61,.62);N=normalize(q+vec3((gr-.5)*.10,0.,0.));le*=smoothstep(0.,.012,bo)*.5+.5;}
  else le*=.55+.45*smoothstep(0.,.05,bo);
  if(abs(q.x)>.9){le=vec3(.42,.27,.14)*(.7+.5*n(vec2(w.z*40.,w.y*5.)));F0=vec3(.04);N=q;}
  vec3 V=normalize(O-w),L=normalize(vec3(-.42+L2.x*.5,.95,.62)),H=normalize(L+V),R=reflect(-V,N);
  float df=max(dot(N,L),0.),am=.5+.5*N.y;
  vec3 k=le*le*(vec3(1.,.95,.88)*df*2.0+mix(vec3(.10,.012,.035),vec3(.42,.36,.38),am));
  float fr=pow(1.-max(dot(N,V),0.),4.);float sp=smoothstep(.38,.62,R.y)*smoothstep(1.,.80,R.y);
  k+=F0*(sp*2.2+.16+.5*pow(max(dot(N,H),0.),40.))+vec3(.95,.30,.42)*fr*.10*step(ce,.5);
  k*=mix(.42,1.,smoothstep(-.55,.35,w.y));
  k=k/(1.+k*.35)*1.18;o=vec4(sqrt(clamp(k,0.,1.)),1.);}`;
  var P; try { P = Tre.prog(gl, VS, FS); } catch (e) { piatto(); return; }

  var NX = 60, NG = 180, v = [], ix = [], i, j;
  for (i = 0; i <= NX; i++) for (j = 0; j <= NG; j++) v.push((i / NX * 2 - 1) * 2.1, j / NG * Math.PI * 2, 0);
  for (i = 0; i < NX; i++) for (j = 0; j < NG; j++) { var p = i * (NG + 1) + j, q = p + NG + 1; ix.push(p, q, p + 1, p + 1, q, q + 1); }
  [-2.1, 2.1].forEach(function (x) { var b = v.length / 3; for (var r = 0; r < 2; r++) for (j = 0; j <= NG; j++) v.push(x, j / NG * Math.PI * 2, 1.0001 + r); for (j = 0; j < NG; j++) { var p = b + j, q = p + NG + 1; ix.push(p, q, p + 1, p + 1, q, q + 1); } });
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(ix), gl.STATIC_DRAW);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  function marchio() {
    var c = d.createElement('canvas'), x = c.getContext('2d'); c.width = c.height = 2048; x.fillStyle = '#000'; x.fillRect(0, 0, 2048, 2048); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'alphabetic';
    /* una riga per mese; in larghezza 2.6 raggi, in altezza un dodicesimo di giro: il testo si stringe di conseguenza */
    var ky = (2048 / 12) / (Math.PI / 6), kx = 2048 / 2.6;
    for (var i = 0; i < 12; i++) { x.save(); x.translate(1024, 2048 / 12 * (i + .5)); x.scale(kx / 100, ky / 100); x.font = '700 47px "Radio Canada Big",Arial'; if ('letterSpacing' in x) x.letterSpacing = '-1.6px'; var w = x.measureText(MESI[(12 - i) % 12]).width; x.shadowColor = '#777'; x.shadowBlur = 14; x.fillText(MESI[(12 - i) % 12], 0, 13, 236); x.shadowBlur = 0; x.fillText(MESI[(12 - i) % 12], 0, 13, 236); x.restore(); }
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, gl.RED, gl.UNSIGNED_BYTE, c); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    var an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  }
  var presa = false, x0 = 0, y0 = 0, g0 = 0, ult = 0, vx = 0, vivo = true, m = [0, 0], mt = [0, 0];
  tela.addEventListener('pointerdown', function (e) { presa = true; x0 = e.clientX; y0 = e.clientY; g0 = giro; meta = giro; vx = 0; ult = e.timeStamp; tela.setPointerCapture(e.pointerId); });
  tela.addEventListener('pointermove', function (e) { if (!presa) return; var mouse = e.pointerType === 'mouse', s = mouse ? (e.clientY - y0) - (e.clientX - x0) * .5 : -(e.clientX - x0) * 1.1, n = g0 + s / 170, dt = Math.max(1, e.timeStamp - ult); vx = .7 * vx + .3 * (n - meta) / dt; ult = e.timeStamp; meta = n; });
  ['pointerup', 'pointercancel'].forEach(function (k) { tela.addEventListener(k, function () { if (!presa) return; presa = false; meta = Math.round(meta + Math.max(-4, Math.min(4, vx * 260))); }); });
  addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerWidth * 2 - 1, 0]; });
  gl.enable(gl.DEPTH_TEST);
  function avvia() {
    marchio(); hero.classList.add('vivo');
    var t0 = 0;
    gsap.ticker.add(function (t, dt) {
      if (!vivo) return; dt = Math.min(dt, 60) / 1000; t0 += dt;
      giro += (meta - giro) * (1 - Math.exp(-dt * (presa ? 22 : t0 < 2.4 ? 2.4 : 5.5))); mostra(); m[0] += (mt[0] - m[0]) * .06;
      var cw = tela.clientWidth, ch = tela.clientHeight, tel = cw < 800, R = tel ? Math.min(cw * .455, ch * .25) : Math.min(cw * .265, ch * .47), cy = tel ? ch * .77 : ch * .80, dist = 9;
      Tre.misura(tela, 1.6); gl.viewport(0, 0, tela.width, tela.height); gl.clearColor(84 / 255, 16 / 255, 43 / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      var fov = 2 * Math.atan(ch / R / 2 / dist), el = .20, occhio = [0, Math.sin(el) * dist, Math.cos(el) * dist];
      var M = Tre.mul(Tre.lente(fov, cw / ch, 0, (ch / 2 - cy) / (ch / 2), 2, 30), Tre.guarda(occhio, [0, 0, 0], [0, 1, 0]));
      gl.useProgram(P.p); gl.uniformMatrix4fv(P.u.M, false, M); gl.uniform1f(P.u.A, .40 - (giro - 1) * Math.PI / 6); gl.uniform3fv(P.u.O, occhio); gl.uniform2f(P.u.L2, m[0], 0);
      gl.drawElements(gl.TRIANGLES, ix.length, gl.UNSIGNED_INT, 0);
    });
    new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  }
  var pronto = d.fonts && d.fonts.load ? d.fonts.load('700 47px "Radio Canada Big"') : Promise.resolve(); pronto.then(avvia, avvia);
})();
