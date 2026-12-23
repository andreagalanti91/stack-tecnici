"""CMC Verniciature Industriali, Monteriggioni.
Direzione: officina chiara e pulita, un solo colore vivo che è quello scelto da chi guarda e tinge tutta la pagina.
Momento forte: i pezzi appesi al trasportatore si verniciano con il puntatore, poi il forno fonde la polvere."""
from comune import *
import moto
CSS = OSSA + moto.CSS + """
@property --tinta{syntax:'<color>';inherits:true;initial-value:#e2580f}
:root{--tinta:#e2580f;--bg:color-mix(in oklab,var(--tinta) 4%,#f1f4f6);--chiaro:color-mix(in oklab,var(--tinta) 7%,#e3e8eb);--notte:color-mix(in oklab,var(--tinta) 6%,#101316);--ink:#14171a;--soft:#4b5258;--focus:#0a56c9;--err:#a3190f;--gut:clamp(20px,4vw,64px);--max:1440px;--font:"Rethink Sans",system-ui,sans-serif;transition:--tinta .9s cubic-bezier(.23,1,.32,1)}
h1,h2,h3{font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(38px,5.6vw,92px);line-height:.96}
.btn{background:var(--ink);color:#fff;border-radius:99px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#3b4349}}
.nav{top:0;left:0;right:0;height:72px;padding:0 var(--gut);background:var(--bg)}
.logo img{width:112px;height:auto;mix-blend-mode:multiply}
.nav nav a{font-weight:500}.nav .btn{min-height:42px}
#menu{background:var(--bg)}#menu a{font-weight:700;letter-spacing:-.03em}
.hero{position:relative;height:100svh;min-height:640px;overflow:hidden}
.hero canvas{position:absolute;left:0;top:72px;width:100%;height:calc(100% - 72px);opacity:0;transition:opacity .5s;touch-action:pan-y}.hero canvas.pronta{opacity:1}
.ferma{position:absolute;inset:72px 0 auto;width:100%;height:52%;object-fit:cover;object-position:50% 60%}.con3d .ferma{display:none}
.sotto{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(22px,4.4vh,48px);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:30px;align-items:end;pointer-events:none}.sotto a,.sotto button{pointer-events:auto}
h1{font-size:clamp(52px,min(9.4vw,17vh),176px);line-height:.88;letter-spacing:-.052em;max-width:6.3em}
.sotto p{font-size:clamp(17px,1.35vw,21px);line-height:1.4;max-width:34ch;margin:clamp(16px,2.6vh,28px) 0 22px}
.colori{background:var(--bg);border-radius:22px;padding:18px 20px;width:308px}
.colori p{font-size:15px;margin:0;line-height:1.35}.colori [data-stato]{min-height:2.7em;color:var(--soft)}
.colori b{display:block;font-size:22px;letter-spacing:-.02em;margin:2px 0 12px}
.ral{display:flex;justify-content:space-between}
.ral button{width:36px;height:36px;border-radius:50%;background:var(--c);box-shadow:inset 0 0 0 1px rgba(0,0,0,.18);transition:transform .2s cubic-bezier(.23,1,.32,1),box-shadow .2s;position:relative}
.ral button::after{content:"";position:absolute;inset:-4px}
.ral [aria-checked=true]{box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--ink)}
@media (hover:hover) and (pointer:fine){.ral button:hover{transform:scale(1.12)}}
.nuvola{background:var(--notte);color:#fff;padding-bottom:clamp(80px,10vw,150px)}
.nuvola .film{height:min(100vh,62vw);overflow:hidden}.nuvola .vid{height:100%;aspect-ratio:auto}
.nuvola .frase{font-size:clamp(30px,4.2vw,68px);line-height:1.08;letter-spacing:-.035em;font-weight:600;max-width:21em;margin-top:clamp(50px,7vw,110px)}
.ciclo{background:var(--notte);color:#fff;position:relative}
.palco{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);min-height:100svh}
.lato{padding:clamp(100px,14vh,150px) var(--gut) clamp(30px,6vh,60px);display:flex;flex-direction:column;justify-content:space-between;gap:36px}
.lato h2{font-size:clamp(24px,1.9vw,30px);letter-spacing:-.03em;line-height:1.15;max-width:15em;color:#ccd2d6}
.fasi{display:grid}.fasi>div{grid-area:1/1}
.fasi h3{font-size:clamp(28px,3.7vw,60px);line-height:1.02;margin-bottom:14px}.fasi p{max-width:36ch;color:#ccd2d6;font-size:20px}.fasi .gradi{display:block;font-size:clamp(52px,6.6vw,112px);line-height:.95;font-weight:700;letter-spacing:-.06em;color:color-mix(in oklab,var(--tinta) 78%,#fff);margin-bottom:12px;font-variant-numeric:tabular-nums}
.gradi small{display:block;font-size:19px;letter-spacing:-.01em;font-weight:500;color:#fff;margin-top:8px;line-height:1.3}
.punti{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}.punti button{height:44px;padding:0;position:relative}.punti button::before{content:"";position:absolute;left:0;right:0;top:20px;height:4px;border-radius:2px;background:#ffffff38}.punti button::after{content:"";position:absolute;left:0;right:0;top:20px;height:4px;border-radius:2px;background:color-mix(in oklab,var(--tinta) 78%,#fff);transform:scaleX(0);transform-origin:0 50%;transition:transform .5s cubic-bezier(.77,0,.175,1)}.punti .ora::after,.punti .fatto::after{transform:none}
.quadri{position:relative;overflow:hidden;min-height:60vh}.quadri img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.legati{height:520vh}.legati .palco{position:sticky;top:0;height:100svh}
.legati .fasi>div{opacity:0;transform:translateY(26px);visibility:hidden;transition:opacity .18s,transform .18s,visibility 0s .18s}.legati .fasi>.ora{opacity:1;transform:none;visibility:visible;transition:opacity .45s .14s,transform .6s .14s cubic-bezier(.23,1,.32,1)}
.legati .quadri img{clip-path:inset(0 0 100% 0);transform:scale(1.12);transition:clip-path .9s cubic-bezier(.77,0,.175,1),transform 1.4s cubic-bezier(.23,1,.32,1)}.legati .quadri .ora,.legati .quadri .fatto{clip-path:inset(0);transform:none}
.ciclo:not(.legati) .fasi>div{grid-area:auto;margin-bottom:30px}.ciclo:not(.legati) .punti{display:none}.ciclo:not(.legati) .quadri img:not(:first-child){display:none}
.lead{font-size:clamp(20px,1.7vw,26px);line-height:1.4;max-width:34em}
.scala{margin-top:clamp(50px,7vw,110px);position:relative}
.trave{height:clamp(12px,1.9vw,30px);background:linear-gradient(180deg,color-mix(in oklab,var(--tinta) 70%,#fff),var(--tinta) 40%,color-mix(in oklab,var(--tinta) 80%,#000));border-radius:2px}
.scala .giu{display:flex;align-items:flex-end;gap:5%;margin-top:clamp(28px,4vw,64px);border-bottom:2px solid var(--ink)}
.lastra{width:32%;aspect-ratio:3.2/1.8;background:var(--tinta);border-radius:3px 3px 0 0}
.omino{width:5.6%;fill:var(--ink);display:block}
.scala b{font-size:clamp(20px,2.2vw,34px);letter-spacing:-.03em;line-height:1.1;display:block}.scala p{max-width:26ch;margin-bottom:14px;line-height:1.4}.scala .voce{padding-bottom:16px;flex:1}
.lunga{position:relative;height:min(88vh,66vw);overflow:hidden}.lunga img{width:100%;height:100%;object-fit:cover}
.doppia{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,5vw,90px);padding-block:clamp(40px,5vw,80px)}.doppia p{font-size:19px;max-width:44ch}
.liquido{background:var(--chiaro)}
.liquido .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.5vw,24px);margin-top:clamp(40px,5vw,80px);align-items:start}
.liquido figure{overflow:hidden;border-radius:14px}.liquido figure img{width:100%;height:100%;object-fit:cover}
.liquido figure:nth-child(1){grid-column:1/8;aspect-ratio:7/5}.liquido figure:nth-child(2){grid-column:8/13;aspect-ratio:5/4;margin-top:clamp(40px,8vw,130px)}.liquido figure:nth-child(3){grid-column:3/8;aspect-ratio:5/4}
.liquido .g>p{grid-column:8/13;font-size:19px;align-self:center;max-width:36ch}
.oltre .sc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(30px,6vw,100px);margin-top:clamp(36px,5vw,70px);align-items:center}
.oltre button{display:block;width:100%;text-align:left;padding:20px 0;border-bottom:1px solid color-mix(in oklab,var(--ink) 22%,transparent)}.oltre button b{display:block;font-size:clamp(24px,2.5vw,38px);letter-spacing:-.035em;line-height:1.1;transition:transform .35s cubic-bezier(.23,1,.32,1)}.oltre button span{display:block;margin-top:8px;color:var(--soft);max-width:44ch}.oltre [aria-pressed=true] b{transform:translateX(16px)}.oltre [aria-pressed=true]{box-shadow:inset 5px 0 0 var(--tinta)}.oltre [aria-pressed=true] span{padding-left:16px}
.oltre .viste{position:relative;aspect-ratio:1/1;border-radius:14px;overflow:hidden}.oltre .viste img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .4s,transform .8s cubic-bezier(.23,1,.32,1)}.oltre .viste .on{opacity:1;transform:none}
.verde{position:relative;color:#fff;background:var(--notte)}.verde .vid{position:absolute;inset:0;aspect-ratio:auto;height:100%}.verde .vid::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,14,12,.86),rgba(10,14,12,.5) 60%,rgba(10,14,12,.1))}
.verde .wrap{position:relative;z-index:1;min-height:92vh;display:flex;flex-direction:column;justify-content:center;pointer-events:none}.verde h2{max-width:8em}.verde ul{margin-top:36px;display:grid;gap:14px;font-size:20px;max-width:36em}
.casa .tubo{position:relative;padding:0;aspect-ratio:16/9;border-radius:14px;overflow:hidden;margin-top:clamp(36px,5vw,70px);display:block;width:100%;background:#000}.casa .tubo img{width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.23,1,.32,1)}.casa .tubo span{position:absolute;left:24px;bottom:24px;background:#fff;color:var(--ink);border-radius:99px;padding:14px 24px 14px 18px;display:flex;gap:10px;align-items:center;font-weight:600}.casa .tubo svg{fill:currentColor}
.casa iframe{width:100%;aspect-ratio:16/9;height:auto;border:0;border-radius:14px;margin-top:clamp(36px,5vw,70px)}
@media (hover:hover) and (pointer:fine){.casa .tubo:hover img{transform:scale(1.03)}}
.faq details{border-bottom:1px solid color-mix(in oklab,var(--ink) 22%,transparent)}.faq summary{padding:22px 0}.faq h3{font-size:22px;line-height:1.25;letter-spacing:-.025em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{position:relative;background:var(--notte);color:#fff;overflow:hidden}.end>.vid{position:absolute;inset:0;height:100%;aspect-ratio:auto;opacity:.75}.end .wrap{position:relative;z-index:1}
.end .lead{margin:22px 0 34px}.end address a{color:#fff}.carta{background:var(--bg);color:var(--ink);border-radius:22px;padding:clamp(22px,3vw,44px)}
.carta input,.carta textarea{background:#fff;border:1px solid #9aa3a9;border-radius:10px}
.carta .scelta{display:flex;align-items:center;gap:12px;font-weight:600;margin-bottom:18px}.carta .scelta::before{content:"";width:34px;height:34px;border-radius:50%;background:var(--tinta);box-shadow:inset 0 0 0 1px rgba(0,0,0,.18)}
footer{background:var(--notte);color:#c3cacf;padding:30px 0;font-size:15px}
@media (max-width:960px){.nav{height:64px}.hero canvas{top:64px;height:62%}.ferma{top:64px}.hero{height:auto;min-height:0;padding-top:calc(64px + 50svh)}.sotto{position:relative;left:0;right:0;margin:0 var(--gut);padding-bottom:40px;grid-template-columns:minmax(0,1fr);gap:20px}
h1{font-size:clamp(54px,16.4vw,120px)}.colori{width:100%;background:var(--chiaro);order:-1}.colori [data-stato]{min-height:1.4em}.sotto p{margin:14px 0 20px}.colori p{margin:0}
.nuvola .film{height:70svh}.palco{grid-template-columns:minmax(0,1fr);grid-template-rows:46svh minmax(0,1fr)}.quadri{order:-1;min-height:0}.lato{padding:22px var(--gut) 18px;gap:14px}.lato h2{font-size:19px}.fasi h3{font-size:27px;margin-bottom:8px}.fasi p{font-size:16px}.fasi .gradi{font-size:50px;margin-bottom:8px}.gradi small{font-size:16px;margin-top:4px}.legati{height:420vh}
.scala .giu{gap:4%}.scala .voce{font-size:15px}.lunga{height:60svh}.doppia,.oltre .sc{grid-template-columns:minmax(0,1fr)}.liquido figure:nth-child(n){grid-column:1/-1;margin:0}.liquido .g>p{grid-column:1/-1}.oltre .viste{order:-1;aspect-ratio:4/3}
.verde .wrap{min-height:80svh}.verde .vid::after{background:rgba(10,14,12,.66)}}
"""
RAL = [('RAL 2004','Arancio puro','#e2580f'),('RAL 1018','Giallo zinco','#f3c22b'),('RAL 3020','Rosso traffico','#bb1e10'),('RAL 4010','Magenta tele','#bc4077'),('RAL 5015','Blu cielo','#1f7bb8'),('RAL 6018','Verde giallastro','#48a43f'),('RAL 7016','Grigio antracite','#383e42')]
FASI = [('aggancio','Sgrassaggio e fosfatazione','','I pezzi entrano appesi alla catena. Un bagno acido toglie grassi e ossidi e prepara il metallo a tenere la vernice.'),
 ('tunnel','Doppio risciacquo','','Due passaggi con acqua di rete portano via ogni residuo del bagno.'),
 ('rete','Acqua demineralizzata','','Un ultimo risciacquo senza sali, così sulla superficie non restano aloni né depositi.'),
 ('passiva','Passivazione nanotecnologica','','Uno strato sottilissimo protegge il metallo e fa da ponte tra acciaio e vernice.'),
 ('caldo','Asciugatura','120-140 °C<small>per almeno 15 minuti</small>','Il pezzo esce asciutto fino in fondo, anche nelle pieghe e nei fori.'),
 ('polvere','Applicazione della polvere','','Una doppia colonna di pistole automatiche carica la polvere e la deposita sul pezzo collegato a terra.'),
 ('forno','Polimerizzazione','190-200 °C<small>per almeno 20 minuti</small>','La polvere fonde, si distende e indurisce. All’uscita il pezzo è pronto da maneggiare.')]
