/* Granital Siena. Un blocco di marmo in tre dimensioni con le fotografie delle lastre vere:
   scorrendo si apre in lastre, l'ultima arriva a tutto schermo. Si gira trascinandolo.
   Senza WebGL, senza JavaScript o con "riduci movimento" resta l'immagine ferma del blocco. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var NOMI = ['giallo', 'nuvolato', 'broccatello', 'avorio'];
  var hero = d.querySelector('[data-blocco]'), tela = d.querySelector('canvas'), scelta = 0, cambia = function () {};

  /* La varietà scelta vale per tutta la pagina: blocco, scheda e fondo */
  function scegli(n) {
    scelta = n;
    $('[data-varieta]').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.varieta === n); });
    $('[data-scheda]').forEach(function (s) { s.classList.toggle('on', +s.dataset.scheda === n); });
    cambia(n);
  }
  $('[data-varieta]').forEach(function (b) { b.addEventListener('click', function () { scegli(+b.dataset.varieta); }); });
  scegli(0);

  /* Dopo l'apertura la barra prende un fondo pieno, così si legge sulla pietra */
  var barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > (hero.offsetHeight - innerHeight) * .72 + 40); }
  addEventListener('scroll', su, { passive: true }); su();

  var gl = !reduce && window.gsap && window.ScrollTrigger && tela.getContext('webgl2', { antialias: true, premultipliedAlpha: true });
  if (!gl) return;

  var VS = `#version 300 es
in vec3 a; in vec3 n; uniform mat4 V; uniform vec3 D,O; uniform float Z; out vec3 P,N,W;
void main(){P=vec3(a.xy*D.xy,(a.z*D.z)+Z);N=n;vec3 w=vec3(a*D)+O;W=w;gl_Position=V*vec4(w,1.);}`;
  var FS = `#version 300 es
precision highp float; in vec3 P,N,W; uniform sampler2D A,B; uniform vec3 E; uniform vec3 D; uniform float M,L,F,K,U; out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
vec2 uv(){ vec3 q=P; vec2 t;
  if(abs(N.z)>.5) t=q.xy; else if(abs(N.y)>.5) t=vec2(q.x,D.y*.5+(D.y*.5-abs(0.))+q.z*.55); else t=vec2(q.x+q.z*.6*sign(q.x),q.y);
  t+=vec2(q.z*.055,q.z*.09); return vec2(.5+t.x*.31,.5-t.y*.31);}
vec3 marmo(vec2 t){float x=dot(P,vec3(.32,.5,.12))+.5+(v(P.xy*4.)-.5)*.25,m=smoothstep(M*1.7-.35,M*1.7-.45,x-.0);
  return mix(texture(A,t).rgb,texture(B,t).rgb,m);}
void main(){
  vec2 t=uv(); vec3 c=marmo(t); c=c*c;
  vec3 n=N; float g=L;                                   /* g: 0 taglio di cava, 1 lucido */
  if(abs(N.z)<.5) g*=.55;
  vec2 r=abs(N.z)>.5?P.xy:(abs(N.y)>.5?P.xz:P.zy);
  float s=(v(r*vec2(3.,34.))-.5)*.55+(v(r*18.)-.5)*.6+(v(r*52.)-.5)*.45;
  float e=(dot(marmo(t+.0015),vec3(.33))-dot(marmo(t-.0015),vec3(.33)));
  vec3 b=vec3(s,e*3.,s*.6); b-=N*dot(b,N); n=normalize(N+b*(1.-g)*.42);
  vec3 I=normalize(E-W),Lk=normalize(vec3(-.55,.95,.75)),R=reflect(-I,n);
  float dl=max(dot(n,Lk),0.),sky=.5+.5*n.y;
  vec3 k=c*(vec3(1.,.95,.87)*dl*1.12+mix(vec3(.30,.28,.27),vec3(.50,.55,.60),sky)*.78);
  k*=1.-(1.-g)*.22*(1.-smoothstep(.25,.75,v(r*7.)));
  float bx=smoothstep(.16,.10,abs(R.x*.8+R.y*.55-.34+U))*smoothstep(-.2,.3,R.z)+.55*smoothstep(.07,.03,abs(R.x*.8+R.y*.55-.02+U));
  float fr=.045+.55*pow(1.-max(dot(n,I),0.),5.);
  k+=g*(fr*(vec3(.75,.8,.85)*(.35+.65*smoothstep(-.3,.9,R.y))+bx*vec3(1.5,1.45,1.35)));
  vec2 z=abs(N.z)>.5?D.xy*.5-abs(P.xy):vec2(1.); k*=1.+.35*(1.-smoothstep(.0,.012,min(z.x,z.y)));
  k=mix(k,c*1.02,F); k=k/(1.+max(k-.78,0.)*.55); o=vec4(sqrt(clamp(k,0.,1.)),1.)*K;
}`;
  var VO = '#version 300 es\nin vec3 a;uniform mat4 V;uniform float Y;out vec2 p;void main(){p=a.xy*9.;gl_Position=V*vec4(p.x,Y,p.y,1.);}';
  var FO = '#version 300 es\nprecision highp float;in vec2 p;uniform vec4 Q;uniform float K;out vec4 o;void main(){vec2 q=abs(p-vec2(.0,Q.z)-vec2(.10,-.06))-Q.xy;float x=length(max(q,0.))+min(max(q.x,q.y),0.);float s=.50*exp(-max(x,0.)*4.2)*smoothstep(.9,.0,x);s=max(s,.0);o=vec4(.09,.10,.12,1.)*s*K;}';

  function prog(v, f) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); gl.attachShader(p, s); });
    gl.bindAttribLocation(p, 0, 'a'); gl.bindAttribLocation(p, 1, 'n'); gl.linkProgram(p);
    var u = {}; for (var i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { var k = gl.getActiveUniform(p, i).name; u[k] = gl.getUniformLocation(p, k); }
    return { p: p, u: u };
  }
  var G, S;
  try { G = prog(VS, FS); S = prog(VO, FO); } catch (e) { return; }

  /* Un parallelepipedo unitario */
  var v = [];
  [[0, 0, 1], [0, 0, -1], [0, 1, 0], [0, -1, 0], [1, 0, 0], [-1, 0, 0]].forEach(function (n) {
    var u = [n[1], n[2], n[0]], w = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]];
    [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]].forEach(function (q) { for (var i = 0; i < 3; i++) v.push((n[i] + u[i] * q[0] + w[i] * q[1]) / 2); v.push(n[0], n[1], n[2]); });
  });
  var bs = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bs); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  var tex = {}, aniso = gl.getExtension('EXT_texture_filter_anisotropic');
  function carica(n) {
    if (tex[n]) return Promise.resolve(tex[n]);
    var i = new Image(); i.src = 'img/l-' + NOMI[n] + '.webp';
    return i.decode().then(function () {
      var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, i); gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.MIRRORED_REPEAT); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.MIRRORED_REPEAT);
      if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      return (tex[n] = t);
    });
  }

  /* Matrici, per colonne */
  function mul(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) for (var k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; }
  function lente(f, asp, dx, dy) { var n = .1, z = 60, t = 1 / Math.tan(f / 2); return [t / asp, 0, 0, 0, 0, t, 0, 0, -dx, -dy, (z + n) / (n - z), -1, 0, 0, 2 * z * n / (n - z), 0]; }
  function vista(yaw, pit, dist, y) {
    var cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pit), sp = Math.sin(pit);
    var eye = [dist * sy * cp, dist * sp + y, dist * cy * cp];
    var R = [cy, -sy * sp, sy * cp, 0, 0, cp, sp, 0, -sy, -cy * sp, cy * cp, 0, 0, 0, 0, 1];
    var T = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -eye[0], -eye[1], -eye[2], 1];
    return { m: mul(R, T), e: eye };
  }

  var N = 9, DX = 3.1, DY = 1.62, DZ = 1.62, TH = DZ / N;
  var s = { apri: 0, avvicina: 0, luc: 0, pieno: 0, on: 0, mix: 0 }, giro = 0, tiro = 0, inc = 0, vivo = true, da = 0, a = 0;
  function misura() { var q = Math.min(devicePixelRatio || 1, innerWidth < 800 ? 2 : 1.75); tela.width = Math.round(tela.clientWidth * q); tela.height = Math.round(tela.clientHeight * q); }
  function mescola(x, y, t) { return x + (y - x) * t; }
  function disegna(t) {
    if (!tex[da] || !vivo) return;
    var w = tela.width, hh = tela.height, asp = w / hh, stretto = asp < .95, z = s.avvicina;
    var yaw = mescola(-.62 + giro + Math.sin(t * .35) * .05 * (1 - s.apri), 0, z), pit = mescola(.27 + inc, 0, z);
    var gap = s.apri * .62, fronte = (N - 1) / 2 * (TH + gap) + TH / 2;
    var f = .5, lontano = stretto ? 8.6 / Math.max(.5, asp * 1.45) : Math.max(8.4, 13.2 / asp);
    lontano *= 1 + s.apri * .22;
    var cop = Math.min(DY / (2 * Math.tan(f / 2)), DX / (2 * Math.tan(f / 2) * asp)) * .96;   /* distanza a cui la lastra copre lo schermo */
    var dist = mescola(lontano, fronte + cop, z);
    var V = vista(yaw, pit, dist, mescola(stretto ? 0 : -.05, 0, z)), pr = lente(f, asp, mescola(stretto ? 0 : .30, 0, z), mescola(stretto ? -.26 : -.03, 0, z));
    var m = mul(pr, V.m);
    gl.viewport(0, 0, w, hh); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.depthMask(false); gl.useProgram(S.p); gl.uniformMatrix4fv(S.u.V, false, m); gl.uniform1f(S.u.Y, -DY / 2 - .002); gl.uniform4f(S.u.Q, DX / 2, fronte, 0, 0); gl.uniform1f(S.u.K, s.on * (1 - z)); 
    gl.drawArrays(gl.TRIANGLES, 0, 6); gl.depthMask(true);
    gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.V, false, m); gl.uniform3fv(G.u.E, V.e);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex[da]); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tex[a] || tex[da]);
    gl.uniform1i(G.u.A, 0); gl.uniform1i(G.u.B, 1); gl.uniform1f(G.u.M, s.mix); gl.uniform1f(G.u.L, s.luc); gl.uniform1f(G.u.F, s.pieno); gl.uniform1f(G.u.K, s.on); gl.uniform1f(G.u.U, tiro);
    gl.uniform3f(G.u.D, DX, DY, TH);
    for (var i = 0; i < N; i++) {
      var k = i - (N - 1) / 2; if (z > .98 && i < N - 1) continue;
      gl.uniform1f(G.u.Z, k * TH); gl.uniform3f(G.u.O, 0, 0, k * (TH + gap)); gl.drawArrays(gl.TRIANGLES, 0, 36);
    }
  }

  cambia = function (n) {
    if (!hero.classList.contains('vivo') || n === a) return;
    carica(n).then(function () {
      if (n !== scelta) return;
      if (s.mix > .5) da = a; a = n;
      gsap.killTweensOf(s, 'mix'); s.mix = 0;
      gsap.to(s, { mix: 1, duration: 1.1, ease: 'power2.inOut', onComplete: function () { da = a; s.mix = 0; } });
    });
  };

  carica(scelta).then(function () {
    da = a = scelta; hero.classList.add('vivo'); misura(); addEventListener('resize', misura);
    ScrollTrigger.refresh();
    var passi = $('[data-passo]', hero), testo = hero.querySelector('[data-testo]'), scheda = hero.querySelector('[data-comandi]');
    var tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .5 } });
    tl.to(testo, { yPercent: -18, autoAlpha: 0, duration: .16 }, .04)
      .to(s, { apri: 1, duration: .42, ease: 'power1.inOut' }, .08).to(s, { luc: 1, duration: .3 }, .16)
      .fromTo(passi[0], { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: .08 }, .20).to(passi[0], { autoAlpha: 0, y: -20, duration: .06 }, .50)
      .to(scheda, { autoAlpha: 0, duration: .06 }, .58).to(s, { avvicina: 1, duration: .40, ease: 'power2.inOut' }, .52).to(s, { pieno: 1, duration: .16 }, .80)
      .fromTo(passi[1], { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: .08 }, .86).to({}, { duration: .06 });
    gsap.fromTo(s, { on: 0 }, { on: 1, duration: .7, ease: 'power2.out' });
    var g0 = { v: -.9 }; gsap.to(g0, { v: 0, duration: 2, ease: 'power3.out', onUpdate: function () { giro = g0.v; } });
    /* Trascinare gira il blocco, il rilascio conserva lo slancio */
    var presa = null, vel = 0;
    tela.addEventListener('pointerdown', function (e) { gsap.killTweensOf(g0); presa = { x: e.clientX, y: e.clientY, g: giro, i: inc }; vel = 0; tela.setPointerCapture(e.pointerId); });
    tela.addEventListener('pointermove', function (e) {
      if (!presa) return;
      var n = presa.g - (e.clientX - presa.x) * .006; vel = n - giro; giro = n; if (e.pointerType === 'mouse') inc = Math.max(-.2, Math.min(.5, presa.i + (e.clientY - presa.y) * .003));
    });
    ['pointerup', 'pointercancel'].forEach(function (k) { tela.addEventListener(k, function () { presa = null; }); });
    addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') gsap.to({ v: tiro }, { v: (e.clientX / innerWidth - .5) * .5, duration: .6, onUpdate: function () { tiro = this.targets()[0].v; }, overwrite: false }); });
    gsap.ticker.add(function (t) { if (!presa) { giro += vel; vel *= .93; if (Math.abs(vel) < .0002) vel = 0; } disegna(t); });
    new IntersectionObserver(function (x) { vivo = x[0].isIntersecting; }).observe(tela);
  });
})();
