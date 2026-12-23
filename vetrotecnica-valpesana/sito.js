/* Vetrotecnica Valpesana. Una lastra di vetro segue il puntatore davanti alla vista e al titolo: trasparente, satinata, solare o di sicurezza.
   Quella di sicurezza si può colpire: si crepa, ma resta su.
   Senza WebGL2, senza JavaScript o con "riduci movimento" restano la foto e il titolo. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-vetro]'), tela = hero.querySelector('canvas'), foto = hero.querySelector('img'), barra = d.querySelector('.nav'), h1 = hero.querySelector('h1'), testo = hero.querySelector('[data-testo]');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 74); }
  addEventListener('scroll', su, { passive: true }); su();
  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: false }); if (!gl) return;

  var VS = 'in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = `uniform vec2 R;uniform sampler2D S;uniform vec3 C,Q;uniform vec2 B;uniform vec4 K;uniform vec4 I[4];uniform float T;out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float asp;
vec3 vista(vec2 g,float l){return textureLod(S,vec2(g.x/asp,g.y),l).rgb;}
vec3 sfoca(vec2 g,float r){vec3 s=vec3(0.);float j=h(gl_FragCoord.xy)*6.28;for(int i=0;i<14;i++){float f=(float(i)+.5)/14.,a=float(i)*2.4+j;s+=vista(g+vec2(cos(a),sin(a))*sqrt(f)*r,3.2);}return s/14.;}
/* K: pesi trasparente, satinato, solare, sicurezza. C: centro e distanza. Q: rotazioni. B: mezze misure */
mat3 M;
bool lastra(vec2 g,float z,out vec2 l){   /* raggio dall'occhio al piano della lastra, spostato di z lungo la sua normale */
  vec3 O=vec3(asp*.5,.5,2.6),D=normalize(vec3(g,0.)-O),n3=M*vec3(0.,0.,1.),c=C+n3*z;float t=dot(c-O,n3)/dot(D,n3);vec3 p=transpose(M)*(O+D*t-c);l=p.xy;return abs(l.x)<B.x&&abs(l.y)<B.y;}
float crepa(vec2 l,vec4 im,out vec2 gd,out float cen){
  gd=vec2(0.);cen=0.;if(im.w<=0.)return 0.;vec2 v=l-im.xy;float r=length(v),a=atan(v.y,v.x),e=im.w,s=im.z,m=0.;
  float N=15.,w=a/6.2831853*N+((n(vec2(r*5.,s))-.5)*.30+(n(vec2(r*26.,s+floor(a*2.4)))-.5)*.10)*smoothstep(0.,.25,r),k=floor(w),f=w-k,off=.5+(h(vec2(mod(k,N),s))-.5)*.7;
  float R1=e*(.35+.75*h(vec2(mod(k,N),s+4.)));float dl=abs(f-off)*6.2831853*r/N;
  float w1=.0010+.0011*smoothstep(.4,.0,r);m=smoothstep(w1+.0014,w1*.3,dl)*step(r,R1)*step(.012,r);
  float lr=log(max(r,.004)/.016)/.62+(h(vec2(mod(k,N),s+9.))-.5)*.65,kr=floor(lr),dr=abs(fract(lr)-.5)*.62*r;       /* anelli spezzati tra i raggi */
  float pr=step(.42,h(vec2(mod(k,N)+kr*17.,s+2.)));m=max(m,smoothstep(w1+.0014,w1*.3,dr)*pr*step(r,min(R1,e*.42))*step(.012,r));
  cen=smoothstep(.030,.006,r+(n(v*160.)-.5)*.016)*step(.001,e);
  gd=vec2(h(vec2(mod(k,N)+kr*5.,s+1.))-.5,h(vec2(mod(k,N)+kr*5.,s+6.))-.5)*smoothstep(R1,0.,r);return m;}
