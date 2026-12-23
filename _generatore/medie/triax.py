"""Triax: macchine per il ferro da cemento armato e segatrici da cantiere.
Direzione: i colori veri delle macchine (verde officina, arancio) su un grigio cemento chiaro, titoli stretti da targhetta.
Momento forte: una barra d'armatura vera attraversa lo schermo, cresce con il diametro scelto e indica la macchina."""
from comune import *

# tipo, nome, famiglia, foto, diametri massimi per acciaio R55/R65/R85, potenza, peso (schede ufficiali)
M = [('mecc','SX32',[(30,28,24)],'3','180'),('mecc','SX36',[(32,30,26)],'4','190'),('mecc','SX38',[(34,32,28)],'5,5','250'),('mecc','SX42',[(38,34,30)],'5,5','300'),('mecc','SX52',[(44,40,36)],'7,5','330'),
 ('idr','SX22HD',[(20,20,18)],'2','75'),('idr','SX32HD',[(30,30,26)],'3','180'),('idr','SX36HD',[(32,32,30)],'4','215'),('idr','SX42HD',[(42,42,38)],'5,5','370'),('idr','SX52HD',[(46,46,40)],'5,5','380'),('idr','SX55HD',[(52,48,44)],'7,5','450'),
 ('piega','PFX32',[(30,28,26)],'3','250'),('piega','PFX36',[(32,30,28)],'3','280'),('piega','PFX38',[(34,32,30)],'4','380'),('piega','PFX42',[(36,36,34)],'4','420'),('piega','PFX52',[(42,42,38)],'5,5','460'),('piega','PFX55',[(52,48,44)],'5,5','650'),
 ('comb','PFTX24/28',[(24,22,20),(28,26,22)],'3','280'),('comb','PFTX26/32',[(24,24,22),(28,26,24)],'3','290'),('comb','PFTX30/35',[(26,26,24),(32,30,28)],'4','330'),('comb','PFTX38/45',[(32,32,30),(40,40,36)],'5,5','350')]
FAM = {'mecc':('Cesoia meccanica','cesoia-meccanica'),'idr':('Cesoia idraulica','cesoia-idraulica'),'piega':('Piegaferro','piegaferro'),'comb':('Combinata','combinata')}
DATI = json.dumps([dict(t=t,n=n,v=v,hp=hp,kg=kg,k=FAM[t][0],f=FAM[t][1]) for t,n,v,hp,kg in M], ensure_ascii=False)

