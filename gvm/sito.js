/* GVM: il "10" fatto di tubi. Cambiando rete cambiano colore, superficie e fondo. */
(function () {
  'use strict';
  var RETI = window.GVM_RETI, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = document.querySelector('.apertura'), tela = hero.querySelector('canvas'), btns = [].slice.call(hero.querySelectorAll('[data-rete]'));
  var nome = hero.querySelector('[data-nome]'), testo = hero.querySelector('[data-testo]');
  function rgb(x) { var n = parseInt(x.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255].map(function (v) { return Math.pow(v / 255, 2.2); }); }
  var ora = 0, toccato = false, s = { v: 1 }, da = RETI[0], a = RETI[0], disegna = null;
  function scegli(i, utente) {
    if (utente) toccato = true;
    if (i === ora && disegna && s.v === 1 && utente !== 'avvio') return;
    da = RETI[ora]; ora = i; a = RETI[i];
    btns.forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); });
    nome.textContent = a.nome; testo.textContent = a.testo;
    hero.style.backgroundColor = a.fondo; document.documentElement.style.setProperty('--rete', a.tinta);
    if (reduce || !window.gsap) { s.v = 1; disegna && disegna(); return; }
    gsap.killTweensOf(s); s.v = 0; gsap.to(s, { v: 1, duration: 1.15, ease: 'power2.inOut' });
  }
  btns.forEach(function (b, i) { b.addEventListener('click', function () { scegli(i, true); }); });

  var gl = tela.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'high-performance' });
  if (gl && window.Tre) avvia(); else hero.classList.add('fermo');

  function avvia() {
    var F = new Tre.Forma(), R = .37;
    /* Curve: l'uno con il gomito in alto, lo zero come anello */
    function spezzata(P) { /* linee e archi campionati per lunghezza */
      var L = [0]; for (var i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
      var tot = L[L.length - 1];
      return { L: tot, f: function (t) { var d = t * tot, i = 1; if (d <= 0) i = 1; else while (i < L.length - 1 && L[i] < d) i++; var k = (d - L[i - 1]) / (L[i] - L[i - 1]); return [P[i - 1][0] + (P[i][0] - P[i - 1][0]) * k, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * k, 0]; } };
    }
    var i, g, uno = [], H = 1.75, X1 = -1.62;
    for (i = 0; i <= 60; i++) uno.push([X1, -H - .3 + (H + 1.35) * i / 60]);
    var cr = .72, ax = X1 - cr, ay = 1.05; /* curva a sinistra */
    for (i = 1; i <= 40; i++) { g = i / 40 * 2.0; uno.push([ax + cr * Math.cos(g), ay + cr * Math.sin(g)]); }
    var fx = uno[uno.length - 1], dx = -Math.sin(2.0), dy = Math.cos(2.0); for (i = 1; i <= 10; i++) uno.push([fx[0] + dx * .42 * i / 10, fx[1] + dy * .42 * i / 10]);
    var A = spezzata(uno), zero = [], cx = 1.02, w = .98, hs = H - w + .3;
    for (i = 0; i <= 60; i++) zero.push([cx + w, -hs + 2 * hs * i / 60]);
    for (i = 1; i <= 70; i++) { g = i / 70 * Math.PI; zero.push([cx + w * Math.cos(g), hs + w * Math.sin(g)]); }
    for (i = 1; i <= 60; i++) zero.push([cx - w, hs - 2 * hs * i / 60]);
    for (i = 1; i <= 70; i++) { g = Math.PI + i / 70 * Math.PI; zero.push([cx + w * Math.cos(g), -hs + w * Math.sin(g)]); }
    var B = spezzata(zero), giro = B.f; B.f = function (t) { return giro(((t % 1) + 1) % 1); };
    F.tubo(A.f, R, 420, 44, A.L); F.tubo(B.f, R, 760, 44, B.L + 100);
    /* interno e bordo delle due bocche dell'uno */
    function bocca(t, verso, fondo) {
      var p = A.f(t), q = A.f(t + .004), o = A.f(t - .004), d = Tre.nor([q[0] - o[0], q[1] - o[1], 0]), S = [d[1], -d[0], 0], N = 40, D = [d[0] * verso, d[1] * verso, 0];
      for (var j = 0; j < N; j++) {
        var pt = function (k, r, z) { var a = k / N * 6.28318, c = Math.cos(a) * r, e = Math.sin(a) * r; return [p[0] + S[0] * c - D[0] * z, p[1] + S[1] * c - D[1] * z, e]; };
        var ri = R * .87, n0 = [0, 1].map(function (k) { var a = (j + k) / N * 6.28318; return [-S[0] * Math.cos(a), -S[1] * Math.cos(a), -Math.sin(a)]; });
        F.quad(pt(j, R, 0), pt(j + 1, R, 0), pt(j + 1, ri, 0), pt(j, ri, 0), D, [-2, 0, 0]);
        F.quad(pt(j, ri, 0), pt(j + 1, ri, 0), pt(j + 1, ri, fondo), pt(j, ri, fondo), [n0[0], n0[1], n0[1], n0[0]], [[-3, 0, 0], [-3, 0, 0], [-3, 1, 0], [-3, 1, 0]]);
      }
    }
    bocca(0, -1, 1.1); bocca(1, 1, .44);
    /* manicotti: profilo ruotato attorno a un tratto dritto verticale */
    function manicotto(x, y, k) {
      var P = [[-.3, R], [-.3, R * 1.13], [-.27, R * 1.17], [.16, R * 1.17], [.2, R * 1.24], [.31, R * 1.24], [.34, R * 1.2], [.34, R]], N = 48;
      for (var a = 0; a < P.length - 1; a++) for (var j = 0; j < N; j++) {
        var c = P[a], e = P[a + 1], nr = e[0] - c[0], ny = -(e[1] - c[1]), l = Math.hypot(nr, ny) || 1; nr /= l; ny /= l;
        var g0 = j / N * 6.28318, g1 = (j + 1) / N * 6.28318, V = function (q, g) { return [x + Math.cos(g) * q[1], y + q[0] * k, Math.sin(g) * q[1]]; }, W = function (g) { return [Math.cos(g) * nr, ny * k, Math.sin(g) * nr]; };
        F.quad(V(c, g0), V(c, g1), V(e, g1), V(e, g0), [W(g0), W(g1), W(g1), W(g0)], [-1, 0, 0]);
      }
    }
    manicotto(X1, .82, 1); manicotto(X1, -1.35, 1); manicotto(cx + w, .62, 1); manicotto(cx - w, -.62, -1);
    var forma = F.carica(gl), M = new Tre.Forma(); M.quad([-30, -20, -.62], [30, -20, -.62], [30, 20, -.62], [-30, 20, -.62], [0, 0, 1], [0, 0, 0]); var muro = M.carica(gl);

    var VS = 'in vec3 a,n,u;uniform mat4 V,P;uniform vec4 A0,A1;uniform float s;out vec3 p,N,U;out float k;' +
      'void main(){U=u;vec3 q=a;N=n;float d=(a.x*.5+a.y*.35+2.6)/5.2;k=smoothstep(0.,.12,s*1.3-.1-d);' + /* k: 0 vecchio, 1 nuovo */
      'float c=mix(A0.x,A1.x,k);if(u.x>0.){float L=mod(u.x,100.),t=u.y*L,f=6.28318*8.;float w=sin(t*f);q-=n*.045*c*(.5-.5*w)*1.;}' +
      'p=q;gl_Position=P*V*vec4(q,1.);}';
    var LUCE = 'vec3 stu(vec3 r){float v=.32+.3*r.y;float f=smoothstep(.55,.8,r.y)*smoothstep(-.75,-.35,r.x)*(1.-smoothstep(.25,.6,r.x));float g=smoothstep(.62,.72,r.x)*(1.-smoothstep(.84,.94,r.x))*smoothstep(-.6,-.2,r.y);float h=smoothstep(.55,.7,-r.x)*(1.-smoothstep(.8,.92,-r.x))*smoothstep(-.7,.1,r.y);return vec3(max(v,.06)+f*2.1+g*1.2+h*.7);}';
    var FS = 'in vec3 p,N,U;in float k;uniform vec3 E,c0,c1,r0,r1,b0,b1;uniform vec4 A0,A1;uniform float s;out vec4 o;' + LUCE +
      'void main(){vec3 n=normalize(N),v=normalize(E-p);if(dot(n,v)<0.&&U.x>-2.5)n=-n;vec4 A=mix(A0,A1,k);vec3 c=mix(c0,c1,k),st=mix(r0,r1,k),bg=mix(b0,b1,k);float so=1.;' +
      'if(U.x>0.){float L=mod(U.x,100.),t=U.y*L,z=cos(t*50.2655);vec2 tg=vec2(-n.y,n.x);n=normalize(n+vec3(tg,0.)*z*.75*A.x);so-=A.x*.5*(.5-.5*sin(t*50.2655));' +
      /* righe colorate dei tubi in polietilene */
      'float g=fract(U.z*4.+.5)-.5;float w=fwidth(U.z*4.);float ri=1.-smoothstep(.07-w,.07+w,abs(g));c=mix(c,st,ri*A.y);' +
      /* fessure del filtro da pozzo */
      'if(U.x<100.){float y=step(.62,t)*step(t,1.95)*A.z,q=abs(fract(t*11.)-.5),h=abs(fract(U.z*6.+.25)-.5),e=fwidth(t*11.);float f=(1.-smoothstep(.12-e,.12+e,q))*(1.-smoothstep(.36,.38,h))*y;c=mix(c,c*.08,f);so*=1.-f*.8;}}' +
      'if(U.x<-2.5){float q=1.-U.y;o=vec4(pow(c*(.05+.5*q*q),vec3(1./2.2)),1.);return;}' +
      'vec3 L1=normalize(vec3(-.45,.8,.7));float df=max(dot(n,L1),0.),am=.5+.25*n.y;vec3 r=reflect(-v,n);float fr=.045+.7*pow(1.-max(dot(n,v),0.),5.);' +
      'vec3 col=c*(am*.75+df*.95)*so+bg*c*.35*(1.-n.z)*so+stu(r)*fr*(.6+.4*so)*1.5+pow(max(dot(r,L1),0.),60.)*.35*so;' +
      'float fro=smoothstep(.0,.5,k)*(1.-smoothstep(.5,1.,k));col+=vec3(1.)*fro*.35;' +
      'col=col/(1.+col*.18);o=vec4(pow(col,vec3(1./2.2)),1.);}';
    /* Parete con ombra calcolata dalla distanza dalle due cifre */
    var FM = 'in vec3 p,N,U;in float k;uniform vec3 b0,b1;uniform vec4 G;uniform float s;out vec4 o;' +
      'float seg(vec2 q,vec2 a,vec2 b){vec2 m=q-a,d=b-a;return length(m-d*clamp(dot(m,d)/dot(d,d),0.,1.));}' +
      'float dist(vec2 q){float a=min(seg(q,vec2(G.x,-2.05),vec2(G.x,1.1)),min(seg(q,vec2(G.x-.1,1.45),vec2(G.x-.75,1.75)),seg(q,vec2(G.x-.75,1.75),vec2(G.x-1.4,1.5))));vec2 z=q-vec2(G.y,0.);z.y-=clamp(z.y,-G.w,G.w);return min(a,abs(length(z)-G.z));}' +
      'void main(){float d=dist(p.xy-vec2(.34,-.42));float om=1.-smoothstep(-.1,.85,d);float d2=dist(p.xy-vec2(.1,-.12));float o2=1.-smoothstep(.1,.55,d2);vec3 c=mix(b0,b1,smoothstep(0.,1.,s));c*=1.+.05*p.y*.3;c*=1.-.34*om-.2*o2;o=vec4(pow(c,vec3(1./2.2)),1.);}';
    var T, W;
    try { T = Tre.prog(gl, VS, FS); W = Tre.prog(gl, VS, FM); } catch (e) { console.error(e); hero.classList.add('fermo'); return; }
    gl.enable(gl.DEPTH_TEST);
    var mx = 0, my = 0, tx = 0, ty = 0, t0 = performance.now(), vivo = true, visto = true, entra = { v: reduce ? 1 : 0 };
    if (matchMedia('(pointer: fine)').matches) hero.addEventListener('pointermove', function (e) { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; });
    if (!reduce && window.gsap) gsap.to(entra, { v: 1, duration: 1.8, ease: 'power3.out' });
    function u3(L, v) { gl.uniform3fv(L, v); }
    disegna = function () {
      Tre.misura(tela, 1.75); var w = tela.width, h = tela.height, asp = w / h, stretto = asp < 1; gl.viewport(0, 0, w, h); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      var t = (performance.now() - t0) / 1000, D = stretto ? 10.4 / Math.min(asp, .9) : 12.2, e = 1 - entra.v;
      var an = -.36 + mx * .5 + (reduce ? 0 : Math.sin(t * .35) * .06) - e * .9, al = .1 - my * .3 + e * .25;
      var E = [Math.sin(an) * Math.cos(al) * D, Math.sin(al) * D, Math.cos(an) * Math.cos(al) * D];
      var V = Tre.guarda(E, [-.2, 0, 0], [0, 1, 0]), P = Tre.lente(.52, asp, stretto ? -.03 : .2, stretto ? .2 : .01);
      var A0 = da.sup, A1 = a.sup;
      [[W, muro], [T, forma]].forEach(function (x) {
        var q = x[0].u; gl.useProgram(x[0].p); gl.uniformMatrix4fv(q.V, false, V); gl.uniformMatrix4fv(q.P, false, P); gl.uniform1f(q.s, s.v);
        gl.uniform4fv(q.A0, A0); gl.uniform4fv(q.A1, A1); u3(q.b0, rgb(da.fondo)); u3(q.b1, rgb(a.fondo));
        if (q.G) gl.uniform4f(q.G, X1, cx, .98, hs);
        if (q.E) { u3(q.E, E); u3(q.c0, rgb(da.tubo)); u3(q.c1, rgb(a.tubo)); u3(q.r0, rgb(da.riga)); u3(q.r1, rgb(a.riga)); }
        gl.bindVertexArray(x[1].o); gl.drawArrays(gl.TRIANGLES, 0, x[1].n);
      });
    };
    function giroloop() { if (!vivo) return; mx += (tx - mx) * .05; my += (ty - my) * .05; if (visto) disegna(); requestAnimationFrame(giroloop); }
    new IntersectionObserver(function (x) { visto = x[0].isIntersecting; }).observe(hero);
    if (reduce) { disegna(); addEventListener('resize', disegna); } else giroloop();
    hero.classList.add('vivo');
    /* finché nessuno tocca, le reti si alternano */
    if (!reduce) setInterval(function () { if (!toccato && visto && !document.hidden) scegli((ora + 1) % RETI.length); }, 4200);
  }
  scegli(0, 'avvio'); toccato = false;

  /* Sotto la strada: il tubo del pozzo scende e l'acqua sale insieme alla lettura */
  if (window.gsap && window.ScrollTrigger && !reduce) {
    var terra = document.querySelector('.terra'), pozzo = terra.querySelector('.pozzo i');
    gsap.fromTo(pozzo, { yPercent: -100 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: terra, start: 'top 60%', end: 'bottom 85%', scrub: .4 } });
    [].forEach.call(terra.querySelectorAll('.tubo'), function (t, i) {
      gsap.fromTo(t.querySelector('.corpo'), { xPercent: i % 2 ? 22 : -22 }, { xPercent: 0, ease: 'none', scrollTrigger: { trigger: t, start: 'top 100%', end: 'top 45%', scrub: .5 } });
    });
  }
})();
