/* Galigani Filtri. Il filtro si trascina attraverso il liquido: a sinistra torbido, a destra limpido.
   Il titolo è lo stesso testo in due colori, tagliato nel punto in cui passa il filtro.
   Senza WebGL2, senza JavaScript o con "riduci movimento" resta un fondo fermo con lo stesso taglio. */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-filtro]'), tela = d.querySelector('canvas'), pomo = d.querySelector('[data-pomo]'), barra = d.querySelector('.nav');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 80); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Conto dei fanghi: dal 6% di secco al 30% in uscita dalla pressa */
  var q = d.querySelector('[data-kg]'), s0 = d.querySelector('[data-secco]');
  function num(n) { return Math.round(n).toLocaleString('it-IT'); }
  function conto() {
    var kg = +q.value, p = +s0.value / 100, r = kg * p / .30;
    d.querySelector('[data-o-kg]').textContent = num(kg) + ' kg'; d.querySelector('[data-o-secco]').textContent = String(s0.value).replace('.', ',') + '%';
    d.querySelector('[data-r]').textContent = num(r) + ' kg'; d.querySelector('[data-acqua]').textContent = num(kg - r) + ' litri';
    d.querySelector('[data-quadro]').style.transform = 'scale(' + Math.sqrt(p / .30) + ')';
  }
  q.addEventListener('input', conto); s0.addEventListener('input', conto); conto();

  var x = .56, base = .56, p = 0;
  function metti() { hero.style.setProperty('--x', (x * 100).toFixed(2) + '%'); pomo.setAttribute('aria-valuenow', Math.round((1 - base) * 100)); }
  function vai(v) { base = Math.max(.05, Math.min(.95, v)); if (!gl) { x = base; metti(); } }
  var gl = !reduce && window.gsap && window.Tre && tela.getContext('webgl2', { antialias: false });
  hero.classList.add('pronto');

  var presa = false;
  function muovi(e) { var r = hero.querySelector('.scena').getBoundingClientRect(); vai((e.clientX - r.left) / r.width); }
  pomo.addEventListener('pointerdown', function (e) { presa = true; pomo.setPointerCapture(e.pointerId); if (window.gsap) gsap.killTweensOf(avvio); });
  pomo.addEventListener('pointermove', function (e) { if (presa) muovi(e); });
  ['pointerup', 'pointercancel'].forEach(function (k) { pomo.addEventListener(k, function () { presa = false; }); });
  pomo.addEventListener('keydown', function (e) { var k = { ArrowLeft: -.04, ArrowRight: .04, PageDown: -.2, PageUp: .2 }[e.key]; if (k) { e.preventDefault(); vai(base + k); } });
  var avvio = { v: 1.12 };
  metti();
  if (!gl) return;

  var VS = 'in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = `uniform vec2 R;uniform float X,T,W,U;uniform vec2 M;out vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
mat2 r2=mat2(.8,.6,-.6,.8);
float f4(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=r2*p*2.03+7.1;a*=.5;}return s;}
float fango(vec2 p){vec2 q=vec2(f4(p+vec2(-T*.10,0.)),f4(p+vec2(4.2-T*.07,1.3)));return f4(p*1.1+q*2.1+vec2(-T*.13,T*.015));}
float cau(vec2 p){                        /* riflessi d'acqua sul fondo */
  float t=T*.55+23.;vec2 i=p;float c=1.;
  for(int k=0;k<5;k++){float s=t*(1.-3.5/float(k+1));i=p+vec2(cos(s-i.x)+sin(s+i.y),sin(s-i.y)+cos(s+i.x));c+=1./length(vec2(p.x/(sin(i.x+s)/.005),p.y/(cos(i.y+s)/.005)));}
  c/=5.;c=1.17-pow(c,1.4);return clamp(pow(abs(c),8.),0.,1.);}