CSS = OSSA + """
:root{--bg:#dfe6e1;--ink:#11231d;--soft:#3f554d;--green:#0c5a4b;--orange:#ee5a24;--focus:#0c5a4b;--err:#a3240f;--gut:clamp(18px,4vw,64px);--max:1440px;--font:"Sofia Sans",system-ui,sans-serif;--cond:"Sofia Sans Extra Condensed","Arial Narrow",sans-serif}
body{font-size:18px}
h1,h2,h3,.logo,.num,.targa{font-family:var(--cond);font-weight:800;line-height:.92}
h2{font-size:clamp(44px,6vw,96px)}
.btn{background:var(--orange);color:#1a0d06;border-radius:4px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#ff7441}}
.nav{top:0;left:0;right:0;padding:10px var(--gut);background:var(--bg)}
.logo{font-size:34px;color:var(--green)}
#menu{background:var(--green);color:#fff}#menu a{font-family:var(--cond);font-weight:800;font-size:46px}#menu .tel{font-family:var(--font);font-weight:400}
.hero{position:relative;padding:clamp(84px,11vh,110px) 0 clamp(26px,4vh,44px);--k:clamp(2.1px,.215vw,3.4px);overflow:hidden}
.hero .top{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:end;gap:20px 40px}
h1{font-size:clamp(54px,min(8.3vw,15vh),150px);line-height:.84;letter-spacing:-.01em;max-width:9.6em}
.hero .top p{font-size:clamp(18px,1.4vw,21px);max-width:34ch;margin-bottom:18px}
.campo{position:relative;height:clamp(230px,35vh,330px);margin-top:clamp(6px,2vh,20px)}
.barra{--d:32;position:absolute;left:0;right:0;top:50%;height:calc(var(--k)*52);transform:translateY(-50%) scaleY(calc(var(--d)/52));background:url(img/barra.webp) 0 0/auto 100% repeat-x;transition:transform .22s cubic-bezier(.2,.8,.2,1)}
.campo .foto{position:absolute;right:clamp(10px,7vw,120px);bottom:0;height:104%;width:min(38vw,520px);object-fit:contain;object-position:50% 100%}
.quota{position:absolute;left:var(--gut);top:50%;transform:translateY(-50%);background:var(--bg);padding:4px 18px 8px 0;display:flex;align-items:baseline;gap:10px;font-size:20px}
.num{font-size:clamp(90px,13vh,150px);min-width:.8em;font-variant-numeric:tabular-nums;line-height:.8}
.banco{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:20px clamp(24px,5vw,90px);margin-top:clamp(14px,3vh,30px)}
.leve{display:grid;gap:16px;align-content:start}
.grp{display:flex;flex-wrap:wrap;gap:6px}
.grp button{min-height:46px;padding:0 18px;background:#c9d4cd;border-radius:4px;font-weight:600;transition:background-color .16s,color .16s,transform .16s}
.grp button:active{transform:scale(.97)}
.grp button[aria-pressed=true]{background:var(--green);color:#fff}
.sl{display:grid;gap:4px}.sl label{display:flex;justify-content:space-between}
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:44px;background:none;cursor:grab;--p:62%}
input[type=range]:active{cursor:grabbing}
input[type=range]::-webkit-slider-runnable-track{height:8px;border-radius:4px;background:linear-gradient(90deg,var(--green) var(--p),#b7c5bd var(--p))}
input[type=range]::-moz-range-track{height:8px;border-radius:4px;background:#b7c5bd}input[type=range]::-moz-range-progress{height:8px;border-radius:4px;background:var(--green)}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:34px;height:34px;margin-top:-13px;border-radius:50%;background:var(--orange);border:5px solid var(--bg);box-shadow:0 0 0 2px var(--green)}
input[type=range]::-moz-range-thumb{width:26px;height:26px;border-radius:50%;background:var(--orange);border:5px solid var(--bg);box-shadow:0 0 0 2px var(--green)}
.esito{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.esito h2{font-size:clamp(40px,3.8vw,60px);color:var(--green)}.esito .m p{margin-top:6px;line-height:1.35}.esito .d{color:var(--soft)}
.esito a{display:inline-block;margin-top:10px;font-weight:600;text-underline-offset:5px;padding:6px 0}
.cant{background:var(--green);color:#fff}
.cant .two{align-items:center}.cant p{font-size:20px;max-width:44ch;margin-top:22px;color:#d6e6df}
.fam{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(50px,6vw,96px) clamp(18px,2.4vw,40px);margin-top:clamp(40px,5vw,80px)}
.fam article{grid-column:span 4;display:grid;grid-template-rows:auto auto 1fr;align-content:start}
.fam .w6{grid-column:span 6}
.fam .pic{height:clamp(220px,24vw,360px);display:flex;align-items:flex-end;border-bottom:10px solid var(--green)}
.fam .pic img{max-height:100%;width:auto;object-fit:contain;margin-bottom:-6px}
.fam h3{font-size:clamp(34px,3vw,48px);margin:18px 0 8px}
.fam p{color:var(--soft);max-width:46ch}
.fam .link{display:flex;flex-wrap:wrap;gap:4px 24px;margin-top:12px;align-self:start}.fam .link a{font-weight:600;text-underline-offset:5px;padding:6px 0}
.sic{position:relative;color:#fff;background:#1a1512}
.sic>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(.24)}
.sic .wrap{position:relative}.sic h2{max-width:9em}
.sic ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:36px clamp(30px,5vw,90px);margin-top:clamp(40px,5vw,80px);max-width:1080px}
.sic h3{font-size:34px;margin-bottom:8px}.sic li p{color:#e9e2dc;max-width:42ch}
.seghe .riga{display:grid;grid-template-columns:clamp(90px,11vw,170px) minmax(0,1.1fr) minmax(0,1.5fr) minmax(0,1fr);gap:20px clamp(18px,3vw,50px);align-items:center;padding:14px 0;border-bottom:3px solid #c2cfc7}
.seghe .riga img{height:clamp(84px,9vw,140px);width:100%;object-fit:contain}
.seghe h3{font-size:clamp(28px,2.6vw,42px)}.seghe .riga p{color:var(--soft)}
.seghe .liv{display:grid;gap:6px;font-weight:600}.seghe .liv i{display:block;height:12px;border-radius:2px;background:var(--orange);width:calc(var(--v)*1%)}
.seghe .riga a{font-weight:600;text-underline-offset:5px;padding:8px 0}
.seghe .righe{margin-top:clamp(30px,4vw,60px)}.seghe .nota{margin-top:18px;color:var(--soft)}
.casa{background:#cfdad3}.casa ol{display:grid;gap:26px}.casa h3{font-size:36px}.casa li p{color:var(--soft);max-width:50ch;margin-top:6px}
.casa .lead{margin-top:20px;font-size:20px;max-width:36ch}
.faq summary{padding:20px 0;border-top:3px solid #c2cfc7}.faq h3{font-family:var(--font);font-weight:600;font-size:21px;line-height:1.3}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:60ch}
.end{background:var(--orange);color:#1a0d06}
.end .lead{font-size:20px;margin:20px 0 34px;max-width:38ch}
.end dl{display:grid;grid-template-columns:auto 1fr;gap:4px 20px;margin-bottom:22px}.end dd{margin:0}
.end form{--focus:#1a0d06;--err:#5c0f00}.end input,.end textarea{background:#fff;border:2px solid #1a0d06;border-radius:4px}.end .btn{background:var(--ink);color:#fff}
@media (hover:hover){.end .btn:hover{background:#000}}
footer{background:var(--ink);color:#c4d3cb;padding:34px 0;font-size:16px}
@media (max-width:960px){.hero{padding-top:74px;--k:1.75px}.hero .top{grid-template-columns:minmax(0,1fr)}h1{font-size:clamp(50px,15.2vw,96px)}.hero .top p{margin-bottom:12px}
.campo{height:210px;margin-top:20px}.barra{top:64%}.campo .foto{right:4px;width:56vw;height:100%}.num{font-size:84px}.quota{top:0;transform:none;background:none;padding:0;gap:4px}
.banco{grid-template-columns:minmax(0,1fr)}.esito{gap:16px}.grp button{padding:0 14px}.esito p{font-size:16px}
.fam article,.fam .w6{grid-column:1/-1}.fam .pic{height:250px}
.sic ul{grid-template-columns:minmax(0,1fr)}.seghe .riga{grid-template-columns:92px minmax(0,1fr)}.seghe .liv,.seghe .riga a{grid-column:2}}
"""
FAQ = [
 ('Cosa vogliono dire R55, R65 e R85?', 'Indicano la resistenza dell’acciaio. Più è alta, più il ferro è duro da tagliare e piegare: per questo la stessa macchina ha un diametro massimo diverso per ogni classe.'),
 ('Fate direttamente voi le macchine?', 'Sì. Lavorazioni meccaniche, saldatura, verniciatura e montaggio si fanno nel nostro stabilimento di Poggibonsi. I componenti che acquistiamo, come i motori, sono di fornitori italiani.'),
 ('I ricambi si trovano?', 'I ricambi delle nostre macchine sono sempre disponibili in magazzino, con spedizioni molto veloci. Scrivete a service@triax.it.'),
 ('Vendete anche fuori dall’Italia?', 'Sì, le nostre macchine lavorano nei cantieri di tutto il mondo. Scriveteci anche in inglese a sales@triax.it.'),
 ('Le macchine sono a norma?', 'Sono costruite secondo la direttiva macchine 2006/42/CE, con comandi a 24 volt e ripari che fermano la macchina quando vengono aperti.'),
]
PDF = 'http://www.triax.it/download/it/'
def scheda(p): return f'<a href="{PDF}{p}" target="_blank" rel="noopener">Scheda tecnica in PDF</a>'
def chiedi(m, t='Chiedete il prezzo'): return f'<a href="#contatti" data-oggetto="Vorrei un preventivo per {m}.">{t}</a>'
def art(foto, w, hh, tit, txt, pdf, chi, c=''): return f'<article class="{c}"><div class="pic">{img(foto+".webp",w,hh,tit+" Triax")}</div><h3>{tit}</h3><div><p>{txt}</p><div class="link">{chiedi(chi)}{scheda(pdf)}</div></div></article>'
def riga(foto, w, hh, tit, txt, v, mm, chi): return f'<div class="riga">{img(foto+".webp",w,hh,"")}<div><h3>{tit}</h3><p>{txt}</p></div><div class="liv"><span>Taglia fino a {mm} mm</span><i style="--v:{v}"></i></div>{chiedi(chi)}</div>'