void main(){
  asp=R.x/R.y;vec2 g=gl_FragCoord.xy/R.y;
  float cy=cos(Q.y),sy=sin(Q.y),cx=cos(Q.x),sx=sin(Q.x),cz=cos(Q.z),sz=sin(Q.z);
  M=mat3(cy,0.,-sy,0.,1.,0.,sy,0.,cy)*mat3(1.,0.,0.,0.,cx,sx,0.,-sx,cx)*mat3(cz,sz,0.,-sz,cz,0.,0.,0.,1.);
  float th=mix(.017,.034,K.w);vec2 l,b;bool F=lastra(g,th*.5,l),P=lastra(g,-th*.5,b);
  vec3 c=vista(g,0.);
  /* ombra della lastra sulla scena */
  vec2 ls;lastra(g+vec2(.02,.035),0.,ls);vec2 q=abs(ls)-B;float ds=length(max(q,0.))+min(max(q.x,q.y),0.);c*=1.-.20*smoothstep(.05,-.05,ds);
  if(F||P){
    if(F){
      vec2 m=B-abs(l);float ed=min(m.x,m.y);vec2 dirE=m.x<m.y?vec2(sign(l.x),0.):vec2(0.,sign(l.y));
      vec3 N=M*vec3(0.,0.,1.);float bis=smoothstep(.020,.0,ed);                                       /* bisello lucido */
      vec2 rif=N.xy*.045+dirE*bis*-.055;
      vec3 V=normalize(vec3(g,0.)-vec3(asp*.5,.5,2.6));vec3 Rr=reflect(V,normalize(N+vec3(dirE*bis*.7,0.)));
      vec2 gd=vec2(0.);float cr=0.,cen=0.;
      if(K.w>.01)for(int i=0;i<4;i++){vec2 gg;float ce;cr=max(cr,crepa(l,I[i],gg,ce));gd+=gg;cen=max(cen,ce);}
      vec3 v0=vista(g+rif+gd*.020*K.w,0.);
      vec3 v=v0*vec3(.90,.965,.945);                                                                 /* leggera tinta verde del vetro */
      if(K.y>.01){vec3 s=sfoca(g+rif,.060);s=mix(s,vec3(dot(s,vec3(.33))),.12)*.90+.115;s+=(h(gl_FragCoord.xy*.71)-.5)*.022;v=mix(v,s,K.y);}
      if(K.z>.01){vec3 s=v0*vec3(.30,.40,.46)+vec3(.0,.012,.02);vec3 ri=vista(vec2(asp-g.x+Rr.x*.9,.98-abs(fract(g.y*.38+Rr.y*.3)-.5)*.5),4.5);s+=ri*vec3(.20,.27,.33);v=mix(v,s,K.z);}
      float w=Rr.x*1.6+g.x*.55+g.y*.42+Q.y*2.;float st=smoothstep(.10,.16,abs(fract(w*.8)-.5))*0.+smoothstep(.055,.045,abs(fract(w*.85+.1)-.5))+.6*smoothstep(.014,.008,abs(fract(w*.85+.1)-.585));
      v+=vec3(.92,1.,.98)*st*mix(.085,.035,K.y)*(1.+K.z*.6);v+=vec3(.045,.05,.05)*(1.-K.y);
      vec3 ve=mix(vec3(.10,.42,.35),vec3(.55,.90,.80),smoothstep(-.4,.9,Rr.y+dirE.y*.6));
      v=mix(v,v*vec3(.62,.86,.79)+ve*.20,bis*.75);
      v=mix(v,vec3(.80,1.,.94),smoothstep(.0030,.0008,ed)*.85);
      float x=K.w*cr;v=mix(v,vec3(.93,.99,.97),x*.80);v*=1.-.20*K.w*cen;v=mix(v,vec3(.96,1.,.99)*(.70+.3*h(floor(l*420.))),K.w*cen*.9);
      if(K.w>.01){float lam=smoothstep(.0010,.0,abs(ed-.0085))+smoothstep(.0010,.0,abs(ed-.0150));v=mix(v,vec3(.85,1.,.95),lam*.4*K.w);}
      c=v;
    } else {                                                                                        /* il fianco della lastra: vetro visto di taglio */
      vec2 m=abs(b)-B+.0;float u=clamp((min(B.x-abs(b.x),B.y-abs(b.y)))/th*2.2,0.,1.);
      vec3 v=mix(vec3(.05,.30,.25),vec3(.36,.78,.66),u);v+=.35*vista(g+vec2(.05,.02),4.)*vec3(.6,1.,.9);
      if(K.w>.01)v=mix(v,vec3(.90,1.,.97),K.w*smoothstep(.16,.10,abs(abs(u-.5)-.17)));
      c=v;
    }
  }
  o=vec4(clamp(c,0.,1.),1.);}`;
  var G; try { G = Tre.prog(gl, VS, FS); } catch (e) { return; }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.useProgram(G.p);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.MIRRORED_REPEAT], [gl.TEXTURE_WRAP_T, gl.MIRRORED_REPEAT]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });

  /* La scena dietro il vetro: foto e titolo nello stesso disegno, così il vetro piega anche le lettere */
  var foglio = d.createElement('canvas'), ctx = foglio.getContext('2d');
  function scena() {
    var cw = tela.clientWidth, ch = tela.clientHeight, k = Math.min(Math.min(devicePixelRatio || 1, 2), 2400 / cw), w = foglio.width = Math.round(cw * k), h = foglio.height = Math.round(ch * k);
    var s = Math.max(w / foto.naturalWidth, h / foto.naturalHeight), iw = foto.naturalWidth * s, ih = foto.naturalHeight * s; ctx.drawImage(foto, (w - iw) * .5, (h - ih) * .08, iw, ih);
    var q = getComputedStyle(h1), f = parseFloat(q.fontSize) * k, r0 = hero.getBoundingClientRect(); ctx.fillStyle = '#0a2622'; ctx.font = q.fontWeight + ' ' + f + 'px "Instrument Sans",Arial'; if ('letterSpacing' in ctx) ctx.letterSpacing = parseFloat(q.letterSpacing) * k + 'px';
    [].forEach.call(h1.children, function (e) { var r = e.getBoundingClientRect(), m = ctx.measureText(e.textContent), a = m.fontBoundingBoxAscent || f * .97, b = m.fontBoundingBoxDescent || f * .25; ctx.fillText(e.textContent.trim(), (r.left - r0.left) * k, (r.top - r0.top + r.height / 2) * k + (a - b) / 2); });
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, foglio); gl.generateMipmap(gl.TEXTURE_2D);
  }
  var tipo = 0, K = [1, 0, 0, 0], colpi = [], tocco = false, vivo = true, P = null, Vx = 0, Vy = 0, meta = null, giu = null;
  var DICO = ['Trasparente: luce piena, e la vista resta vostra.', 'Satinato: passa la luce, non gli sguardi.', 'Solare: respinge il calore, la stanza resta fresca.', 'Di sicurezza: provate a colpirlo. Si crepa, ma resta in piedi.'];
  var btn = [].slice.call(hero.querySelectorAll('[data-v]'));
  btn.forEach(function (b) { b.addEventListener('click', function () { tipo = +b.dataset.v; btn.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); testo.textContent = DICO[tipo]; if (tipo === 3) { colpi = []; } }); });
  function pos(e) { var r = tela.getBoundingClientRect(); return [(e.clientX - r.left) / r.height, 1 - (e.clientY - r.top) / r.height]; }
  hero.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse' && !e.target.closest('.banco')) { meta = pos(e); tocco = true; } });
  tela.addEventListener('pointerdown', function (e) { giu = [e.clientX, e.clientY]; });
  tela.addEventListener('click', function (e) {
    var p = pos(e); if (tipo !== 3 || !P) { if (e.pointerType !== 'mouse') meta = p; return; }
    var x = p[0] - P[0], y = p[1] - P[1], m = misure(); if (Math.abs(x) > m[0] || Math.abs(y) > m[1]) { meta = p; return; }
    colpi.push({ x: x, y: y, s: Math.random() * 90 + 1, e: 0 }); if (colpi.length > 4) colpi.shift(); gsap.to(colpi[colpi.length - 1], { e: .62, duration: .34, ease: 'expo.out' }); scossa = 1;
  });
  tela.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse' && e.isPrimary && giu) meta = pos(e); });
  var scossa = 0;
  function misure() { var a = tela.clientWidth / tela.clientHeight; return a < .8 ? [a * .30, .20] : [Math.min(.27, a * .2), .31]; }
  function avvia() {
    scena(); hero.classList.add('vivo'); var w0 = innerWidth, h0 = tela.clientHeight;
    addEventListener('resize', function () { if (innerWidth !== w0 || tela.clientHeight !== h0) { w0 = innerWidth; h0 = tela.clientHeight; scena(); } });
    gsap.ticker.add(function (t, dt) {
      if (!vivo) return; dt = Math.min(dt, 50) / 1000; var a = tela.clientWidth / tela.clientHeight, m = misure(), tel = a < .8;
      var x = tel ? a * .64 : a * .635, y = tel ? .60 : .555; if (meta) { x = meta[0]; y = meta[1]; } else { x += Math.sin(t * .5) * (tel ? .05 : .09); y += Math.cos(t * .37) * .02; }
      x = Math.max(m[0] * .55, Math.min(a - m[0] * .55, x)); y = Math.max(m[1] * .75, Math.min(1 - m[1] * .75, y)); if (!P) P = [a + .5, y];
      var k = 34, c = 9.5; if (tipo === 3 && colpi.length) k = 16; Vx += ((x - P[0]) * k - Vx * c) * dt; Vy += ((y - P[1]) * k - Vy * c) * dt; P[0] += Vx * dt; P[1] += Vy * dt; scossa *= Math.exp(-dt * 7);
      for (var i = 0; i < 4; i++) K[i] += ((i === tipo ? 1 : 0) - K[i]) * (1 - Math.exp(-dt * 7));
      Tre.misura(tela, 1.5); gl.viewport(0, 0, tela.width, tela.height);
      gl.uniform2f(G.u.R, tela.width, tela.height); gl.uniform1f(G.u.T, t); gl.uniform3f(G.u.C, P[0], P[1], .10); gl.uniform2f(G.u.B, m[0], m[1]); gl.uniform4fv(G.u.K, K);
      gl.uniform3f(G.u.Q, Math.max(-.35, Math.min(.35, -Vy * .16)) + .06 + scossa * Math.sin(t * 60) * .012, Math.max(-.6, Math.min(.6, Vx * .20)) - .34 + Math.sin(t * .6) * .05, scossa * Math.sin(t * 47) * .01);
      var f = new Float32Array(16); colpi.forEach(function (q, i) { f.set([q.x, q.y, q.s, q.e], i * 4); }); gl.uniform4fv(G.u.I, f); gl.drawArrays(gl.TRIANGLES, 0, 3);
    });
    new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
  }
  var pronto = Promise.all([d.fonts && d.fonts.load ? d.fonts.load('500 100px "Instrument Sans"') : 0, foto.decode ? foto.decode() : 0]); pronto.then(avvia, avvia);
})();