void main(){
  vec2 g=gl_FragCoord.xy/R.y;float asp=R.x/R.y,fx=X*asp,dx=g.x-fx,hw=W*.5;
  vec3 c;
  if(dx<-hw){
    vec2 p=g*vec2(2.2,2.6);vec2 m=(g-M);float sp=exp(-dot(m,m)*9.);p+=m*sp*.9;
    float v=fango(p),e=.035,vx=fango(p+vec2(e,0.)),vy=fango(p+vec2(0.,e));
    vec3 N=normalize(vec3((v-vx)/e*.55,(v-vy)/e*.55,1.));
    c=mix(vec3(.13,.085,.02),vec3(.52,.36,.05),smoothstep(.25,.62,v));c=mix(c,vec3(.93,.72,.08),smoothstep(.56,.80,v));
    vec3 L=normalize(vec3(-.5,.7,.6));c*=.62+.62*max(dot(N,L),0.);c+=vec3(1.,.92,.6)*pow(max(dot(reflect(-L,N),vec3(0.,0.,1.)),0.),26.)*.55;
    vec2 k=g*vec2(46.,46.)+vec2(-T*2.2,0.)+vec2(v*9.);vec2 ci=floor(k),cf=fract(k)-.5;float a=h(ci);c*=1.-.7*step(.86,a)*smoothstep(.36*a,.12*a,length(cf-(vec2(h(ci+3.),h(ci+9.))-.5)*.5));
    c=mix(c,vec3(.10,.065,.02),smoothstep(.16,.0,-dx-hw-.035*n(g*vec2(3.,16.)))*.85);              /* il panello che si forma sulla tela */
  } else if(dx>hw){
    float l=dx-hw;vec2 p=mod(g*5.2+vec2(-T*.30,0.),6.2831)-250.;float k=cau(p),k2=0.;
    c=mix(vec3(.60,.845,.945),vec3(.80,.94,.985),g.y);c=mix(c,vec3(1.),clamp(k*.55+k2*.22,0.,1.)*.75);
    float s=n(vec2(l*5.-T*1.9,g.y*48.))*exp(-l*3.2);c=mix(c,vec3(.93,.985,1.),smoothstep(.45,.9,s)*.7);
    c-=vec3(.16,.07,.03)*exp(-l*16.);
  } else {
    float u=(dx+hw)/W,np=7.,i=floor(u*np),f=fract(u*np);float b=abs(f-.5)*2.;                       /* il pacco di piastre visto di taglio */
    float y=g.y*26.,rg=.5+.5*sin(y*6.2831*.5+i*1.57);
    c=vec3(.95,.96,.955)*(.60+.40*sqrt(max(0.,1.-b*b)));c*=.93+.07*rg;
    float gi=smoothstep(.80,.97,b);vec3 sc=mix(vec3(.33,.22,.03),vec3(.66,.84,.90),smoothstep(.1,.85,u+(n(vec2(g.y*8.,i+T*.3))-.5)*.35));c=mix(c,sc,gi);
    float es=step(u,1./np*.0)+0.;c=mix(c,vec3(1.,.87,0.)*(.78+.3*sqrt(max(0.,1.-b*b))),step(i,.5)+step(np-1.5,i));
  }
  o=vec4(clamp(c,0.,1.),1.);}`;
  var G; try { G = Tre.prog(gl, VS, FS); } catch (e) { gl = null; metti(); return; }
  var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.useProgram(G.p);
  var vivo = true, m = [.3, .5], mt = [.3, .5];
  hero.classList.add('vivo'); ScrollTrigger.refresh();
  gsap.to(avvio, { v: 0, duration: 2, ease: 'power3.inOut', delay: .25 });
  ScrollTrigger.create({ trigger: hero, start: 'top top', end: 'bottom bottom', onUpdate: function (t) { p = t.progress; } });
  addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') mt = [e.clientX / innerHeight, 1 - e.clientY / innerHeight]; });
  gsap.ticker.add(function (t) {
    if (!vivo) return;
    var goal = base + avvio.v * (1.1 - base); goal += (-.14 - goal) * Math.min(1, p / .9); x += (goal - x) * (presa ? .35 : .14); metti();
    m[0] += (mt[0] - m[0]) * .08; m[1] += (mt[1] - m[1]) * .08;
    Tre.misura(tela, innerWidth < 800 ? 1.5 : 1.15); gl.viewport(0, 0, tela.width, tela.height);
    gl.uniform2f(G.u.R, tela.width, tela.height); gl.uniform1f(G.u.X, x); gl.uniform1f(G.u.T, t); gl.uniform1f(G.u.W, innerWidth < 800 ? .075 : .15); gl.uniform2f(G.u.M, m[0], m[1]);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  });
  new IntersectionObserver(function (e) { vivo = e[0].isIntersecting; }).observe(tela);
})();
