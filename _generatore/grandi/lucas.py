from base import *
import json

def pl(s): return [[float(v) for v in q.split('@')][::-1] for q in s.split()]
def seq(x0, s): return [[x0 + i, float(v)] for i, v in enumerate(s.split())]
F = lambda id, nome, lu=.3: dict(id=id, cod=id.split('_')[1], nome=nome, lu=lu)
PROFILI = [
 dict(nome='Trento', cod='1028', w=43, px=79, mis='43 × 20', base=37.8, bat=67, lab=18.3, top=seq(1, '20.8 20.3 19.5 19.3 19.8 20.3 21.5 23 23.3 23.5 23.5 23.3 22.8 21.5 19.8 18 16 14.3 12.8 11.3 10 8.8 7.5 6.3 5.3 4.5 4 3 2.3 2 1.5 1 1 0 0 0 0 0 0 0 0 1 1.3 2 2.3 3 4 5 6 7.3 8 8 8 7.3 7.3 7.3 7.5 8.3 8.5 9 9.3 9.8 10 10 10 10 10 9.8 9.8 9.3 9 8.5 8.3 8.8 9.8 10.3 10.8 11.3 12.5'), fin=[F('1028_010', 'nero invecchiato'), F('1028_001', 'antracite')]),
 dict(nome='Napoli', cod='040', w=40, px=73, mis='40 × 20', base=36.8, bat=63, lab=11, top=pl('9@0 5.3@1 3.3@3 2.5@6 2@9 1.5@13 1.2@16 1@20 .4@25 0@32 0@48 .6@54 1.3@58 2.3@62 3.3@66 4.5@69 5@71 8.3@73'), fin=[F('040_301', 'rosso graffiato', .12), F('040_302', 'blu graffiato', .12), F('040_501', 'oro metallizzato', .7), F('040_505', 'verde acqua metallizzato', .6)]),
 dict(nome='Onda', cod='1208', w=72, px=130, mis='72 × 32', base=62, bat=115, lab=29.3, top=pl('35.5@0 24@3 14.5@9 9@15 5@21 2@29 0@37 0@48 1.8@54 5@60 12.3@72 17@82 19.5@93 19.4@96 18@103 14@110 12@116 12.4@119 16@124 24.8@129'), fin=[F('1208_513', 'stagno antico', .8), F('1208_510', 'stagno', .8)]),
 dict(nome='Maremma', cod='343', w=73.5, px=134, mis='73,5 × 25', base=44, bat=119, lab=9, top=pl('38@0 34.5@2 26.3@10 19.5@20 14.3@30 10@40 7@50 4.5@60 3@70 1.3@85 1@95 1@115 2@124 4.5@133'), fin=[F('343_120', 'oro pellicola', .7), F('343_128', 'argento', .8)]),
 dict(nome='Profilo 1030', cod='1030', w=63.5, px=116, mis='63,5 × 26', base=46.8, bat=99, lab=24.5, top=pl('30.3@0 32.4@5 34@13 32.5@19 26@27 16@36 6@45 1@51 0@54 0@59 1.4@64 5@71 10@77 8.6@80 8@82 9@85 12@90 13.5@95 13.5@101 12@106 11.3@109 12.6@112 16@116'), fin=[F('1030_002', 'bordeaux invecchiato'), F('1030_004', 'blu invecchiato'), F('1030_010', 'nero invecchiato')]),
 dict(nome='Sirmione', cod='1216', w=62, px=113, mis='62 × 30', base=54, bat=83, lab=33, top=pl('36@0 28@3 22@10 19.6@17 18.8@28 18.3@40 17.8@50 17@58 15@73 11.3@85 6@97 1.6@105 .4@108 2@111 6@113'), fin=[F('1216_001', 'blu', .25), F('1216_004', 'giallo', .25)]),
 dict(nome='Profilo 1103', cod='1103', w=58, px=105, mis='58 × 56', base=98.5, bat=88, lab=52, top=pl('44@0 32@2 22@5 14@9 7@13 2.5@18 1.3@22 1.3@29 6.3@32 18@36 25@40 30@44 37@52 40@58 42@64 42.8@72 42.8@80 41@88 38.8@95 38.8@101 42@105'), fin=[F('1103_880', 'nero e oro antichizzato', .3), F('1103_890', 'nero e argento antichizzato', .3)]),
 dict(nome='Milano', cod='340', w=40, px=73, mis='40 × 14', base=24.8, bat=63, lab=6.8, piatto=1, top=pl('1.2@0 .35@.4 0@1.2 0@20 0@40 0@60 0@71.8 .35@72.6 1.2@73'), fin=[F('340_005', 'radica di pioppo lucida', 1)]),
 dict(nome='Ferrara', cod='045', w=23, px=41, mis='23 × 18', base=29.4, bat=31, lab=13, top=pl('18@0 12@2 5@5 1.5@9 2.4@12 5.3@15 7@18.5 8@22 8.8@26 8.8@31 7.5@35 7.2@37 8.4@39 11@41'), fin=[F('045_201', 'blu e oro foglia invecchiato', .4), F('045_206', 'oro foglia', .5)]),
]
# radica e finiture lisce: la sezione disegnata in scala
def sez(p):
    k = p['w'] / p['px']; T = [(x * k, y * k) for x, y in p['top']]; b, l, x = p['base'] * k, p['lab'] * k, p['bat'] * k; W = p['w']
    pts = T + [(T[-1][0], l), (x, l), (x, b), (T[0][0], b)]
    d = 'M' + 'L'.join(f'{a:.1f} {c:.1f}' for a, c in pts) + 'Z'
    return f'<svg viewBox="0 0 {W} {b:.1f}" style="--w:{W};--h:{b:.1f}" aria-hidden="true"><path d="{d}"/></svg>'