html = head(title='Triax, cesoie, piegaferro e segatrici da cantiere', desc='Macchine per tagliare e piegare il ferro da cemento armato e segatrici da cantiere, costruite a Poggibonsi dal 1993. Scegliete il diametro, vi indichiamo la macchina.', theme='#0c5a4b', letter='T',
 fonts='family=Sofia+Sans:wght@400;600&family=Sofia+Sans+Extra+Condensed:wght@800', css=CSS, faq=FAQ, js=['sito.js'],
 preload='<link rel="preload" as="image" href="img/barra.webp">\n',
 ld={'@type':'Organization','name':'Triax Srl','foundingDate':'1993','telephone':'+39 0577 933716','email':'info@triax.it','vatID':'00831600523','address':{'@type':'PostalAddress','streetAddress':'Via Campania 12/1F, Zona Industriale Fosci','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#ferro','Macchine per il ferro'),('#segatrici','Segatrici'),('#stabilimento','Lo stabilimento'),('#domande','Domande')],'Chiedete un preventivo','0577 933716','Triax')}
<main id="main">
<section class="hero" data-scelta><script type="application/json" data-macchine>{DATI}</script>
<div class="wrap top"><h1 data-intro>Che ferro dovete tagliare?</h1><div><p>Cesoie, piegaferro e segatrici da cantiere, costruite a Poggibonsi dal 1993. Scegliete il diametro e vi diciamo quale macchina serve.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div></div>
<div class="campo"><div class="barra" data-barra></div><div class="quota"><span class="num" data-num>32</span><span>mm</span></div><img class="foto" data-foto src="img/cesoia-meccanica.webp" width="900" height="570" alt="Cesoia meccanica Triax" fetchpriority="high"></div>
<div class="wrap banco"><div class="leve" data-js hidden><div class="grp" role="group" aria-label="Lavorazione"><button type="button" data-op="taglio" aria-pressed="true">Tagliare</button><button type="button" data-op="piega" aria-pressed="false">Piegare</button><button type="button" data-op="tutto" aria-pressed="false">Tagliare e piegare</button></div>
<div class="sl"><label for="diam"><span>Diametro del tondo, in mm</span><span data-max>fino a 48</span></label><input id="diam" type="range" min="6" max="48" step="2" value="32" data-diam></div>
<div class="grp" role="group" aria-label="Resistenza dell’acciaio"><button type="button" data-acc="0" aria-pressed="false">Acciaio R55</button><button type="button" data-acc="1" aria-pressed="true">Acciaio R65</button><button type="button" data-acc="2" aria-pressed="false">Acciaio R85</button></div></div>
<div class="esito" data-esito aria-live="polite"><div class="m"><h2>SX38</h2><p>Cesoia meccanica, taglia fino a 32 mm.</p><p class="d">5,5 HP, 250 kg</p>{chiedi('la SX38')}</div><div class="m"><h2>SX36HD</h2><p>Cesoia idraulica, taglia fino a 32 mm.</p><p class="d">4 HP, 215 kg</p>{chiedi('la SX36HD')}</div></div></div></section>
<section class="pad" id="ferro"><div class="wrap"><h2 data-split>Dalla bobina alla staffa</h2><div class="fam">
{art('raddrizzatrice',900,840,'Raddrizzatrice RTX12','Svolge bobine fino a 2.200 kg di tondo da 6, 8, 10 e 12 mm e lo taglia in barre lunghe fino a 12 metri. Impostate numero e lunghezza delle barre, poi va avanti da sola.','raddrizzatrice/raddrizzatrice.pdf','la raddrizzatrice RTX12','w6')}
{art('staffatrice',900,766,'Staffatrice STX16','Per chi fa staffe tutto il giorno: piega insieme fino a nove barre da 6 mm e arriva al 16. Pesa 180 kg.','staffatrice/staffatrice-per-tondino.pdf','la staffatrice STX16','w6')}
{art('cesoia-idraulica',900,867,'Cesoie','Undici modelli, meccanici e idraulici. Si parte da 75 kg con la SX22HD, da spostare a mano, e si arriva a tagliare il 52 con la SX55HD.','cesoia-idraulica/cesoie-per-cantiere.pdf','una cesoia')}
{art('piegaferro',900,993,'Piegaferro','Sette modelli con motore autofrenante. Il disco gira nei due sensi e dopo la piega torna da solo al punto di partenza.','piegaferro/piegaferro-elettrica.pdf','una piegaferro')}
{art('combinata',900,948,'Combinate','Cesoia e piegaferro in una sola macchina, con doppi comandi per lavorare dalla posizione più comoda.','combinata/combinata-piegaferro.pdf','una combinata')}
</div></div></section>
<section class="cant pad"><div class="wrap two"><div><h2 data-split>E i pannelli da armatura? Li pulisce Limpia</h2><p>Limpia pulisce tavole e pannelli per casseforme e li copre d’olio disarmante, pronti per il getto successivo. Fino a 700 metri l’ora, con pannelli alti da 80 a 500 mm. Così i pannelli nuovi si comprano molto più tardi.</p><p><a class="btn" href="#contatti" data-oggetto="Vorrei un preventivo per la puliscipannelli Limpia.">Chiedete il prezzo di Limpia</a></p></div>{img('puliscipannelli.webp',900,529,'Puliscipannelli Limpia di Triax con un pannello giallo da armatura inserito')}</div></section>
<section class="sic pad">{img('armatura.jpg',1900,1267,'')}<div class="wrap"><h2 data-split>Fatte per chi ci tiene le mani vicino</h2><ul>
<li><h3>Lasciate il pedale, la lama torna su</h3><p>Nelle cesoie idrauliche il coltello inverte la corsa appena si rilascia il pedale. Il taglio è progressivo, senza colpi.</p></li>
<li><h3>Sportello aperto, macchina ferma</h3><p>Un interruttore sullo sportello e sul carter delle lame blocca tutto, anche con la corrente allacciata.</p></li>
<li><h3>Comandi a 24 volt</h3><p>I comandi elettrici lavorano a bassa tensione, come chiedono le norme.</p></li>
<li><h3>Coltelli con otto lati di taglio</h3><p>Acciaio temprato e rettificato. Quando un lato è consumato si gira il coltello e si continua.</p></li></ul></div></section>
<section class="seghe pad" id="segatrici"><div class="wrap"><h2 data-split>Segatrici, dalla piastrella al blocco</h2><div class="righe">
{riga('sega-legno',900,710,'Seghe per legno','Tavole e pannelli per casseforme. MA315, MX350, EURO350.',33,120,'una sega circolare per legno')}
{riga('mattoni',872,1204,'Serie CUT','Mattoni e piastrelle, anche a 45 gradi.',37.5,135,'una segatrice CUT')}
{riga('ponte',900,895,'Serie SUPER a ponte','Lastre di marmo e pietra lunghe fino a 2 metri.',30.5,110,'una segatrice a ponte SUPER')}
{riga('cantiere',900,1190,'Segatrici da cantiere','Pietra, cemento, laterizi. Quattro modelli, disco da 350 a 650.',73.6,265,'una segatrice da cantiere')}
{riga('master',900,1009,'Master 725','Blocchi di Poroton e laterizio, lunghezza 860 mm.',84.7,305,'la segatrice Master 725')}
{riga('blocchi',900,930,'Segatrice 10/900','I blocchi più alti, con disco da 900.',100,360,'la segatrice 10/900')}
</div><p class="nota">Altezza massima di taglio del modello più grande di ogni serie.</p></div></section>
<section class="casa pad" id="stabilimento"><div class="wrap two"><div><h2 data-split>Dalla lamiera alla macchina, in Via Campania</h2><p class="lead">Produciamo tutto nel nostro stabilimento nella zona industriale dei Fosci.</p></div><ol>
<li><h3>Lavorazioni meccaniche</h3><p>I pezzi escono dalle nostre macchine a controllo numerico.</p></li>
<li><h3>Saldatura e verniciatura</h3><p>Telai e carter si saldano e si verniciano qui: il verde e l’arancio partono da Poggibonsi.</p></li>
<li><h3>Montaggio</h3><p>Motori e parti elettriche arrivano da fornitori italiani che lavorano con noi da anni.</p></li>
<li><h3>Prova</h3><p>Ogni macchina viene provata prima di essere spedita.</p></li></ol></div></section>
{video('video/4010.mp4','img/v-4010.jpg')}
<section class="faq pad" id="domande"><div class="wrap two"><h2>Prima di scriverci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Chiedete un preventivo</h2><p class="lead">Diteci che ferro o che materiale lavorate. Se avete scelto la macchina qui sopra, trovate la richiesta già scritta.</p><dl><dt>Vendite</dt><dd><a href="mailto:sales@triax.it">sales@triax.it</a></dd><dt>Assistenza</dt><dd><a href="mailto:service@triax.it">service@triax.it</a></dd><dt>WhatsApp</dt><dd><a href="https://wa.me/393357260456" target="_blank" rel="noopener">335 7260456</a></dd><dt>Telefono</dt><dd><a href="tel:+390577933716">0577 933716</a></dd></dl><address>Via Campania 12/1F, Zona Industriale Fosci<br>53036 Poggibonsi (Siena)<br><a href="https://www.youtube.com/user/TriaxSrl" target="_blank" rel="noopener">Le macchine al lavoro su YouTube</a></address></div>{form('sales@triax.it','Richiesta di preventivo dal sito','Quale macchina vi serve, o che materiale lavorate?','Chiedete un preventivo')}</div></section>
</main>
<footer><div class="wrap"><span>Triax Srl, P.IVA 00831600523</span><span>Le macchine fotografate sono Triax. Le immagini di cantiere sono illustrative.</span></div></footer>
</body></html>"""
write('triax/index.html', html)
