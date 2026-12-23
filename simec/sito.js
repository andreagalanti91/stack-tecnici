/* Simec: una valvola a farfalla. La si apre con il cursore, poi scorrendo si passa dentro la condotta. */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, stretto = matchMedia('(max-width: 960px)');
  var sc = document.querySelector('.valvola'), tela = sc.querySelector('canvas'), cur = document.getElementById('apertura'), num = sc.querySelector('[data-num]'), testa = sc.querySelector('.testa'), dentro = sc.querySelector('.dentro');
  var ap = { v: reduce ? .7 : .04 }, toccato = false;
  function scrivi() { num.textContent = Math.round(ap.v * 100) + '%'; cur.value = Math.round(ap.v * 100); }
  cur.addEventListener('input', function () { toccato = true; if (window.gsap) gsap.killTweensOf(ap); ap.v = cur.value / 100; num.textContent = cur.value + '%'; if (reduce) disegna(); });

  /* reparti: strisce che si aprono */
  [].forEach.call(document.querySelectorAll('.reparto>button'), function (b, i, tutti) {
    b.addEventListener('click', function () { var on = b.getAttribute('aria-expanded') !== 'true'; [].forEach.call(tutti, function (x) { x.setAttribute('aria-expanded', x === b && on); x.nextElementSibling.inert = !(x === b && on); }); setTimeout(function () { window.ScrollTrigger && ScrollTrigger.refresh(); }, 450); });
    b.nextElementSibling.inert = b.getAttribute('aria-expanded') !== 'true';
  });

  var gl = tela.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!gl || !window.Tre) { sc.classList.add('fermo'); return; }
  var DUE = Math.PI * 2, N = 96;
  function giri(F, P, m) { /* profilo [r,z] ruotato attorno all'asse z */
    for (var a = 0; a < P.length - 1; a++) { var c = P[a], e = P[a + 1], nr = e[1] - c[1], nz = -(e[0] - c[0]), l = Math.hypot(nr, nz) || 1; nr /= l; nz /= l;
      for (var j = 0; j < N; j++) { var g0 = j / N * DUE, g1 = (j + 1) / N * DUE, V = function (q, g) { return [Math.cos(g) * q[0], Math.sin(g) * q[0], q[1]]; }, W = function (g) { return [Math.cos(g) * nr, Math.sin(g) * nr, nz]; }; F.quad(V(c, g0), V(c, g1), V(e, g1), V(e, g0), [W(g0), W(g1), W(g1), W(g0)], [[m, c[0], g0], [m, c[0], g1], [m, e[0], g1], [m, e[0], g0]]); } }
  }
  var A = new Tre.Forma(), B = new Tre.Forma(), C = new Tre.Forma(), i, j;
  /* corpo: flangia con smussi, interno del tubo, collo dietro */
  giri(A, [[1.0, -1.7], [1.0, 0], [1.02, .025], [1.075, .03], [1.075, .012], [1.1, .012], [1.1, .03], [1.46, .03], [1.485, .005], [1.485, -.2], [1.46, -.225], [1.16, -.225], [1.12, -.3], [1.12, -1.7]], 0);
  /* bulloni esagonali con rondella */
  for (i = 0; i < 20; i++) { var t = (i + .5) / 20 * DUE, x = Math.cos(t) * 1.285, y = Math.sin(t) * 1.285, r = .068, h = .11, z = .03, ro = t * 3.1;
    for (j = 0; j < 6; j++) { var a0 = ro + j / 6 * DUE, a1 = ro + (j + 1) / 6 * DUE, p = function (a, q, k) { return [x + Math.cos(a) * q, y + Math.sin(a) * q, k]; }, am = (a0 + a1) / 2; A.quad(p(a0, r, z), p(a1, r, z), p(a1, r, z + h), p(a0, r, z + h), [Math.cos(am), Math.sin(am), 0], [1, 0, 0]); A.quad(p(a0, r, z + h), p(a1, r, z + h), p(a1, .03, z + h + .008), p(a0, .03, z + h + .008), [0, 0, 1], [1, 0, 0]); A.quad(p(a0, .03, z + h + .008), p(a1, .03, z + h + .008), p(a1, 0, z + h + .008), p(a0, 0, z + h + .008), [0, 0, 1], [1, 0, 0]); }
    for (j = 0; j < 18; j++) { var b0 = j / 18 * DUE, b1 = (j + 1) / 18 * DUE, w = function (a, q, k) { return [x + Math.cos(a) * q, y + Math.sin(a) * q, k]; }; A.quad(w(b0, .1, z + .014), w(b1, .1, z + .014), w(b1, .06, z + .014), w(b0, .06, z + .014), [0, 0, 1], [1, 0, 0]); A.quad(w(b0, .1, z), w(b1, .1, z), w(b1, .1, z + .014), w(b0, .1, z + .014), [Math.cos(b0), Math.sin(b0), 0], [1, 0, 0]); } }
  /* disco lenticolare con mozzo e nervature */
  giri(B, [[0, .1], [.55, .085], [.9, .045], [.955, .04], [.975, .0], [.955, -.04], [.9, -.045], [.55, -.085], [0, -.1]], 2);
  B.tubo(function (t) { return [0, -.99 + 1.98 * t, 0]; }, .125, 40, 28, 2);
  [-.42, .42].forEach(function (x) { [1, -1].forEach(function (s) { var k = Math.sqrt(.93 * .93 - x * x), q = .035, za = .06 * s, zb = .15 * s; B.quad([x - q, -k, zb * .5], [x + q, -k, zb * .5], [x + q, 0, zb], [x - q, 0, zb], [0, 0, s], [2, 0, 0]); B.quad([x - q, 0, zb], [x + q, 0, zb], [x + q, k, zb * .5], [x - q, k, zb * .5], [0, 0, s], [2, 0, 0]); B.quad([x - q, -k, za * .3], [x - q, k, za * .3], [x - q, 0, zb], [x - q, -k, zb * .5], [-1, 0, 0], [2, 0, 0]); B.quad([x + q, -k, za * .3], [x + q, k, za * .3], [x + q, 0, zb], [x + q, -k, zb * .5], [1, 0, 0], [2, 0, 0]); }); });
  /* fondo: il video visto attraverso la condotta */
  for (j = 0; j < N; j++) { var g0 = j / N * DUE, g1 = (j + 1) / N * DUE; C.tri([0, 0, -1.7], [Math.cos(g0), Math.sin(g0), -1.7], [Math.cos(g1), Math.sin(g1), -1.7], [0, 0, 1], [0, 0, 1], [0, 0, 1], [3, 0, 0], [3, 0, 0], [3, 0, 0]); }
  A = A.carica(gl); B = B.carica(gl); C = C.carica(gl);
  var VS = 'in vec3 a,n,u;uniform mat4 V,P;uniform float q;out vec3 p,N,U;void main(){float c=cos(q),s=sin(q);p=vec3(a.x*c+a.z*s,a.y,-a.x*s+a.z*c);if(u.x>1.5&&u.x<2.5)p.z-=.55;N=vec3(n.x*c+n.z*s,n.y,-n.x*s+n.z*c);U=u;gl_Position=P*V*vec4(p,1.);}';
  var FS = 'in vec3 p,N,U;uniform vec3 E;uniform vec2 R,ca;uniform sampler2D t;uniform float ap,luce,vel;out vec4 o;' +
    'vec3 vid(vec2 s){vec2 k=(s-ca)/R-.5;float a=R.x/R.y;vec2 z=a<1.7778?vec2(a/1.7778,1.):vec2(1.,1.7778/a);k=k*z*mix(.68,1.,luce)+vec2(.5,mix(.36,.5,luce));return pow(texture(t,vec2(k.x,1.-k.y)).rgb,vec3(2.2));}' +
    'vec3 stu(vec3 r){float f=smoothstep(.5,.72,r.y)*smoothstep(-.8,-.4,r.x)*(1.-smoothstep(.3,.6,r.x));float g=smoothstep(.55,.66,r.x)*(1.-smoothstep(.82,.92,r.x));return mix(vec3(.75,.2,.05),vec3(1.,.95,.9),smoothstep(-.4,.7,r.y))*.55+f*2.2+g*1.1;}' +
    'void main(){vec3 v=normalize(E-p),n=normalize(N);if(U.x>2.5){vec3 c=vid(gl_FragCoord.xy);float d=length(p.xy);c*=mix(.35+.65*smoothstep(1.05,.3,d),1.,luce);o=vec4(pow(c,vec3(1./2.2)),1.);return;}' +
    'bool dn=U.x<.5&&U.y<1.001&&p.z<-.001;if(dot(n,v)<0.)n=-n;vec3 L=normalize(vec3(-.5,.8,.8));float df=max(dot(n,L),0.);vec3 r=reflect(-v,n);float fr=pow(1.-max(dot(n,v),0.),5.);vec3 c;' +
    'if(U.x>.5&&U.x<1.5){c=vec3(.5,.5,.52)*(.12+.5*df)+stu(r)*.42;}' +
    'else if(U.x>1.5){vec3 al=vec3(.62,.66,.68);c=al*(.22+.62*df)+stu(r)*(.09+.5*fr);c*=mix(.62,1.,smoothstep(-1.5,-.1,p.z));vec3 w=vid(gl_FragCoord.xy+r.xy*160.);c+=w*.35*(1.-abs(n.z))*ap;}' +
    'else{vec3 al=vec3(.72,.76,.77);c=al*(.3+.72*df)+stu(r)*(.05+.5*fr);float bu=1.;float a=atan(p.y,p.x)/6.28318*20.;if(p.z>.02&&length(p.xy)>1.11){vec2 q=vec2(fract(a)-.5,(length(p.xy)-1.285))*vec2(.4,1.);bu=1.-.45*(1.-smoothstep(.09,.17,length(q-vec2(.02,-.03))));}c*=bu;' +
    'if(dn){float k=smoothstep(-1.7,0.,p.z);c=al*(.05+.2*k)*(.5+.5*n.y)+vid(gl_FragCoord.xy-n.xy*220.)*(.18+.5*(1.-k))*ap+stu(r)*.04*k;}}' +
    'c=c/(1.+c*.14);o=vec4(pow(c,vec3(1./2.2)),1.)*vel;}';
  var G; try { G = Tre.prog(gl, VS, FS); } catch (e) { console.error(e); sc.classList.add('fermo'); return; }
  var tx = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tx); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([150, 130, 120, 255])); [['MIN_FILTER', 'LINEAR'], ['MAG_FILTER', 'LINEAR'], ['WRAP_S', 'CLAMP_TO_EDGE'], ['WRAP_T', 'CLAMP_TO_EDGE']].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, gl['TEXTURE_' + x[0]], gl[x[1]]); });
  function carta(s) { gl.bindTexture(gl.TEXTURE_2D, tx); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, s); }
  var vd = document.createElement('video'), va = false, fermo = reduce, pb = sc.querySelector('[data-ferma]'); vd.muted = vd.loop = vd.playsInline = true; vd.addEventListener('playing', function () { va = true; });
  var im = new Image(); im.onload = function () { if (!va) { carta(im); if (reduce) disegna(); } }; im.src = 'video/diga.jpg'; if (!fermo) { vd.src = 'video/diga.mp4'; }
  function lab() { pb.textContent = fermo ? 'Avvia il video' : 'Ferma il video'; } lab();
  pb.addEventListener('click', function () { fermo = !fermo; if (!vd.src) vd.src = 'video/diga.mp4'; if (fermo) vd.pause(); else vd.play(); lab(); if (reduce && !fermo) giro(); });
  var mx = 0, my = 0, ux = 0, uy = 0, S = 0, visto = true;
  function avanza() { var r = sc.getBoundingClientRect(); return Math.min(1, Math.max(0, -r.top / (r.height - innerHeight))); }
  function sm(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  function disegna() {
    Tre.misura(tela, 1.6); var w = tela.width, h = tela.height, asp = w / h, str = stretto.matches; gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
    var k = sm(0, .62, S), apr = Math.max(ap.v, sm(.03, .4, S)), D0 = str ? 5.05 / asp : 5.9, D = D0 + (-1.05 - D0) * k, an = (-.5 + mx * .5) * (1 - k), al = (.12 - my * .3) * (1 - k);
    var E = [Math.sin(an) * D, Math.sin(al) * D, Math.cos(an) * Math.cos(al) * D]; if (k > .999) E = [0, 0, -1.05];
    var fv = .62, dx = str ? 0 : .5 * (1 - k), dy = str ? -.03 * (1 - k) : -.04 * (1 - k), T = [E[0] * (k), E[1] * k, Math.min(0, E[2] - 1)];
    var V = Tre.guarda(E, T, [0, 1, 0]), P = Tre.lente(fv, asp, dx, dy, .02, 60); gl.useProgram(G.p); gl.uniformMatrix4fv(G.u.V, false, V); gl.uniformMatrix4fv(G.u.P, false, P); gl.uniform3fv(G.u.E, E); gl.uniform2f(G.u.R, w, h); gl.uniform2f(G.u.ca, w * dx * .5, h * dy * .5); gl.uniform1i(G.u.t, 0); gl.uniform1f(G.u.ap, apr); gl.uniform1f(G.u.luce, sm(.35, .6, S)); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tx);
    var vela = 1 - sm(.55, .8, k); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    [[C, 0, 1], [A, 0, 1], [B, apr * Math.PI / 2 * .985, vela]].forEach(function (x) { if (x[2] < .004) return; gl.uniform1f(G.u.vel, x[2]); gl.uniform1f(G.u.q, x[1]); gl.bindVertexArray(x[0].o); gl.drawArrays(gl.TRIANGLES, 0, x[0].n); });
    testa.style.opacity = 1 - sm(.06, .26, S); testa.style.visibility = S > .27 ? 'hidden' : ''; dentro.style.opacity = sm(.62, .8, S); dentro.style.transform = 'translateY(' + (1 - sm(.62, .85, S)) * 40 + 'px)';
  }
  var gira = false; function giro() { gira = true; if (reduce && fermo) { gira = false; return; } requestAnimationFrame(giro); if (!visto) return; S += (avanza() - S) * (reduce ? 1 : .14); mx += (ux - mx) * .05; my += (uy - my) * .05; if (va && !vd.paused && vd.readyState > 1) carta(vd); disegna(); }
  if (matchMedia('(pointer: fine)').matches && !reduce) sc.addEventListener('pointermove', function (e) { ux = e.clientX / innerWidth - .5; uy = e.clientY / innerHeight - .5; });
  new IntersectionObserver(function (x) { visto = x[0].isIntersecting; if (!fermo && vd.src) { if (visto) { var q = vd.play(); q && q.catch(function () {}); } else vd.pause(); } }).observe(sc);
  sc.classList.add('vivo'); scrivi();
  if (reduce) { var f = function () { S = avanza(); disegna(); }; f(); addEventListener('scroll', f, { passive: true }); addEventListener('resize', f); }
  else { if (window.gsap) gsap.to(ap, { v: .72, duration: 2.6, delay: .7, ease: 'power3.inOut', onUpdate: scrivi }); else { ap.v = .7; scrivi(); } giro(); }
})();