CSS = OSSA + AGGIUNTE + """
:root{--font:'Hedvig Letters Sans',system-ui,sans-serif;--ink:#16211F;--bg:#fff;--focus:#C2371F;--gut:clamp(20px,4vw,64px);--max:1400px;--err:#B32012;--pino:#E9C78F;--rosso:#C2371F;--muro:#E3E8E8;--out:cubic-bezier(.23,1,.32,1)}
h1,h2,h3,.logo,.serif{font-family:'Hedvig Letters Serif',serif;font-weight:400;letter-spacing:-.02em}
h2{font-size:clamp(38px,5.6vw,88px);line-height:1}
h3{font-size:clamp(25px,2.3vw,34px)}
.btn{background:var(--ink);color:#fff;font-weight:400;border-radius:4px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--rosso)}}
.nav{top:0;left:0;right:0;height:76px;padding:0 var(--gut);mix-blend-mode:normal;background:linear-gradient(rgba(255,255,255,.95),rgba(255,255,255,.95));transition:background-color .2s}
.logo{font-size:27px}
#menu{background:#fff}#menu a{font-family:'Hedvig Letters Serif'}
.prova{position:relative;min-height:max(100svh,760px);background:var(--muro);padding:clamp(96px,13vh,130px) var(--gut) 28px;display:flex;overflow:hidden;transition:color .4s}
.prova.scura{color:#fff}
.prova canvas{position:absolute;inset:0;width:100%;height:100%}
.pannello{position:relative;width:min(430px,33vw);display:flex;flex-direction:column;gap:20px}
.prova h1{font-size:clamp(44px,5.1vw,84px);line-height:.98;margin-bottom:auto}
.gruppo>span{display:block;margin-bottom:9px;font-size:16px}
.profili{display:grid;grid-template-columns:repeat(9,1fr);gap:6px}
.profili button{height:52px;display:grid;place-items:center;border-radius:4px;background:rgba(255,255,255,.55);color:#16211F;transition:background-color .16s,transform .16s var(--out)}
.profili svg{width:auto;height:auto;max-width:78%;max-height:28px;fill:currentColor}
.profili button:active,.fin:active,.taglie button:active{transform:scale(.95)}
.profili button[aria-pressed=true]{background:#16211F;color:var(--pino)}
.scura .profili button[aria-pressed=true]{background:#fff;color:#16211F}
.finiture{display:flex;gap:8px;min-height:52px}
.fin{width:84px;height:52px;border-radius:4px;background-size:auto 100%;box-shadow:0 1px 3px rgba(0,0,0,.3);transition:transform .16s var(--out)}
.fin[aria-pressed=true]{outline:3px solid currentColor;outline-offset:3px}
.taglie{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center}
.taglie button{min-height:44px;padding:0 2px;border-bottom:2px solid transparent;transition:transform .16s var(--out)}
.taglie button[aria-pressed=true]{border-color:currentColor}
.taglie span{display:flex;gap:12px}.taglie .p{width:44px;height:44px;min-height:0;border-radius:50%;border:2px solid rgba(255,255,255,.9);box-shadow:0 0 0 1px rgba(0,0,0,.25)}
.taglie .p[aria-pressed=true]{outline:3px solid currentColor;outline-offset:3px;border-color:#fff}
.scelta{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center}
.scelta p{line-height:1.4}.scelta b{display:block;font-weight:400;font-size:21px;font-family:'Hedvig Letters Serif'}
.scelta b::first-letter{text-transform:uppercase}
.scura .btn{background:#fff;color:#16211F}
.vista{position:absolute;right:var(--gut);bottom:28px;display:flex;gap:8px;z-index:1}
.vista button{min-height:44px;padding:0 18px;border-radius:4px;background:#fff;color:#16211F}
.fermo .vista,.fermo canvas{display:none}
.casa{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.casa p.serif{grid-column:1/9;font-size:clamp(28px,3.7vw,58px);line-height:1.14}
.casa div{grid-column:9/13;align-self:end}
.naturale{background:var(--pino);--mm:3.78px}
.naturale .testa{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:30px clamp(30px,6vw,110px);align-items:end}
.tessera{display:flex;gap:24px;align-items:center;margin-top:44px;flex-wrap:wrap}
.tessera i{display:block;width:calc(var(--mm)*85.6);height:calc(var(--mm)*54);border-radius:calc(var(--mm)*3.2);border:2px dashed #16211F;flex:none}
.tessera div{flex:1 1 280px;max-width:430px}
input[type=range]{width:100%;height:44px;accent-color:#16211F}
.sezioni{display:flex;flex-wrap:wrap;gap:54px 46px;align-items:flex-end;margin-top:70px}
.sezioni li{display:grid;gap:12px;justify-items:start}
.sezioni svg{display:block;width:calc(var(--w)*var(--mm));height:calc(var(--h)*var(--mm));fill:#16211F}
.sezioni a{text-underline-offset:4px;min-height:44px;display:inline-flex;align-items:center}
.sezioni small{font-size:15.5px;display:block}
.sezioni strong{font-weight:400;font-family:'Hedvig Letters Serif';font-size:23px}
.legno{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(50px,7vw,110px) 24px;margin-top:80px}
.legno figure:nth-child(1){grid-column:1/9}.legno figure:nth-child(2){grid-column:9/13;align-self:end}.legno figure:nth-child(3){grid-column:4/13}
.legno figure:nth-child(2) .vid{aspect-ratio:4/5}
.legno figcaption{margin-top:18px;max-width:44ch}.legno h3{margin-bottom:6px}
.finite{overflow:hidden;padding-bottom:clamp(80px,10vw,150px)}
.finite .wrap{margin-bottom:56px}
.liste{display:grid;gap:10px}
.liste div{height:clamp(44px,6.4vw,96px);background-size:auto 100%;margin-inline:-12vw;box-shadow:0 10px 18px -8px rgba(0,0,0,.4)}
.patti{background:#16211F;color:#fff}
.patti dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:50px clamp(24px,4vw,70px);margin-top:70px}
.patti dt{font-family:'Hedvig Letters Serif';font-size:clamp(32px,3.6vw,56px);line-height:1.04;color:var(--pino)}
.patti dd{margin:16px 0 0;max-width:36ch;color:#DCE3E1}
input:not([type=range]),textarea,select{border:1.5px solid #8C9A97;border-radius:4px;background:#fff}
address{margin-top:28px;font-size:18px}
footer{padding:30px 0;font-size:15.5px;background:#16211F;color:#DCE3E1;border-top:1px solid #34423F}
@media (max-width:960px){
.nav{height:66px}
.prova{flex-direction:column;padding-top:86px;min-height:0;padding-bottom:36px}
.prova h1{font-size:12.4vw;margin:0}
.prova canvas{top:0;height:calc(86px + 122vw);bottom:auto;-webkit-mask:linear-gradient(#000 84%,transparent);mask:linear-gradient(#000 84%,transparent)}
.prova .pannello{width:100%;gap:22px}.prova h1{margin-bottom:98vw}
.vista{top:calc(86px + 27vw + 80vw);bottom:auto;right:var(--gut);left:var(--gut);justify-content:center}.vista button{padding:0 13px;font-size:15.5px}
.profili{grid-template-columns:repeat(5,1fr)}
.fin{flex:1;width:auto}
.casa p.serif,.casa div{grid-column:1/-1}
.naturale .testa,.patti dl{grid-template-columns:minmax(0,1fr)}
.legno figure:nth-child(n){grid-column:1/-1}
.sezioni{gap:44px 30px}
}
@media (max-width:1140px){.calmo .nav nav a:first-child{display:none}}
"""

