/* Lucas Moulding: configuratore della cornice. I profili sono le sezioni reali del catalogo, le finiture le foto dei campioni. */
(function () {
  'use strict';
  var PR = window.PROFILI, $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); }, uno = function (s) { return document.querySelector(s); };
  var stretto = matchMedia('(max-width: 960px)'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = uno('.prova'), tela = uno('.prova canvas');
  var st = { p: 0, f: 0, m: 0, w: 0 }, FORMATI = [[40, 30], [70, 50], [100, 70]];
  var api = { profilo: function () {}, finitura: function () {}, formato: function () {}, parete: function () {}, zoom: function () {} };

  /* ---------- comandi ---------- */
  var elF = uno('[data-finiture]'), out = uno('[data-scelta]'), campo = document.getElementById('cornice');
  function premi(q, i) { $(q).forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); }); }
  function riassunto() {
    var p = PR[st.p], f = p.fin[st.f], m = FORMATI[st.m];
    out.innerHTML = ''; var b = document.createElement('b'); b.textContent = p.nome + ', ' + f.nome; out.appendChild(b);
    out.appendChild(document.createTextNode('Profilo ' + p.cod + ', sezione ' + p.mis + ' mm'));
    if (campo) campo.value = p.nome + ' ' + p.cod + ', ' + f.nome + ' (' + f.cod + '), cornice ' + m[0] + ' × ' + m[1] + ' cm';
  }
  function finiture() {
    elF.innerHTML = '';
    PR[st.p].fin.forEach(function (f, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'fin'; b.setAttribute('aria-pressed', i === st.f); b.setAttribute('aria-label', f.nome); b.title = f.nome;
      b.style.backgroundImage = 'url(img/f-' + f.id + '.webp)'; b.addEventListener('click', function () { st.f = i; premi('.fin', i); api.finitura(); riassunto(); }); elF.appendChild(b);
    });
  }
  function profilo(i) { if (i === st.p) return; st.p = i; st.f = 0; premi('[data-profilo]', i); finiture(); api.profilo(); riassunto(); }
  $('[data-profilo]').forEach(function (b, i) { b.addEventListener('click', function () { profilo(i); }); });
  $('[data-formato]').forEach(function (b, i) { b.addEventListener('click', function () { st.m = i; premi('[data-formato]', i); api.formato(); riassunto(); }); });
  $('[data-parete]').forEach(function (b, i) { b.addEventListener('click', function () { st.w = i; premi('[data-parete]', i); hero.classList.toggle('scura', b.dataset.scura === '1'); hero.style.backgroundColor = b.dataset.parete; api.parete(b.dataset.parete); }); });
  $('[data-prova]').forEach(function (b) { b.addEventListener('click', function () { profilo(+b.dataset.prova); }); });
  var zb = uno('[data-angolo]'); zb.addEventListener('click', function () { var on = zb.getAttribute('aria-pressed') !== 'true'; zb.setAttribute('aria-pressed', on); zb.textContent = on ? 'Torna alla cornice' : 'Guarda l’angolo'; api.zoom(on); });
  finiture(); riassunto();

  /* ---------- grandezza naturale: si tara con una tessera (85,6 mm) ---------- */
  var tar = document.getElementById('taratura'), sala = uno('.naturale');
  if (tar) { var tara = function () { sala.style.setProperty('--mm', tar.value / 85.6 + 'px'); }; tar.addEventListener('input', tara); try { var v = localStorage.getItem('lucas-mm'); if (v) tar.value = v; } catch (e) {} tar.addEventListener('change', function () { try { localStorage.setItem('lucas-mm', tar.value); } catch (e) {} }); tara(); }

  /* ---------- scena ---------- */
  var gl = tela.getContext('webgl2', { antialias: true, alpha: false }); if (!gl || !window.Tre) { hero.classList.add('fermo'); return; }
  function rgb(x) { var n = parseInt(x.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255].map(function (v) { return Math.pow(v / 255, 2.2); }); }
  var VS = 'in vec3 a,n,u;uniform mat4 V,P;uniform float ex;out vec3 p,N,U;void main(){p=a;N=n;U=u;float l=floor(u.z);vec2 d=l==0.?vec2(0,-1):l==1.?vec2(1,0):l==2.?vec2(0,1):l==3.?vec2(-1,0):vec2(0);p.xy+=d*ex;p.z+=(l<4.?1.:0.)*ex*.35;gl_Position=P*V*vec4(p,1.);}';
  var FS = 'in vec3 p,N,U;uniform sampler2D t,g;uniform vec3 E,wall;uniform vec4 I;uniform float lu,alfa,ta;out vec4 o;' +
    'void main(){float l=floor(U.z+.001),q=fract(U.z+.001);vec3 v=normalize(E-p),n=normalize(N);vec3 L=normalize(vec3(-.5,.75,.72));' +
    'if(l<4.){vec3 c;float s=lu;if(q>.4){c=vec3(.72,.5,.29);c*=.9+.12*sin(p.z*90.+sin(p.x*20.)*2.);s=0.;}else c=pow(texture(t,vec2(U.x,U.y)).rgb,vec3(2.2));' +
    'float d=max(dot(n,L),0.);vec3 r=reflect(-v,n);float f=pow(max(dot(r,L),0.),24.)*s*.5+smoothstep(.4,.9,r.y)*s*.16;c=c*(.42+.95*d+.12*n.z)+vec3(1.,.97,.92)*f+wall*c*.12;o=vec4(pow(c,vec3(1./2.2)),1.);}' +
    'else{vec2 k=U.xy;float asp=I.x/I.y;float mb=.115*min(I.x,I.y);vec2 mm=k*I.xy;float e=min(min(mm.x,I.x-mm.x),min(mm.y,I.y-mm.y));' +
    'float om=smoothstep(0.,.34,mm.x)*smoothstep(0.,.42,I.y-mm.y)*smoothstep(0.,.12,I.x-mm.x);vec3 c=vec3(.94,.94,.925);' +
    'if(e>mb){vec2 w=(mm-mb)/(I.xy-2.*mb);float ar=(I.x-2.*mb)/(I.y-2.*mb);vec2 z=w-.5;if(ar<1.7778)z.x*=ar/1.7778;else z.y*=1.7778/ar;z=z*.98+.5;c=mix(pow(texture(g,vec2(z.x,1.-z.y)).rgb,vec3(2.2)),c,1.-ta);om=mix(om,1.,.55);}else if(e>mb-.035)c*=mm.x<I.x-mb&&mm.y>mb?.72:1.05;' +
    'c*=.42+.6*om;o=vec4(pow(c,vec3(1./2.2)),1.);}}';
  var FW = 'in vec3 p,N,U;uniform vec3 wall;uniform vec4 I;uniform float ex,H;out vec4 o;float bx(vec2 q,vec2 b){vec2 d=abs(q)-b;return length(max(d,0.))+min(max(d.x,d.y),0.);}' +
    'void main(){vec2 b=I.zw*.5;float d=bx(p.xy-vec2(.32,-.5)*H*3.2,b),e=bx(p.xy-vec2(.04,-.08),b);float s=(1.-smoothstep(-.2,.7+H*1.5,d))*.36*(1.-ex*.25)+(1.-smoothstep(0.,.2,e))*.3*(1.-min(ex,1.));' +
    'float lu=1.08-.05*length(p.xy-vec2(-2.5,3.));vec3 c=wall*max(lu,.5)*(1.-s);o=vec4(pow(c,vec3(1./2.2)),1.);}';
  var A, W; try { A = Tre.prog(gl, VS, FS); W = Tre.prog(gl, VS, FW); } catch (e) { console.error(e); hero.classList.add('fermo'); return; }

  function sezione(pr) { /* punti [mm da fuori, altezza mm] resi morbidi */
    var k = pr.w / pr.px, P = pr.top.map(function (q) { return [q[0] * k, (pr.base - q[1]) * k]; }), R = [], n = P.length;
    if (pr.piatto) return P;
    for (var i = 0; i < n - 1; i++) { var a = P[Math.max(i - 1, 0)], b = P[i], c = P[i + 1], d = P[Math.min(i + 2, n - 1)]; for (var j = 0; j < 4; j++) { var t = j / 4, f = function (x) { return .5 * (2 * b[x] + (c[x] - a[x]) * t + (2 * a[x] - 5 * b[x] + 4 * c[x] - d[x]) * t * t + (3 * b[x] - a[x] - 3 * c[x] + d[x]) * t * t * t); }; R.push([f(0), f(1)]); } }
    R.push(P[n - 1]); return R;
  }
  var forma = null, dim = [4, 3, 5, 4], alto = .2;
  function costruisci() {
    var pr = PR[st.p], S = sezione(pr), k = pr.w / pr.px, m = FORMATI[st.m], sc = 1 / 100, w = m[0] * 10, h = m[1] * 10, W2 = w / 2 + pr.w - 6, H2 = h / 2 + pr.w - 6, F = new Tre.Forma(), i, l;
    var lb = (pr.base - pr.lab) * k, xb = pr.bat * k; alto = Math.max.apply(null, S.map(function (q) { return q[1]; })) * sc;
    var nn = S.map(function (q, i) { var a = S[Math.max(i - 1, 0)], b = S[Math.min(i + 1, S.length - 1)], x = -(b[1] - a[1]), z = b[0] - a[0], g = Math.hypot(x, z) || 1; return [x / g, z / g]; });
    for (l = 0; l < 4; l++) {
      var P = function (o, z, f) { /* f = -1 / +1 estremi del lato */ var a = W2 - o, b = H2 - o; var q = l === 0 ? [f * a, -b] : l === 1 ? [a, f * b] : l === 2 ? [-f * a, b] : [-a, -f * b]; return [q[0] * sc, q[1] * sc, z * sc]; };
      var Nn = function (x) { var u = -x[0]; return l === 0 ? [0, u, x[1]] : l === 1 ? [-u, 0, x[1]] : l === 2 ? [0, -u, x[1]] : [u, 0, x[1]]; };
      var tw = 5.05 * pr.w, uv = function (o, f) { var L = (l % 2 ? H2 : W2) - o; return [f * L / tw + l * .37, .012 + .976 * o / pr.w, l]; };
      var Q = function (a, b, na, nb) { F.quad(P(a[0], a[1], -1), P(a[0], a[1], 1), P(b[0], b[1], 1), P(b[0], b[1], -1), [Nn(na), Nn(na), Nn(nb), Nn(nb)], [uv(a[0], -1), uv(a[0], 1), uv(b[0], 1), uv(b[0], -1)]); };
      Q([S[0][0], 0], S[0], [-1, 0], [-1, 0]);
      for (i = 0; i < S.length - 1; i++) Q(S[i], S[i + 1], nn[i], nn[i + 1]);
      var z = S[S.length - 1]; Q(z, [z[0], lb], [1, 0], [1, 0]);
      /* testate a 45 gradi: si vedono quando i lati si aprono */
      [-1, 1].forEach(function (f) { var c = Nn([0, 0]), e = l === 0 ? [f, 0, 0] : l === 1 ? [0, f, 0] : l === 2 ? [-f, 0, 0] : [0, -f, 0]; for (i = 0; i < S.length - 1; i++) { var a = S[i], b = S[i + 1], g = a[0] < xb ? 0 : lb; F.quad(P(a[0], g, f), P(b[0], g, f), P(b[0], b[1], f), P(a[0], a[1], f), e, [0, 0, l + .5]); } });
    }
    var x = (w / 2 + 2) * sc, y = (h / 2 + 2) * sc, zz = lb * sc * .8; F.quad([-x, -y, zz], [x, -y, zz], [x, y, zz], [-x, y, zz], [0, 0, 1], [[0, 0, 4], [1, 0, 4], [1, 1, 4], [0, 1, 4]]);
    dim = [2 * x, 2 * y, 2 * W2 * sc, 2 * H2 * sc]; if (forma) gl.deleteVertexArray(forma.o); forma = F.carica(gl);
  }
  var Mf = new Tre.Forma(); Mf.quad([-60, -40, 0], [60, -40, 0], [60, 40, 0], [-60, 40, 0], [0, 0, 1], [0, 0, 5]); var muro = Mf.carica(gl);

  var tex = {}, legno = null;
  function texture(id, poi) {
    if (tex[id]) { poi(tex[id]); return; }
    var im = new Image(); im.onload = function () { var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.MIRRORED_REPEAT); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); var an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      tex[id] = t; poi(t); }; im.src = 'img/f-' + id + '.webp';
  }
  /* il quadro è un video */
  var clip = ['pittura', 'tornio', 'pialla'], nc = 0, vd = document.createElement('video'), vt = gl.createTexture(), pronto = false; vd.muted = true; vd.loop = true; vd.playsInline = true; vd.preload = 'auto';
  gl.bindTexture(gl.TEXTURE_2D, vt); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([225, 225, 220, 255])); [['MIN_FILTER', 'LINEAR'], ['MAG_FILTER', 'LINEAR'], ['WRAP_S', 'CLAMP_TO_EDGE'], ['WRAP_T', 'CLAMP_TO_EDGE']].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, gl['TEXTURE_' + x[0]], gl[x[1]]); });
  function carta(src) { gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, vt); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src); }
  function monta() { pronto = false; var im = new Image(), k = nc; im.onload = function () { if (k === nc && !pronto) { carta(im); s.ta = 1; vai(); } }; im.src = 'video/' + clip[nc] + '.jpg'; if (!fermo) { vd.src = 'video/' + clip[nc] + '.mp4'; var q = vd.play(); q && q.catch(function () {}); } }
  vd.addEventListener('playing', function () { pronto = true; });
  var fermo = reduce, pb = uno('[data-ferma]'), s = { ex: reduce ? 0 : 1.7, z: 0, ta: 0, wall: rgb('#E3E8E8'), d: 1 }, mx = 0, my = 0, tx = 0, ty = 0, visto = true;
  function etichetta() { pb.textContent = fermo ? 'Avvia il video' : 'Ferma il video'; } etichetta();
  pb.addEventListener('click', function () { fermo = !fermo; if (fermo) vd.pause(); else if (vd.src) vd.play(); else monta(); etichetta(); });
  uno('[data-cambia]').addEventListener('click', function () { nc = (nc + 1) % clip.length; monta(); });
  function an(o, t, e) { if (reduce || !window.gsap) { Object.assign(s, o); vai(); } else gsap.to(s, Object.assign({ duration: t || .6, ease: e || 'power3.out', overwrite: 'auto' }, o)); }
  function vai() { if (reduce) requestAnimationFrame(disegna); }

  function disegna() {
    if (!forma || !legno) return; Tre.misura(tela, 1.75); var w = tela.width, h = tela.height, asp = w / h, str = stretto.matches; gl.viewport(0, 0, w, h); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
    var fv = .5, z = s.z, larg = str ? .8 : .5, altz = str ? .5 : .66, t2 = 2 * Math.tan(fv / 2), D = Math.max(s.dw / (t2 * asp * larg), s.dh / (t2 * altz));
    var an = .3 - mx * .5, al = .1 + my * .35, c0 = [0, 0, 0], ang = [-s.dw / 2 + (str ? .3 : .15), -s.dh / 2 + .25, alto * .5], c = c0.map(function (x, i) { return x + (ang[i] - x) * z; }); D = D + ((str ? 4.2 : 3.4) - D) * z; an += .5 * z; al += -.6 * z;
    var E = [c[0] - Math.sin(an) * Math.cos(al) * D, c[1] + Math.sin(al) * D, c[2] + Math.cos(an) * Math.cos(al) * D], V = Tre.guarda(E, c, [0, 1, 0]), P = Tre.lente(fv, asp, str ? 0 : .42, str ? -.3 : .02, .1, 200), I = [dim[0], dim[1], dim[2], dim[3]];
    [[W, muro], [A, forma]].forEach(function (x) { var q = x[0].u; gl.useProgram(x[0].p); gl.uniformMatrix4fv(q.V, false, V); gl.uniformMatrix4fv(q.P, false, P); gl.uniform1f(q.ex, s.ex); gl.uniform3fv(q.wall, s.wall); gl.uniform4fv(q.I, I);
      if (q.H) gl.uniform1f(q.H, alto + s.ex * .15); if (q.E) { gl.uniform3fv(q.E, E); gl.uniform1f(q.lu, PR[st.p].fin[st.f].lu); gl.uniform1f(q.ta, s.ta); gl.uniform1i(q.t, 0); gl.uniform1i(q.g, 1); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, vt); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, legno); }
      gl.bindVertexArray(x[1].o); gl.drawArrays(gl.TRIANGLES, 0, x[1].n); });
  }
  function giro() { mx += (tx - mx) * .06; my += (ty - my) * .06; if (visto) { if (pronto && !vd.paused && vd.readyState > 1) { carta(vd); s.ta = 1; } disegna(); } requestAnimationFrame(giro); }
  if (matchMedia('(pointer: fine)').matches) hero.addEventListener('pointermove', function (e) { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; });
  new IntersectionObserver(function (x) { visto = x[0].isIntersecting; if (!fermo && vd.src) { if (visto) { var q = vd.play(); q && q.catch(function () {}); } else vd.pause(); } }).observe(hero);

  function misure(anima) { var d0 = { dw: dim[2], dh: dim[3] }; if (anima) an(d0, .7); else Object.assign(s, d0); }
  var giroP = 0;
  api.profilo = function () { var g = ++giroP; texture(PR[st.p].fin[0].id, function (t) { if (g !== giroP) return; if (reduce || !window.gsap) { legno = t; costruisci(); misure(); vai(); return; }
    gsap.to(s, { ex: 1.3, duration: .26, ease: 'power2.out', overwrite: 'auto', onComplete: function () { if (g !== giroP) return; legno = t; costruisci(); misure(true); gsap.to(s, { ex: 0, duration: .7, ease: 'power3.out' }); } }); }); };
  api.finitura = function () { texture(PR[st.p].fin[st.f].id, function (t) { legno = t; vai(); }); };
  api.formato = function () { costruisci(); misure(true); vai(); };
  api.zoom = function (on) { an({ z: on ? 1 : 0 }, 1.1, 'power3.inOut'); };
  api.parete = function (c) { var a = s.wall.slice(), b = rgb(c); if (reduce || !window.gsap) { s.wall = b; vai(); return; } var o = { v: 0 }; gsap.to(o, { v: 1, duration: .5, onUpdate: function () { s.wall = a.map(function (x, i) { return x + (b[i] - x) * o.v; }); } }); };
  texture(PR[0].fin[0].id, function (t) { legno = t; costruisci(); misure(); hero.classList.add('vivo'); monta(); if (reduce) { disegna(); addEventListener('resize', disegna); } else { if (window.gsap) gsap.to(s, { ex: 0, duration: 1.5, delay: .25, ease: 'power3.inOut' }); else s.ex = 0; giro(); } });
})();