VIE = [('Controllo dello spessore','Lo strumento legge i micron di vernice direttamente sul pezzo.','spessore','Uno strumento misura lo spessore della vernice su un pannello forato'),
 ('Mascheratura di filetti e fori','Dove la vernice non deve arrivare, non arriva.','strisce','Un operatore CMC aggancia lamiere verniciate alla catena'),
 ('Serigrafia e guarnizioni','Loghi e scritte sui pannelli, guarnizioni in poliuretano dove servono.','pannelli','Un operatore CMC sistema pannelli grigi sulla linea'),
 ('Imballo','I pezzi ripartono protetti, uno per uno.','imballo','Pezzi verniciati avvolti nella plastica')]
FAQ = [('Quanto può essere grande un pezzo?','In linea fino a 3,2 metri di lunghezza per 1,8 di altezza. Nel reparto fuori misura arriviamo a 10 metri e 15 quintali.'),
 ('Proteggete filetti, fori e accoppiamenti?','Sì. Indicateci sul disegno le zone da lasciare senza vernice e le mascheriamo prima dell’applicazione.'),
 ('Le polveri contengono metalli pesanti?','No. Usiamo polveri poliestere senza TGIC e senza metalli pesanti.'),
 ('Quando conviene il liquido?','Quando il pezzo va stuccato e carteggiato, quando non può andare in forno o quando serve un effetto particolare, come la bucciatura.')]