prof = ''.join(f'<button type="button" data-profilo aria-pressed="{"true" if i == 0 else "false"}" aria-label="{p["nome"]}, {p["mis"]} mm" title="{p["nome"]}">{sez(p)}</button>' for i, p in enumerate(PROFILI))
sezioni = ''.join(f'<li>{sez(p)}<div><strong>{p["nome"]}</strong><small>{p["mis"]} mm, codice {p["cod"]}</small><a href="#prova" data-prova="{i}">Provalo sulla cornice</a></div></li>' for i, p in enumerate(PROFILI))
MURI = [('#E3E8E8', 'grigio chiaro', 0), ('#C9B7A2', 'sabbia', 0), ('#2F5A50', 'verde', 1), ('#8E2F22', 'rosso mattone', 1)]
muri = ''.join(f'<button type="button" class="p" data-parete="{c}" data-scura="{s}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Parete {n}" style="background:{c}"></button>' for i, (c, n, s) in enumerate(MURI))
strisce = ''.join(f'<div style="background-image:url(img/f-{k}.webp)" data-striscia></div>' for k in ('040_301', '1028_010', '343_120', '1216_001', '1103_880', '340_005', '1030_002'))
def fig(v, t, p): return f'<figure>{video(f"video/{v}.mp4", f"video/{v}.jpg")}<figcaption><h3>{t}</h3><p>{p}</p></figcaption></figure>'
scelta = '<div class="field"><label for="cornice">Cornice scelta</label><input id="cornice" name="cornice" type="text"></div>'
items = [('#prova', 'Prova la cornice'), ('#sezioni', 'Profili'), ('#legno', 'Lavorazione'), ('#condizioni', 'Condizioni')]
JP = json.dumps([{k: v for k, v in p.items()} for p in PROFILI], ensure_ascii=False)

