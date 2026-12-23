"""LCM Lamiere, San Gimignano.
Direzione: il rosso e il nero del marchio LCM a tutto campo, lamiera lucida sopra; titoli in un carattere che si allarga e si stringe come il foglio.
Momento forte: il foglio in 3D viene tagliato dal laser, perde lo sfrido e si piega; l'angolo lo decide chi guarda."""
from comune import *
import moto
CSS = OSSA + moto.CSS + """
:root{--rosso:#f23a17;--bg:#eceeef;--ink:#15120f;--soft:#4f4b47;--focus:#0a56c9;--err:#a3190f;--gut:clamp(20px,4vw,64px);--max:1480px;--font:"Albert Sans",system-ui,sans-serif}
h1,h2,h3,.logo,.num{font-family:"Anybody",var(--font);font-weight:800;letter-spacing:-.02em}
h2{font-size:clamp(36px,5vw,84px);line-height:.98;font-variation-settings:'wdth' 92}
h3{font-variation-settings:'wdth' 100}
.btn{background:var(--ink);color:#fff}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#000}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);color:var(--ink);transition:background-color .25s}
.nav.mossa{background:#eceeef}.nav.mossa .logo svg:first-child{color:var(--rosso)}
.logo{display:flex;align-items:center;gap:12px;font-size:13px;line-height:1.02;font-variation-settings:'wdth' 74;letter-spacing:.01em}.logo svg{height:46px;width:auto;fill:currentColor}
.nav nav a{font-weight:600}
#menu{background:var(--rosso)}#menu a{font-weight:700}
.hero{position:relative;background:var(--rosso);height:100svh;min-height:660px;overflow:hidden}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s;touch-action:pan-y;cursor:ew-resize}.hero canvas.pronta{opacity:1}
.ferma{position:absolute;right:0;top:0;width:58%;height:100%;object-fit:cover}.con3d .ferma{display:none}
.testi{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(22px,4vh,44px);pointer-events:none}.testi a,.testi button,.testi input{pointer-events:auto}
h1{font-size:clamp(56px,min(10.4vw,19vh),190px);line-height:.84;font-weight:900;letter-spacing:-.035em;--w:86;font-variation-settings:'wdth' var(--w)}
h1 span{display:block;white-space:nowrap}
.intro{font-size:clamp(17px,1.35vw,21px);line-height:1.4;max-width:33ch;margin:clamp(16px,2.6vh,28px) 0 22px}
.banco{display:grid;grid-template-columns:auto 1fr auto;gap:30px clamp(24px,4vw,70px);align-items:end;margin-top:clamp(20px,4vh,46px)}
.piega{width:min(360px,27vw);justify-self:end}.piega label{display:flex;justify-content:space-between;font-weight:600}.piega output{font-variant-numeric:tabular-nums}
input[type=range]{appearance:none;-webkit-appearance:none;width:100%;height:44px;background:linear-gradient(var(--ink),var(--ink)) 0 50%/100% 2px no-repeat;padding:0;border:0;min-height:0;display:block;cursor:ew-resize}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:30px;height:30px;background:var(--ink);border:0;border-radius:0;transform:rotate(calc(var(--q,1)*90deg))}input[type=range]::-moz-range-thumb{width:30px;height:30px;background:var(--ink);border:0;border-radius:0}
.metalli{display:flex;gap:4px}.metalli button{padding:10px 14px 10px 10px;min-height:48px;display:flex;align-items:center;gap:10px;font-weight:600;text-align:left}.metalli i{width:26px;height:26px;background:var(--c)}.metalli [aria-pressed=true]{background:var(--ink);color:#fff}
@media (hover:hover) and (pointer:fine){.metalli button:not([aria-pressed=true]):hover{background:rgba(0,0,0,.12)}}
.lead{font-size:clamp(20px,1.7vw,26px);line-height:1.42;max-width:32em}
.spessi .righe{margin-top:clamp(40px,5vw,80px);display:grid;gap:clamp(18px,2.2vw,34px)}
.riga{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr) auto;gap:24px;align-items:end;font-size:19px}.riga b{font-size:clamp(20px,1.8vw,28px);font-family:"Anybody";font-weight:700;font-variation-settings:'wdth' 90}.riga small{display:block;font-size:16px;color:var(--soft)}
.riga i{display:block;height:calc(var(--mm)*.26vw);min-height:calc(var(--mm)*1.6px);background:linear-gradient(180deg,#ffffffb0,#fff0 12% 86%,#00000040),repeating-linear-gradient(90deg,#ffffff24 0 1px,#0000 1px 3px,#0000001c 3px 4px,#0000 4px 7px),var(--c)}
.num{font-size:clamp(28px,3.6vw,60px);line-height:.8;font-variation-settings:'wdth' 80;min-width:3.2em;text-align:right}
.reparti{background:var(--ink);color:#fff;overflow:hidden}
.fila{display:flex;gap:clamp(16px,2vw,34px);padding:0 var(--gut)}
.tira{height:100vh;display:flex;align-items:center}.tira .fila{width:max-content;height:100vh;align-items:stretch;padding-block:104px 44px}
.reparti article{flex:none;width:min(74vw,900px);display:grid;grid-template-rows:minmax(0,1fr) auto;gap:22px}
.reparti .foto{overflow:hidden;position:relative;min-height:300px;background:#26221f}.reparti .foto>img,.reparti .foto .vid{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;aspect-ratio:auto}
.reparti .giu{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:24px}.reparti h2{font-size:clamp(28px,3vw,50px)}.reparti h3{font-size:clamp(26px,2.5vw,42px);line-height:1}.reparti p{color:#d5d0cb;font-size:17px}
.tubo{background:#fff}.tubo .grande{position:relative;margin-top:clamp(10px,2vw,30px);overflow:hidden}.tubo .grande img{width:100%}
.tubo .g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,70px);margin-top:clamp(30px,4vw,60px)}.tubo figure{overflow:hidden}.tubo figcaption{padding-top:16px;font-size:19px;max-width:36ch}
.dati{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:clamp(40px,5vw,80px)}.dati b{display:block;font-family:"Anybody";font-weight:800;font-size:clamp(34px,4.4vw,74px);line-height:.95;letter-spacing:-.03em;font-variation-settings:'wdth' 78}.dati span{color:var(--soft)}
.fuoco{position:relative;height:210vh;background:#06070d;color:#fff}.fuoco .ferm{position:sticky;top:0;height:100svh;overflow:hidden}.fuoco .ferm>img{width:100%;height:100%;object-fit:cover;filter:brightness(calc(.42 + var(--q,1)*.7))}
.fuoco .vid{position:absolute;inset:0;height:100%;width:100%;aspect-ratio:auto;mix-blend-mode:screen}.fuoco .vid video{object-position:50% 40%}
.fuoco .scritta{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(40px,8vh,90px);z-index:2;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(24px,5vw,90px);align-items:end;pointer-events:none}.fuoco p{font-size:19px;max-width:44ch;background:rgba(6,7,13,.62);padding:20px 24px}
.cordone{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr)}.cordone img{width:100%;height:100%;object-fit:cover}.cordone>div{overflow:hidden;min-height:min(70vh,640px)}.cordone .t{background:var(--rosso);padding:clamp(34px,5vw,90px) var(--gut) clamp(34px,5vw,80px) clamp(24px,4vw,70px);display:flex;flex-direction:column;justify-content:flex-end;gap:20px}.cordone h2{font-size:clamp(32px,3.6vw,60px)}.cordone p{font-size:19px;max-width:38ch}
.storia .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(14px,2vw,30px);margin-top:clamp(40px,5vw,80px);align-items:end}.storia figure:nth-child(1){grid-column:1/5}.storia figure:nth-child(2){grid-column:5/13}.storia figure img{width:100%;aspect-ratio:var(--r);object-fit:cover}.storia figcaption{padding-top:12px;color:var(--soft)}
.insegna{overflow:hidden;height:min(56vw,80vh)}.insegna img{width:100%;height:114%;object-fit:cover}
.parco{background:#fff}.parco .two{align-items:center}.parco figure{overflow:hidden}.parco img{width:100%;aspect-ratio:16/10;object-fit:cover}.parco p+p{margin-top:18px}
.faq details{border-bottom:2px solid var(--ink)}.faq summary{padding:22px 0}.faq h3{font-size:22px;line-height:1.25;letter-spacing:-.01em;font-variation-settings:'wdth' 88}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--rosso)}.end .lead{margin:22px 0 34px}.end form{--err:#4d0700;--focus:#15120f}.end input,.end textarea{background:#fff;border:0}.end label{font-weight:600}
footer{background:var(--ink);color:#d5d0cb;padding:30px 0;font-size:15px}
@media (max-width:960px){.nav{padding:10px var(--gut)}.logo svg{height:40px}
.hero{height:auto;min-height:0;padding-top:56svh}.hero canvas{height:58svh;inset:0 0 auto}.ferma{width:100%;height:54svh}.testi{position:relative;left:0;right:0;bottom:0;margin:0 var(--gut);padding-bottom:36px}
h1{font-size:clamp(50px,14.6vw,120px)}h1 span{transform-origin:0 50%}.banco{grid-template-columns:minmax(0,1fr);gap:18px;margin-top:0;margin-bottom:22px}.testi{display:flex;flex-direction:column}.banco{order:-1}.piega{justify-self:stretch;width:100%}.metalli{justify-content:space-between}.metalli button{padding:8px 6px;flex-direction:column;gap:5px;font-size:14px;flex:1;text-align:center}
.riga{grid-template-columns:minmax(0,1fr) auto;gap:10px 20px}.riga i{grid-column:1/-1;order:3}.num{text-align:right}
.reparti{padding-block:80px}.fila{overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:var(--gut)}.reparti article{width:84vw;scroll-snap-align:start;grid-template-rows:62vw auto}.reparti .giu{grid-template-columns:minmax(0,1fr);gap:10px}.reparti .foto{min-height:0}
.dati{grid-template-columns:repeat(2,minmax(0,1fr))}.tubo .g{grid-template-columns:minmax(0,1fr)}.fuoco{height:auto}.fuoco .ferm{position:relative}.fuoco .scritta{grid-template-columns:minmax(0,1fr);bottom:90px}.cordone{grid-template-columns:minmax(0,1fr)}.cordone>div{min-height:0}.cordone>div:first-child{height:70vw}.storia figure:nth-child(n){grid-column:1/-1}.storia figure:nth-child(1){max-width:70%}}
"""
MET = [('Acciaio','#9ba1a5','.4'),('Inox','#d3d8db','.2'),('Alluminio','#e4e7e9','.36'),('Rame','#c4674a','.24'),('Ottone','#dcae3c','.26')]
SP = [('Acciaio al carbonio','S235, S275, S355, Strenx, Domex',20,'#7c858b'),('Acciaio inossidabile','AISI 304, 316, 430',20,'#b9c0c4'),('Alluminio','5754, 5083',12,'#d3d7d9'),('Rame','',8,'#c4693c'),('Ottone','',8,'#c99a2e')]
def vid(i, w=1280, hh=720): return video(f'video/{i}.mp4', f'img/v-{i}.jpg', w, hh)
REP = [('Taglio laser piano',img('laser.jpg',1178,827,'Il magazzino automatico che alimenta il laser piano'),'Tre macchine, fogli fino a 4 × 2 metri. Il magazzino carica le lamiere da solo e i pezzi escono già divisi.'),
 ('Piega',img('piega.jpg',1600,1045,'La pressa piegatrice TruBend 5320 nell’officina LCM'),'Dieci presse piegatrici, fino a 3 metri e 320 tonnellate. Un laser controlla l’angolo mentre la lamiera si piega.'),
 ('Piega robotizzata',img('robot.jpg',990,654,'Un robot giallo carica una pressa piegatrice'),'Per le serie il robot prende il pezzo, lo gira e lo impila. Regge fino a 45 chili.'),
 ('Punzonatura',img('punzoni.jpg',800,500,'La punzonatrice rossa Amada al lavoro su un foglio'),'Fori ripetuti, asole e piccole imbutiture su punzonatrice a controllo numerico.'),
 ('Calandratura',img('calandra.jpg',800,500,'Un cono di lamiera appena uscito dalla calandra'),'Cilindri, coni e forme asimmetriche, fino a 2 metri di larghezza e 6 millimetri di spessore.'),
 ('Stampaggio',img('presse.jpg',800,500,'Una pila di piastre forate appena stampate'),'Presse da 20 e 80 tonnellate per forare, tranciare e imbutire quando i pezzi sono tanti.')]