omino = '<svg class="omino" viewBox="0 0 56 175" aria-hidden="true"><circle cx="28" cy="13" r="12"/><path d="M14 29h28c7 0 11 5 11 12v49c0 7-9 7-9 0V52h-2v116c0 9-12 9-12 0v-64h-4v64c0 9-12 9-12 0V52h-2v38c0 7-9 7-9 0V41c0-7 4-12 11-12Z"/></svg>'
html = head(title='CMC Verniciature Industriali, Monteriggioni', desc='Verniciatura industriale a polvere e a liquido a Monteriggioni, Siena. In linea fino a 3,2 × 1,8 metri, fuori misura fino a 10 metri e 15 quintali. ISO 9001.', theme='#c8202b', letter='C',
 fonts='family=Rethink+Sans:wght@400..800', css=CSS, faq=FAQ, js=['../shared/js/three-siti.min.js','../shared/js/scene3d.js','sito.js'],
 ld={'@type':'Organization','name':'CMC Srl','telephone':'+39 0577 306124','email':'info@cmcgroup.it','vatID':'01016350520','address':{'@type':'PostalAddress','streetAddress':'Strada dei Laghi 52','postalCode':'53035','addressLocality':'Monteriggioni','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{moto.HTML}
{nav([('#polveri','Polveri'),('#fuori-misura','Fuori misura'),('#liquido','Liquido'),('#azienda','Azienda')],'Chiedete un preventivo','0577 306124','<img src="img/logo.jpg" width="216" height="81" alt="CMC Verniciatura Industriale">')}
<main id="main">
<section class="hero"><img class="ferma" src="img/strisce.jpg" width="997" height="800" alt="Lamiere appese alla catena di verniciatura CMC"><canvas data-pezzi aria-hidden="true"></canvas>
<div class="sotto"><div><h1 data-intro>Prima polvere, poi colore</h1><p>Verniciatura industriale a Monteriggioni, a polvere e a liquido, dalla staffa al profilo di dieci metri.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div>
<div class="colori"><p data-stato>Scegliete un colore</p><b data-nome-ral>{RAL[0][0]}, {RAL[0][1].lower()}</b><div class="ral" role="radiogroup" aria-label="Colore della vernice">{''.join(f'<button type="button" role="radio" aria-checked="{str(i==0).lower()}" aria-label="{r}, {n.lower()}" data-ral="{r}" data-nome="{n}" data-hex="{c}" style="--c:{c}"></button>' for i,(r,n,c) in enumerate(RAL))}</div></div></div></section>
<section class="nuvola"><div class="film"><div data-apri="centro" style="height:100%">{video('video/51810.mp4','img/v-51810.jpg')}</div></div><div class="wrap"><p class="frase" data-bright>Ogni granello parte dalla pistola con una carica elettrica. Il metallo, collegato a terra, lo attira anche dietro, anche negli angoli. Poi il calore lo scioglie e la polvere diventa una pelle continua.</p></div></section>
<section class="ciclo" id="polveri" data-passi="7"><div class="palco"><div class="lato"><h2>Sette passaggi, senza scendere dalla catena</h2><div class="fasi">{''.join(f'<div data-passo="{i}">{f"<span class=gradi>{t}</span>" if t else ""}<h3>{n}</h3><p>{x}</p></div>' for i,(k,n,t,x) in enumerate(FASI))}</div><div class="punti">{''.join(f'<button type="button" data-passo="{i}" data-vai="{i}" aria-label="{n}"></button>' for i,(k,n,t,x) in enumerate(FASI))}</div></div>
<div class="quadri" aria-hidden="true">{''.join(f'<img data-passo="{i}" src="img/{k}.jpg" width="1200" height="800" alt="" loading="lazy">' for i,(k,n,t,x) in enumerate(FASI))}</div></div></section>
<section class="pad" id="fuori-misura"><div class="wrap"><div class="two"><h2 data-split>Se non entra in linea, ha il suo reparto</h2><p class="lead">Profili, travi e strutture saldate si lavorano a mano, uno alla volta: fosfatazione a 80-100 °C, primer cotto a 150 °C, pistola manuale e forno statico fino a 190 °C.</p></div>
<div class="scala"><b>Fuori misura: 10 metri, 15 quintali</b><div class="trave" data-apri="destra" style="margin-top:14px"></div><div class="giu"><div class="lastra" data-apri="su"></div><div class="voce"><b>In linea: 3,2 × 1,8 metri</b><p>Le misure sono in scala tra loro.</p></div>{omino}</div></div></div></section>
<section class="lunga"><img src="img/fm3.jpg" width="1195" height="800" alt="Profili di acciaio lunghi dieci metri nel reparto fuori misura di CMC" loading="lazy" data-drift style="height:112%"></section>
<section class="liquido pad" id="liquido"><div class="wrap"><div class="two"><h2 data-split>A liquido, con la mano di chi sa</h2><p class="lead">Carteggiatura, stuccatura, primer, poi smalti acrilici o all’acqua. Anche con effetti come la bucciatura, che la polvere non dà.</p></div>
<div class="g"><figure>{img('l1.jpg',1111,800,'Un verniciatore CMC spruzza la vernice liquida su un pezzo in cabina')}</figure><figure>{img('l4.jpg',1200,800,'Basamenti verniciati in bianco in fila ad asciugare')}</figure><figure>{img('l5.jpg',973,800,'Il verniciatore ripassa il bordo di un basamento')}</figure><p>Ogni pezzo si gira, si guarda in controluce e si ripassa. È il modo giusto per prototipi, carter e basamenti che restano in vista.</p></div></div></section>
<section class="oltre pad"><div class="wrap"><h2 data-split>Il resto lo facciamo qui</h2><div class="sc" data-picker data-start="0"><div>{''.join(f'<button type="button" data-pick="{i}"><b>{n}</b><span>{t}</span></button>' for i,(n,t,k,a) in enumerate(VIE))}</div><div class="viste">{''.join(f'<img data-panel="{i}" src="img/{k}.jpg" width="1100" height="800" alt="{a}" loading="lazy">' for i,(n,t,k,a) in enumerate(VIE))}</div></div></div></section>
<section class="verde">{video('video/51823.mp4','img/v-51823.jpg')}<div class="wrap pad"><h2 data-split>La polvere che cade torna in pistola</h2><ul><li>Recupero quasi totale della polvere che non si deposita sul pezzo.</li><li>Polveri poliestere senza TGIC e senza metalli pesanti.</li><li>Impianti di abbattimento sulle emissioni.</li></ul></div></section>
<section class="casa pad" id="azienda"><div class="wrap"><div class="two"><h2 data-split>Strada dei Laghi, Monteriggioni</h2><div><p class="lead">Qualità certificata ISO 9001 dal novembre 2011. Lavoriamo per chi costruisce macchine, arredi, veicoli e impianti.</p><p style="margin-top:18px">CMC fa gruppo con CMC Components, CMC Applicazioni in Resina e Chedin: componenti, resine e verniciatura con lo stesso interlocutore.</p></div></div>
<button class="tubo" type="button" data-tubo="iVE5d8QFhsI" data-titolo="Video di CMC Verniciature">{img('linea.jpg',1440,500,'La linea di verniciatura CMC vista dall’alto')}<span>{ico('play')}Guardate il nostro video</span></button></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti">{video('video/51801.mp4','img/v-51801.jpg')}<div class="wrap two even"><div><h2>Mandateci il disegno</h2><p class="lead">Misure, materiale, colore e quantità: con questi quattro dati prepariamo il preventivo.</p><address>Strada dei Laghi 52<br>53035 Monteriggioni (Siena)<br><a href="tel:+390577306124">0577 306124</a><br><a href="tel:+390577307740">0577 307740</a><br><a href="mailto:info@cmcgroup.it">info@cmcgroup.it</a></address></div><div class="carta"><p class="scelta" data-nome-ral>{RAL[0][0]}, {RAL[0][1].lower()}</p>{form('info@cmcgroup.it','Richiesta di verniciatura dal sito','Pezzi, misure, colore e quantità','Chiedete un preventivo')}</div></div></section>
</main>
<footer><div class="wrap"><span>CMC Srl, P.IVA 01016350520</span><span>Foto dei reparti: archivio CMC. I video delle polveri sono illustrativi, i colori a schermo indicativi.</span></div></footer>
</body></html>"""
write('cmc-verniciature/index.html', html)