html = head(title='Lucas Moulding, aste in legno per cornici | Certaldo', desc='Aste in legno per cornici, contemporanee e classiche. Provate profili e finiture su una cornice in 3D e chiedete il campione gratuito. Certaldo (Firenze).', theme='#16211F', letter='L',
 fonts='family=Hedvig+Letters+Serif:opsz@12..24&family=Hedvig+Letters+Sans', css=CSS, js=('../shared/js/tre.js', 'sito.js'),
 ld={'@type': 'Organization', 'name': 'Lucas Moulding Srl', 'telephone': '+39 0571 665039', 'email': 'lucas@lucasmoulding.it', 'vatID': 'IT00852140524', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via della Città 200, loc. Steccaia', 'postalCode': '50052', 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'addressCountry': 'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav(items, 'Chiedi un campione', '0571 665039', 'Lucas Moulding')}
<main id="main">
<section class="prova" id="prova"><canvas aria-hidden="true"></canvas>
<div class="pannello"><h1 data-intro>La cornice si sceglie provandola</h1>
<div class="gruppo" role="group" aria-label="Profilo"><span>Profilo</span><div class="profili">{prof}</div></div>
<div class="gruppo" role="group" aria-label="Finitura"><span>Finitura</span><div class="finiture" data-finiture></div></div>
<div class="taglie" role="group" aria-label="Formato e colore della parete"><button type="button" data-formato aria-pressed="true">40 × 30 cm</button><button type="button" data-formato aria-pressed="false">70 × 50 cm</button><button type="button" data-formato aria-pressed="false">100 × 70 cm</button><span>{muri}</span></div>
<div class="scelta"><p data-scelta aria-live="polite"></p><a class="btn" href="#contatti">Chiedi questo campione</a></div></div>
<div class="vista"><button type="button" data-angolo aria-pressed="false">Guarda l’angolo</button><button type="button" data-cambia>Cambia quadro</button><button type="button" data-ferma>Ferma il video</button></div>
</section>
<section class="pad"><div class="wrap casa"><p class="serif" data-bright>Produciamo aste in legno per cornici a Certaldo. La collezione è soprattutto contemporanea, con una piccola parte dedicata alla tradizione.</p><div><p>Lavoriamo legno europeo, come il pino scandinavo, e legni africani come ayous e ramin. Il catalogo conta oltre settanta profili e più di trecento finiture, dall’oro alle tinte graffiate a mano.</p></div></div></section>
<section class="naturale pad" id="sezioni"><div class="wrap"><div class="testa"><h2 data-split>Nove profili a grandezza naturale</h2><p>Appoggiate allo schermo una tessera, per esempio il bancomat, e spostate il cursore finché il rettangolo coincide. Da quel momento le sezioni sono in scala 1:1.</p></div>
<div class="tessera"><i aria-hidden="true"></i><div><label for="taratura">Dimensione della tessera sullo schermo</label><input id="taratura" type="range" min="230" max="560" step="1" value="324"></div></div>
<ul class="sezioni">{sezioni}</ul></div></section>
<section class="pad" id="legno"><div class="wrap"><h2 data-split>Dal tronco al filo della cornice</h2>
<div class="legno">{fig('pialla', 'Profilatura', 'La macchina scava la sagoma lungo tutta l’asta, sempre identica.')}{fig('levigatura', 'Levigatura', 'La superficie si prepara a mano prima della finitura.')}{fig('legno', 'Selezione', 'Legno stagionato, scelto per venatura e stabilità.')}</div></div></section>
<section class="finite"><div class="wrap two even"><h2 data-split>Graffiate, dorate, antichizzate</h2><p style="align-self:end;max-width:46ch">Sono le nostre finiture fotografate da vicino. Dal vero cambiano con la luce: per questo il campione è gratuito.</p></div><div class="liste" aria-hidden="true">{strisce}</div></section>
<section class="patti pad" id="condizioni"><div class="wrap"><h2 data-split>Come lavoriamo con corniciai e distributori</h2>
<dl><div><dt>Campione gratuito</dt><dd>Lo chiedete dal sito con il preventivo. Confermiamo la richiesta di solito entro 24 ore.</dd></div><div><dt>Da 7 a 30 giorni</dt><dd>È il tempo per preparare l’ordine, più il trasporto. Dipende da profilo, finitura e quantità.</dd></div><div><dt>Nessun minimo</dt><dd>Vale per gli articoli a magazzino. Per le produzioni dedicate concordiamo insieme i metri e i colori.</dd></div></dl></div></section>
<section class="pad" id="contatti"><div class="wrap two"><div><h2 data-split>Vi mandiamo il campione</h2><address>Lucas Moulding Srl<br>Via della Città 200, località Steccaia<br>50052 Certaldo (FI)<br><a href="tel:+390571665039">0571 665039</a><br><a href="mailto:lucas@lucasmoulding.it">lucas@lucasmoulding.it</a><br><a href="https://www.google.com/maps/search/?api=1&query=Lucas+Moulding+Certaldo" target="_blank" rel="noopener">Come arrivare</a></address><p style="margin-top:22px">Rispondiamo in italiano, tedesco e inglese.</p></div>
{form('lucas@lucasmoulding.it', 'Richiesta campione dal sito', 'Indirizzo di spedizione e quantità prevista', 'Chiedi il campione', scelta)}</div></section>
</main>
<footer><div class="wrap"><span>Lucas Moulding Srl, P. IVA 00852140524</span><span>Via della Città 200, 50052 Certaldo (FI)</span></div></footer>
<script>window.PROFILI={JP}</script>
<script>addEventListener('load',function(){{if(!window.ScrollTrigger||matchMedia('(prefers-reduced-motion: reduce)').matches)return;document.querySelectorAll('[data-striscia]').forEach(function(e,i){{gsap.fromTo(e,{{xPercent:i%2?-6:6}},{{xPercent:i%2?6:-6,ease:'none',scrollTrigger:{{trigger:e.parentNode,start:'top bottom',end:'bottom top',scrub:true}}}})}})}})</script>
</body></html>"""
write('lucas-moulding/index.html', html)