FAQ = [('Basta un campione o serve il disegno?','Basta anche il pezzo. Se avete un file 2D o 3D partiamo da quello, altrimenti l’ufficio tecnico lo ricava dal campione.'),
 ('Fate anche poche unità?','Sì, dalla campionatura alla serie. Il magazzino di lamiera ci permette di partire senza aspettare il materiale.'),
 ('Consegnate il pezzo finito?','Sì: saldato, zincato, verniciato, con serrature, guarnizioni o ruote montate. I trattamenti li seguiamo noi con partner che lavorano con LCM da trent’anni.'),
 ('Fate consegne?','Sì, con camion nostri.')]
P = ['M12 617H34V838H166V855H12Z','M52 615H167V660H150V633H72V803H150V773H167V820H52Z','M87 662H103L118.5 696 134 662H150V772H133V708L118.5 738 104 708V772H87Z']
logo = f'<svg viewBox="12 615 155 240" aria-hidden="true"><path d="{"".join(P)}"/></svg><span>Lavorazioni<br>Costruzioni<br>Meccaniche</span><span class="sr">LCM Lamiere</span>'
html = head(title='LCM Lamiere, lavorazione lamiera a San Gimignano', desc='Taglio laser di lamiere e tubi, piega fino a 320 tonnellate, saldatura, calandratura e pezzi finiti su disegno. A San Gimignano (Siena) dal 1978.', theme='#f23a17', letter='L',
 fonts='family=Albert+Sans:wght@400;600;700&family=Anybody:wdth,wght@50..150,600..900', css=CSS, faq=FAQ, js=['../shared/js/three-siti.min.js','../shared/js/scene3d.js','sito.js'],
 ld={'@type':'Organization','name':'LCM Lamiere Srl','telephone':'+39 0577 989234','email':'info@lcmlamiere.it','vatID':'01150950523','foundingDate':'1978','address':{'@type':'PostalAddress','streetAddress':'Località Cusona 42','postalCode':'53037','addressLocality':'San Gimignano','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{moto.HTML}
{nav([('#reparti','Reparti'),('#tubo','Tubo'),('#saldatura','Saldatura'),('#azienda','Azienda')],'Mandate il disegno','0577 989234',logo)}
<main id="main">
<section class="hero"><img class="ferma" src="img/tubo6.jpg" width="1600" height="1060" alt="Un foro svasato tagliato al laser"><canvas data-lamiera aria-hidden="true"></canvas>
<div class="testi"><h1 data-largo><span>Dal foglio</span><span>al pezzo</span></h1><p class="intro">Tagliamo, pieghiamo e saldiamo lamiera su vostro disegno o campione, dal 1978, a San Gimignano.</p><a class="btn" href="#contatti">Mandate il disegno</a>
<div class="banco"><div class="metalli" role="group" aria-label="Metallo">{''.join(f'<button type="button" data-metallo data-col="{c}" data-rug="{r}" aria-pressed="{str(i==0).lower()}" style="--c:{c}"><i></i>{n}</button>' for i,(n,c,r) in enumerate(MET))}</div><div></div>
<div class="piega"><label for="angolo">Piegate voi <output data-gradi>90°</output></label><input id="angolo" type="range" min="0" max="90" value="90" data-angolo></div></div></div></section>
<section class="spessi pad"><div class="wrap"><div class="two"><h2 data-split>Fin dove arriva il laser</h2><p class="lead">Lo spessore massimo di taglio per ogni metallo. Le barre qui sotto sono in proporzione tra loro.</p></div>
<div class="righe">{''.join(f'<div class="riga"><div><b>{n}</b><small>{k}</small></div><i data-apri="destra" style="--mm:{mm};--c:{c}"></i><span class="num">{mm} mm</span></div>' for n,k,mm,c in SP)}</div></div></section>
<section class="reparti" id="reparti" data-striscia><div class="fila" data-fila><article><div class="foto">{vid(2247)}</div><div class="giu"><h2>I reparti, uno dopo l’altro</h2><p>Il materiale entra da una parte e il pezzo esce dall’altra, senza lasciare Cusona.</p></div></article>{''.join(f'<article><div class="foto">{f}</div><div class="giu"><h3>{n}</h3><p>{t}</p></div></article>' for n,f,t in REP)}</div></section>
<section class="tubo pad" id="tubo"><div class="wrap"><div class="two"><h2 data-split>Il tubo entra intero ed esce pronto</h2><p class="lead">Tagli inclinati, svasature, filetti e fori formati a caldo si fanno sulla stessa macchina, in un solo passaggio.</p></div><div class="grande"><div data-apri="centro">{img('tubi.jpg',1900,1258,'Tubi tondi, quadri e profili tagliati e forati al laser da LCM')}</div></div>
<div class="g"><figure><div data-apri="su">{img('tubo5.jpg',1600,1060,'Un tubo quadro con fori filettati')}</div><figcaption>I fori si filettano in macchina: la vite entra subito, senza un’altra ripresa.</figcaption></figure><figure><div data-apri="su">{img('tubo6.jpg',1600,1060,'Un foro svasato su tubo')}</div><figcaption>La svasatura la fa il laser, inclinando il raggio.</figcaption></figure></div>
<div class="dati"><div><b>9 m</b><span>tubo in ingresso</span></div><div><b>7 m</b><span>lunghezza lavorata</span></div><div><b>254 mm</b><span>diametro massimo</span></div><div><b>10 mm</b><span>spessore massimo</span></div></div></div></section>
<section class="fuoco" id="saldatura" data-passi="1"><div class="ferm">{img('salda.jpg',1920,1080,'Un saldatore LCM al lavoro, tra le scintille')}{vid(3463,720,1280)}<div class="scritta"><h2>Duemila metri quadri di saldatura</h2><p>MIG, TIG, pulsato e laser da 1500 watt. I saldatori sono certificati e rinnovano la qualifica ogni due anni. Quattro impianti robotizzati seguono le serie e l’alluminio di grosso spessore.</p></div></div></section>
<section class="cordone"><div>{img('cordoni.jpg',1196,789,'Cordoni di saldatura regolari su un anello di alluminio','" data-drift="')}</div><div class="t"><h2>Cordoni così, uno accanto all’altro</h2><p>Sono su un pezzo di alluminio spesso, saldato dal robot nel nostro reparto. È la lavorazione su cui ci siamo specializzati.</p></div></section>
<section class="parco pad"><div class="wrap"><div class="two even"><figure><div data-apri="destra">{vid(2244)}</div></figure><div><h2 data-split>Cinquecento tonnellate già in casa</h2><p class="lead" style="margin-top:24px">Il magazzino copre gli spessori e le qualità più usate, per accorciare i tempi tra l’ordine e il primo taglio.</p><p>L’ufficio tecnico lavora in 2D e 3D: controlla il vostro file, propone dove conviene piegare invece di saldare e prepara i programmi per le macchine.</p></div></div>
<div class="two even" style="margin-top:clamp(50px,7vw,110px)"><div><h2 data-split>Finito vuol dire finito</h2><p class="lead" style="margin-top:24px">Zincatura, verniciatura, serrature, guarnizioni, ruote. Il pezzo può arrivarvi montato e pronto da vendere.</p><p>I trattamenti li affidiamo a partner che conosciamo da trent’anni, le consegne le facciamo con i nostri camion.</p></div><figure><div data-apri="sinistra">{img('verniciati.jpg',800,500,'Staffe verniciate nere e zincate su un piano di lamiera')}</div></figure></div></div></section>
<section class="insegna">{img('insegna.jpg',1920,549,'L’insegna LCM ritagliata al laser in una lastra arrugginita','" data-drift="')}</section>
<section class="storia pad" id="azienda"><div class="wrap"><div class="two"><h2 data-split>Due soci nel 1978, i loro figli oggi</h2><p class="lead">LCM nasce in località Cusona come piccola officina di carpenteria. Le macchine sono cambiate tutte, l’indirizzo e le famiglie no.</p></div><div class="g"><figure>{img('vecchia.jpg',473,473,'I capannoni LCM dall’alto in una vecchia fotografia','" style="--r:1')}<figcaption>I primi capannoni</figcaption></figure><figure>{img('sede.jpg',1170,799,'La sede LCM oggi','" style="--r:16/10')}<figcaption>La sede oggi</figcaption></figure></div></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandate il disegno</h2><p class="lead">DXF, STEP, PDF o una foto con le misure scritte a penna. Diteci metallo, spessore e quanti pezzi.</p><address>Località Cusona 42<br>53037 San Gimignano (Siena)<br><a href="tel:+390577989234">0577 989234</a><br><a href="mailto:info@lcmlamiere.it">info@lcmlamiere.it</a><br>Dal lunedì al venerdì, 8:00-12:30 e 13:30-17:00</address></div>{form('info@lcmlamiere.it','Richiesta di preventivo dal sito','Che pezzo vi serve?','Preparate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>LCM Lamiere Srl, P.IVA 01150950523</span><span>Foto: archivio LCM. I video sono illustrativi.</span></div></footer>
</body></html>"""
write('lcm-lamiere/index.html', html)
