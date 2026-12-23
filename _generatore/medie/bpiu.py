"""B Più: taglio laser e piega a Poggibonsi.
Direzione: il blu del loro marchio a tutto campo e la lamiera vera sopra; caratteri larghi come una targa.
Momento forte: il laser taglia, il pezzo si stacca, si piega e diventa il vassoio forato che B Più produce. Poi si sceglie il metallo.
Foto: sito attuale di B Più. Video Mixkit, licenza gratuita commerciale: 2244."""
from comune import *
from fermo import JS
CSS = OSSA + """
:root{--bg:#e6eaef;--ink:#0d1a30;--soft:#46536a;--blu:#1c4a96;--focus:#ff8a1f;--err:#a3190f;--gut:clamp(20px,3.6vw,64px);--max:1560px;--font:"Mona Sans",system-ui,sans-serif}
body{font-size:18px}
h1,h2,.logo{font-stretch:125%;font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(34px,4.7vw,80px);line-height:1}
h3{font-stretch:112%;font-weight:650;letter-spacing:-.025em}
.btn{background:var(--blu);color:#fff;border-radius:3px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--ink)}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);color:#fff;transition:background-color .2s,color .2s}
.nav .btn{background:#fff;color:var(--ink)}.nav.su{background:var(--bg);color:var(--ink)}.nav.su .btn{background:var(--blu);color:#fff}
.logo{font-size:27px}
#menu{background:var(--ink);color:#fff}.nav:has([aria-expanded=true]){background:none!important;color:#fff!important}
.hero{position:relative;background:var(--blu);color:#fff}
.palco{position:relative;overflow:hidden}
.palco canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden}.viva .palco canvas,.palco.viva canvas{opacity:1;visibility:visible}.gira{cursor:grab}.gira:active{cursor:grabbing}
.passo{padding:40px var(--gut);max-width:760px}.hero:not(.viva) .passo:has(h1){padding-top:124px}
.passo h1{font-size:clamp(44px,min(6.3vw,12.4svh),112px);line-height:.94}
.passo h2{font-size:clamp(44px,min(6.3vw,12.4svh),112px);line-height:.94}
.passo p{font-size:clamp(18px,1.35vw,22px);max-width:30em;margin-top:24px;line-height:1.45}
.passo .btn{margin-top:30px;background:#fff;color:var(--ink)}
@media (hover:hover) and (pointer:fine){.passo .btn:hover,.nav:not(.su) .btn:hover{background:#d5dfef}}
.ferma{width:min(100%,1000px);margin:0 auto}
.hero.viva{height:560svh}.hero.viva .palco{position:sticky;top:0;height:100svh}.viva .ferma{display:none}
.viva .passo{position:absolute;left:0;bottom:clamp(28px,7vh,80px);width:min(50%,780px);max-width:none;padding:0 0 0 var(--gut);z-index:2;pointer-events:none}.viva .passo>*{pointer-events:auto}
.viva .passo+.passo{visibility:hidden}
.metalli{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
.metalli button{display:flex;align-items:center;gap:10px;min-height:46px;padding:0 18px 0 8px;border-radius:3px;background:rgba(255,255,255,.14);font-weight:550;transition:background-color .16s,color .16s,transform .16s}
.metalli button:active{transform:scale(.97)}.metalli i{width:30px;height:30px;border-radius:2px;background:linear-gradient(125deg,#fff9 0,transparent 46%),var(--c)}
.metalli [aria-pressed=true]{background:#fff;color:var(--ink)}
@media (hover:hover) and (pointer:fine){.metalli button:not([aria-pressed=true]):hover{background:rgba(255,255,255,.26)}}
.sp .two{align-items:end}
.sp .misura{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,70px);align-items:end;margin-top:clamp(40px,5vw,80px)}
.sp .num{font-size:clamp(110px,18vw,320px);font-stretch:125%;font-weight:750;letter-spacing:-.07em;line-height:.76;font-variant-numeric:tabular-nums;min-width:1.42em}.sp .num small{font-size:.2em;letter-spacing:-.03em;margin-left:.2em}
.lastra{height:clamp(110px,14vw,240px);display:flex;align-items:flex-end}.lastra i{display:block;width:100%;height:100%;transform-origin:bottom;background:linear-gradient(100deg,#98a2ae,#dfe4e9 22%,#b1bac4 40%,#eef1f4 58%,#a3adb8 80%,#c9d0d7);border-top:3px solid #fff;transition:transform .12s linear}
input[type=range]{appearance:none;-webkit-appearance:none;width:100%;height:48px;background:none;margin:0;cursor:pointer;min-height:0;padding:0;border:0}
input[type=range]::-webkit-slider-runnable-track{height:6px;background:currentColor;border-radius:3px;opacity:1}
input[type=range]::-moz-range-track{height:6px;background:currentColor;border-radius:3px}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:38px;height:38px;margin-top:-16px;border-radius:3px;background:var(--blu);border:0;box-shadow:0 0 0 5px var(--sotto,#e6eaef)}
input[type=range]::-moz-range-thumb{width:38px;height:38px;border-radius:3px;background:var(--blu);border:0;box-shadow:0 0 0 5px var(--sotto,#e6eaef)}
.sp .cur{margin-top:34px}
.sp ul{display:flex;flex-wrap:wrap;gap:6px 34px;margin-top:22px;font-size:clamp(24px,2.7vw,44px);font-stretch:112%;font-weight:600;letter-spacing:-.03em;line-height:1.2}
.sp li{transition:opacity .2s;position:relative}.sp li::after{content:"";position:absolute;left:0;right:0;top:54%;height:3px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform .22s cubic-bezier(.23,1,.32,1)}
.sp li.no{opacity:.34}.sp li.no::after{transform:none}
.sp .nota{margin-top:26px;color:var(--soft);max-width:60ch}
.mac{background:var(--ink);color:#fff}
.mac .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(30px,5vw,90px);margin-top:clamp(36px,5vw,80px);align-items:start}
.mac .el button{display:block;width:100%;text-align:left;padding:18px 0;border-top:1px solid #33425c;color:#a9b6cc;transition:color .16s}.mac .el button strong{display:block;font-size:clamp(24px,2.2vw,36px);font-stretch:112%;font-weight:600;letter-spacing:-.03em;line-height:1.15}
.mac .el button span{display:block;margin-top:6px;max-width:46ch;font-size:17px}
.mac .el [aria-pressed=true]{color:#fff}
.mac .fo{position:sticky;top:96px;display:grid}.mac .fo img{grid-area:1/1;width:100%;aspect-ratio:1/1;object-fit:cover;opacity:0;clip-path:inset(0 0 100% 0);transition:clip-path .5s cubic-bezier(.77,0,.175,1),opacity 0s .5s}
.mac .fo img.on{opacity:1;clip-path:inset(0);transition:clip-path .5s cubic-bezier(.77,0,.175,1);z-index:1}
.mac .dati{display:flex;flex-wrap:wrap;gap:10px 40px;margin-top:clamp(36px,4vw,60px);color:#c4cede}
.pez{background:#fff}.pez .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(20px,3vw,56px) clamp(14px,2vw,34px);margin-top:clamp(36px,5vw,80px);align-items:center}
.pez img{width:100%}.pez figure:nth-child(1){grid-column:1/8}.pez figure:nth-child(2){grid-column:8/13}.pez figure:nth-child(3){grid-column:1/5}.pez figure:nth-child(4){grid-column:5/8}.pez figure:nth-child(5){grid-column:8/13}.pez figure:nth-child(6){grid-column:3/6}.pez figure:nth-child(7){grid-column:6/9}.pez figure:nth-child(8){grid-column:9/13}
.pez figcaption{color:var(--soft);font-size:16px;padding-top:10px}
.film{position:relative;color:#fff;background:var(--ink)}.film .vid{height:min(92svh,56.25vw);aspect-ratio:auto}.film .vid::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,16,32,.82),rgba(8,16,32,.1) 72%)}
.film .tx{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;justify-content:flex-end;padding:var(--gut);pointer-events:none}.film .tx p{max-width:34em;margin-top:18px;font-size:19px}
.scala{--sotto:#d9d3cb;background:#d9d3cb;color:#241914;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);min-height:100svh}
.scala .tx{padding:clamp(80px,10vw,150px) var(--gut) clamp(50px,6vw,90px);display:flex;flex-direction:column;justify-content:space-between;gap:50px}
.scala .tx p{font-size:20px;max-width:34em;margin-top:22px}
.scala .palco{min-height:100svh}.scala .palco img{position:absolute;inset:0;margin:auto;max-height:90%;width:auto}.scala .palco.viva img{display:none}
.scala input{--blu:#3a2c25}.scala .es{display:flex;justify-content:space-between;font-weight:600;font-stretch:112%}
.vere{background:#d9d3cb;padding-bottom:clamp(60px,8vw,120px)}.vere ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(8px,1vw,18px)}.vere img{width:100%;aspect-ratio:3/4;object-fit:cover}.vere p{margin-top:16px;color:#5a4a40}
.az .two>div p+p{margin-top:20px}.az .lead{font-size:clamp(21px,1.8vw,28px);line-height:1.4}
.sett{display:flex;flex-wrap:wrap;gap:6px 26px;margin-top:clamp(40px,5vw,80px);font-size:clamp(22px,2.3vw,38px);font-stretch:112%;font-weight:600;letter-spacing:-.03em;line-height:1.25;color:var(--blu)}
.faq{background:#fff}.faq details{border-bottom:1px solid #cdd5de}.faq summary{padding:24px 0}.faq h3{font-size:clamp(20px,1.5vw,25px);line-height:1.3}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:60ch}
.end{background:var(--blu);color:#fff}.end h2{font-size:clamp(42px,6vw,104px)}.end .lead{font-size:20px;margin:24px 0 36px;max-width:34ch}.end form{--err:#ffd0bd;--focus:#fff}.end .btn{background:#fff;color:var(--ink)}
.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:3px}.end address+address{margin-top:20px}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:#d5dfef}}
footer{background:var(--ink);color:#b4c0d4;padding:32px 0;font-size:15px}
@media (max-width:960px){.hero.viva{height:470svh}.viva .passo{width:100%;padding:0 var(--gut);bottom:26px}.viva .passo h1,.viva .passo h2{font-size:clamp(38px,10.6vw,76px)}.passo p{font-size:17px;margin-top:16px}.passo .btn,.metalli{margin-top:20px}.metalli button{padding:0 14px 0 7px}
.mac .g{grid-template-columns:minmax(0,1fr)}.mac .fo{order:-1;position:relative;top:0}.mac .fo img{aspect-ratio:4/3}
.pez figure:nth-child(n){grid-column:span 6}.pez figure:nth-child(1){grid-column:1/-1}.pez figure:nth-child(8){grid-column:1/-1}
.film .vid{height:86svh}.scala{grid-template-columns:minmax(0,1fr)}.scala .palco{min-height:78svh;order:-1}.scala .tx{padding-top:0}.vere ul{grid-template-columns:repeat(2,minmax(0,1fr))}.sp .misura{gap:16px}}
"""
MAC = [('m-laser','Laser in fibra Amada 3015 AJ','Taglia fino a 15 millimetri di ferro, inox e alluminio, 8 di rame, ottone, titanio e zincato.',912,1000),
 ('m-hg','Piegatrice Amada HG 1003 ATC','Carica e scarica da sola punzoni e matrici, e controlla l’angolo mentre piega.',1400,898),
 ('m-hfe','Piegatrice Amada HFE 130','Una delle cinque piegatrici a controllo numerico del reparto.',1041,1000),
 ('m-punz','Punzonatrice a controllo numerico','Per fori ripetuti e lamiere bugnate o forate.',1333,1000),
 ('m-carico','Carico e scarico automatico','La macchina muove le lamiere da sola: si aspetta meno.',1333,1000)]
el = ''.join(f'<button type="button" data-pick="{k}"><strong>{n}</strong><span>{t}</span></button>' for k,n,t,_,_ in MAC)
fo = ''.join(f'<img data-panel="{k}" src="img/{k}.jpg" width="{w}" height="{q}" alt="{h(n)}" loading="lazy">' for k,n,_,w,q in MAC)
PZ = [('p1',1400,934,'Vassoio forato in acciaio inox'),('p2',1400,933,'Cassettiera in inox con maniglia'),('p4',667,1000,'Profilo forato in rame'),('p6',667,1000,'Mobile per macchinario'),('p3',1400,933,'Supporto zincato piegato'),('p7',666,1000,'Carter su ruote'),('p5',1400,933,'Supporti per schede elettroniche'),('p8',1333,1000,'Mobile contenitore verniciato')]
pz = ''.join(f'<figure>{img(a+".jpg",w,q,t)}<figcaption>{t}</figcaption></figure>' for a,w,q,t in PZ)
MET = [('inox','Inox','#c4cace'),('ferro','Ferro','#5d6166'),('alluminio','Alluminio','#e4e8ea'),('ottone','Ottone','#d8a93f'),('rame','Rame','#cf7850')]
met = ''.join(f'<button type="button" data-metallo="{k}" aria-pressed="{str(k=="inox").lower()}"><i style="--c:{c}"></i>{n}</button>' for k,n,c in MET)
MX = [('Ferro',15),('Acciaio inox',15),('Alluminio',15),('Rame',8),('Ottone',8),('Titanio',8),('Zincato',8)]
SET = ['Carpenteria metallica','Medicale','Movimentazione e sollevamento','Elettronica','Insegne','Arredo per case, navi e uffici','Attrezzature ferroviarie','Meccanica e nautica']
FAQ = [('Vi serve per forza un disegno?','No. Lavoriamo anche da un campione: ci portate il pezzo e facciamo noi il disegno.'),
 ('Che spessori tagliate?','Fino a 15 millimetri per ferro, acciaio inox e alluminio. Fino a 8 per rame, ottone, titanio e zincato.'),
 ('Il pezzo esce già finito?','Se vi serve, sì. Dopo il taglio possiamo piegare, saldare a filo o a TIG, sbavare e satinare, tutto nella stessa officina.'),
 ('Siete certificati?','Sì. Abbiamo la ISO 9001:2015 per la qualità e la EN 1090-1 per la carpenteria strutturale.'),
 ('Eclettica si adatta al mio soffitto?','La struttura si regola in altezza. Mandateci la misura da pavimento a pavimento e una foto del vano.')]
html = head(title='B Più, taglio laser e piega lamiera a Poggibonsi', desc='Taglio laser in fibra, piega, punzonatura e saldatura di lamiera a Poggibonsi. Ferro, inox, alluminio, rame e ottone, dal disegno al pezzo finito. ISO 9001 ed EN 1090-1.', theme='#1c4a96', letter='B',
 fonts='family=Mona+Sans:wdth,wght@100..125,400..800', css=CSS + """/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
""", faq=FAQ, js=['../shared/js/three-scelto.min.js','../shared/js/palco.js','sito.js'],
 ld={'@type':'LocalBusiness','name':'B Più Srl','telephone':'+39 0577 936370','email':'info@bpiu.net','vatID':'02036570485','openingHours':['Mo-Fr 08:00-12:30','Mo-Fr 13:30-17:00'],'address':{'@type':'PostalAddress','streetAddress':'Via Arno 12','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>{JS}
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#spessori','Spessori'),('#officina','Officina'),('#pezzi','Pezzi'),('#eclettica','Eclettica')],'Mandate il disegno','0577 936370','B Più')}
<main id="main">
<section class="hero" data-taglio><div class="palco"><canvas aria-hidden="true"></canvas>
<div class="passo" data-passo><h1 data-intro>Dalla lamiera al pezzo finito</h1><p>Tagliamo, pieghiamo e saldiamo ferro, inox, alluminio, rame e ottone. Tutto nella nostra officina di Poggibonsi.</p><a class="btn" href="#contatti">Mandate il disegno</a></div>
<img class="ferma" src="img/ferma-taglio.webp" width="1100" height="760" alt="Un vassoio forato in lamiera, appena tagliato e piegato">
<div class="passo" data-passo><h2>Taglio</h2><p>Il laser in fibra passa 15 millimetri di acciaio. Voi mandate il file, noi prepariamo il percorso.</p></div>
<div class="passo" data-passo><h2>Piega</h2><p>Cinque piegatrici a controllo numerico. L’angolo lo misura la macchina mentre lavora.</p></div>
<div class="passo" data-passo><h2>Pezzo finito</h2><p>Sbavato, satinato, saldato se serve. In che metallo lo volete?</p><div class="metalli" role="group" aria-label="Scegliete il metallo">{met}</div></div></div></section>
<section class="sp pad" id="spessori"><div class="wrap"><div class="two"><h2 data-split>Quanto è spesso il vostro pezzo?</h2><p>Muovete il cursore: vi diciamo subito quali metalli riusciamo a tagliare.</p></div>
<div class="misura"><p class="num" aria-hidden="true"><span data-mm>5</span><small>mm</small></p><div class="lastra" aria-hidden="true"><i data-lastra></i></div></div>
<div class="cur"><label class="sr" for="spessore">Spessore in millimetri</label><input type="range" id="spessore" min="1" max="15" value="5"></div>
<ul aria-hidden="true">{''.join(f'<li data-max="{m}" data-nome="{n.lower()}">{n}</li>' for n,m in MX)}</ul><p class="nota" data-esito aria-live="polite"></p></div></section>
<section class="mac pad" id="officina"><div class="wrap"><h2 data-split>Le macchine che ci lavorano</h2><div class="g" data-picker><div class="el">{el}</div><div class="fo">{fo}</div></div>
<p class="dati"><span>3.100 m² di officina</span><span>5 piegatrici</span><span>5 postazioni di saldatura</span><span>1 punzonatrice</span><span>1 profilatrice</span><span>1 satinatrice da 1.350 mm</span></p></div></section>
<section class="pez pad" id="pezzi"><div class="wrap"><div class="two"><h2 data-split>Usciti da qui</h2><p>Pezzi veri, fatti su progetto dei clienti. Il vassoio che avete visto piegarsi in apertura è il primo.</p></div><div class="g">{pz}</div></div></section>
<section class="film">{video('video/2244.mp4','img/v-2244.jpg')}<div class="tx"><h2>Partiamo dal vostro file</h2><p>Un disegno CAD, uno schizzo quotato o un pezzo da copiare. Il nostro ufficio tecnico prepara la lavorazione e vi risponde con un preventivo.</p></div></section>
<section class="scala" id="eclettica"><div class="tx"><div><h2 data-split>Eclettica, la scala che si chiude</h2><p>È una scala a chiocciola brevettata da noi nel 2011. Aperta porta al piano di sopra. Chiusa diventa una colonna, e ogni gradino è un cassetto.</p><p>Si apre a mano o con un motore. Dentro ci stanno libri, scarpe, bottiglie. Fuori la rivestite con legno, specchi o pannelli colorati.</p></div>
<div><label class="sr" for="apri">Apertura della scala</label><input type="range" id="apri" min="0" max="100" value="100"><p class="es" aria-hidden="true" style="margin:0"><span>Chiusa</span><span>Aperta</span></p></div></div>
<div class="palco" data-scala><canvas aria-hidden="true"></canvas><img src="img/e5.jpg" width="750" height="1000" alt="La scala Eclettica mezza aperta, con i gradini a cassetto" loading="lazy"></div></section>
<section class="vere"><div class="wrap"><ul><li>{img('e3.jpg',750,1000,'Eclettica chiusa, rivestita con un pannello fotografico')}</li><li>{img('e4.jpg',750,1000,'Eclettica mentre si apre')}</li><li>{img('e5.jpg',750,1000,'Eclettica aperta, con i cassetti a vista')}</li><li>{img('e8.jpg',750,1000,'Eclettica chiusa, vista dal lato dei cassetti')}</li></ul><p>Eclettica esposta in fiera.</p></div></section>
<section class="az pad"><div class="wrap"><div class="two"><h2 data-split>Dal 1984, prima col martello e poi col laser</h2><div><p class="lead">Siamo nati come Mattioli e Bini, e per anni abbiamo fatto cancelli, inferriate e ferro battuto.</p><p>Nel 2010 l’azienda è passata a Francesco Bini. Da allora lavoriamo soprattutto per l’industria, con macchine a controllo numerico. Il ferro battuto lo facciamo ancora: infissi, grate, cancelli e complementi d’arredo.</p></div></div><ul class="sett" aria-label="Settori per cui lavoriamo">{''.join(f'<li>{x}</li>' for x in SET)}</ul></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandate il disegno</h2><p class="lead">Scriveteci materiale, spessore e quantità. Potete allegare il file all’email che si apre.</p><address>Via Arno 12<br>53036 Poggibonsi (Siena)<br><a href="tel:+390577936370">0577 936370</a><br><a href="mailto:info@bpiu.net">info@bpiu.net</a></address><address>Lunedì a venerdì<br>8:00-12:30 e 13:30-17:00</address><address>Preventivi: Francesco Bini, <a href="mailto:commerciale@bpiu.net">commerciale@bpiu.net</a><br>Ufficio tecnico: Alessandro Farsetti, <a href="mailto:tecnico@bpiu.net">tecnico@bpiu.net</a></address></div>{form('commerciale@bpiu.net','Richiesta di preventivo dal sito','Che pezzo vi serve, in che materiale e quanti?','Mandate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>B Più Srl unipersonale, P.IVA 02036570485</span><span>Foto di macchine, pezzi e scala: archivio B Più. Le scene 3D e il video sono illustrativi.</span></div></footer>
</body></html>"""
write('b-piu/index.html', html)
