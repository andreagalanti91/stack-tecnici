"""IM.EL.: impianti elettrici, termoidraulici, speciali e dell'aria a Barberino Tavarnelle.
Direzione: il verde lime e il blu del loro marchio; una casa in sezione con i bordi blu come nei disegni tecnici.
Momento forte: gli impianti si disegnano dentro i muri uno alla volta, poi viene sera e la casa si accende.
Foto: sito attuale di IM.EL. Video Mixkit, licenza gratuita commerciale: 4880, 10342, 1437, 3891."""
from comune import *
from fermo import JS
CSS = OSSA + """
:root{--bg:#f7f9ef;--ink:#142646;--soft:#4a5975;--lime:#d5e39c;--blu:#1f56a0;--focus:#1f56a0;--err:#b3190c;--gut:clamp(20px,3.4vw,60px);--max:1560px;--font:"Parkinsans",system-ui,sans-serif}
body{font-size:17.5px}
h1,h2{font-weight:600;letter-spacing:-.045em}
h2{font-size:clamp(36px,4.8vw,84px);line-height:1.02}
h3{font-weight:600;letter-spacing:-.025em}
.btn{background:var(--blu);color:#fff;border-radius:12px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--ink)}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);transition:background-color .2s,color .2s}.nav.notte{color:#fff}.nav.su{background:var(--bg);color:var(--ink)}
.logo{font-size:27px;font-weight:700;letter-spacing:-.04em;color:var(--blu)}.nav.notte:not(.su) .logo{color:#fff}
#menu{background:var(--ink);color:#fff}.nav:has([aria-expanded=true]),.nav:has([aria-expanded=true]) .logo{background:none!important;color:#fff!important}
.hero{position:relative;background:var(--lime)}.palco{position:relative;overflow:hidden}
.palco canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden}.hero.viva canvas{opacity:1;visibility:visible}.gira{cursor:grab}.gira:active{cursor:grabbing}
.passo{padding:30px var(--gut);max-width:820px}.passo:first-of-type{padding-top:120px}
.passo h1{font-size:clamp(44px,min(5.3vw,10.4svh),98px);line-height:.98}.passo h2{font-size:clamp(40px,min(4.5vw,9svh),84px)}
.passo p{font-size:clamp(17px,1.25vw,20px);max-width:27em;margin-top:22px;line-height:1.5}.passo .btn{margin-top:26px}
.passo h2 i{display:block;width:.62em;height:.17em;border-radius:1em;background:var(--c);margin-bottom:.28em}
.vai{display:flex;flex-wrap:wrap;gap:8px;margin-top:34px}.vai button{display:flex;align-items:center;gap:12px;min-height:48px;padding:0 18px 0 14px;border-radius:12px;background:#fff;font-weight:600;transition:transform .16s,background-color .16s}.vai button:active{transform:scale(.97)}.vai i{width:26px;height:7px;border-radius:9px;background:var(--c)}
@media (hover:hover) and (pointer:fine){.vai button:hover{background:var(--bg)}}
.ferma{width:min(100%,1000px);margin:0 auto}
.hero.viva{height:760svh}.hero.viva .palco{position:sticky;top:0;height:100svh}.hero.viva .ferma{display:none}
.hero.viva .passo{position:absolute;left:0;top:50%;transform:translateY(-46%);width:min(41%,700px);padding:0 0 0 var(--gut);z-index:2;pointer-events:none}.hero.viva .passo>*{pointer-events:auto}.hero.viva .passo~.passo{visibility:hidden}
.hero.viva.sera .passo:last-of-type{color:#fff}.sera .passo .btn{background:var(--lime);color:var(--ink)}
.lav .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(30px,4vw,64px) clamp(14px,1.8vw,30px);margin-top:clamp(40px,5vw,90px);align-items:end}
.lav img{width:100%;height:100%;object-fit:cover;border-radius:14px}.lav figure>div{overflow:hidden;border-radius:14px}.lav figcaption{padding-top:14px;display:grid;grid-template-columns:auto 1fr;gap:0 14px;align-items:baseline}.lav figcaption i{width:26px;height:7px;border-radius:9px;background:var(--c);transform:translateY(-3px)}.lav h3{font-size:clamp(19px,1.45vw,25px);line-height:1.25}.lav figcaption p{grid-column:2;color:var(--soft)}
.lav figure:nth-child(1){grid-column:1/8}.lav figure:nth-child(1)>div{aspect-ratio:16/10}.lav figure:nth-child(2){grid-column:8/13}.lav figure:nth-child(2)>div{aspect-ratio:4/5}.lav figure:nth-child(3){grid-column:1/5}.lav figure:nth-child(4){grid-column:5/9}.lav figure:nth-child(5){grid-column:9/13}.lav figure:nth-child(n+3)>div{aspect-ratio:4/3}.lav figure:nth-child(6){grid-column:1/6}.lav figure:nth-child(7){grid-column:6/13}.lav figure:nth-child(n+6)>div{aspect-ratio:auto;height:clamp(240px,32vw,540px)}
.film{position:relative;color:#fff;background:var(--ink)}.film .vid{height:min(94svh,56.25vw);aspect-ratio:auto}.film .tx{position:absolute;inset:0;padding:var(--gut);display:flex;flex-direction:column;justify-content:flex-end;pointer-events:none;background:linear-gradient(0deg,rgba(14,28,54,.82),rgba(14,28,54,0) 64%)}.film .tx p{max-width:34em;margin-top:18px;font-size:19px}
.ser{background:#fff}.ser .r{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:14px clamp(24px,5vw,90px);padding:clamp(28px,3.4vw,54px) 0;border-top:3px solid var(--c)}.ser .r:first-child{margin-top:clamp(36px,5vw,80px)}.ser .r h3{font-size:clamp(28px,3vw,52px);letter-spacing:-.04em;line-height:1.05}.ser .r ul{display:flex;flex-wrap:wrap;gap:4px 26px;font-size:clamp(18px,1.45vw,24px);line-height:1.5;align-content:start}
.duo{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(12px,1.4vw,24px)}.duo .vid{border-radius:14px;aspect-ratio:auto;height:clamp(260px,40vw,640px)}
.chi{background:var(--lime)}.chi .g{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:center}.chi img{width:100%;border-radius:14px}.chi .lead{font-size:clamp(19px,1.55vw,25px);line-height:1.45;margin-top:24px}
.cert{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px clamp(20px,3vw,50px);margin-top:clamp(44px,6vw,100px)}.cert strong{display:block;font-size:clamp(28px,2.9vw,50px);font-weight:600;letter-spacing:-.045em;line-height:1.1}
.faq details{border-bottom:1px solid #ced7bb}.faq summary{padding:24px 0}.faq h3{font-size:clamp(19px,1.45vw,24px);line-height:1.3}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:60ch}
.end{background:var(--ink);color:#fff}.end h2{font-size:clamp(42px,6vw,104px)}.end .lead{font-size:19px;margin:22px 0 30px;max-width:32em}.end .tel{display:inline-block;font-size:clamp(34px,4vw,68px);font-weight:600;letter-spacing:-.045em;color:var(--lime);text-decoration:none;margin-bottom:26px;line-height:1.1}.end address+address{margin-top:18px}.end form{--err:#ffc9b8;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:10px}.end .btn{background:var(--lime);color:var(--ink)}
@media (hover:hover) and (pointer:fine){.end .btn:hover,.sera .passo .btn:hover{background:#fff}.end .tel:hover{text-decoration:underline;text-underline-offset:8px;text-decoration-thickness:3px}}
footer{background:#0d1a33;color:#b5c1d8;padding:32px 0;font-size:15px}
@media (max-width:960px){.hero.viva{height:620svh}.hero.viva .passo{width:100%;padding:0 var(--gut);top:auto;bottom:24px;transform:none}.passo h1{font-size:clamp(38px,11vw,78px)}.passo p{font-size:16.5px;margin-top:12px}.vai{margin-top:18px;gap:6px}.vai button{min-height:44px;font-size:15px;padding:0 12px 0 10px;gap:8px}.passo:first-child .btn,.hero.viva .passo:first-of-type .btn{display:none}
.lav figure:nth-child(n){grid-column:span 6}.lav figure:nth-child(1),.lav figure:nth-child(7){grid-column:1/-1}.lav figure:nth-child(n)>div{aspect-ratio:4/3;height:auto}.film .vid{height:80svh}.ser .r,.duo,.chi .g{grid-template-columns:minmax(0,1fr)}.duo .vid{height:56vw}.cert{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.lav figure:nth-child(n){grid-column:1/-1}}
"""
C = dict(ele='#ff9d00', ter='#ea4427', aria='#13a79a', spe='#a02bd1')
PAS = [('ele','Elettrici','Dalla cabina di media tensione alla lampada sul tavolo. Quadri, prese, luci, pannelli sul tetto e la colonnina per l’auto.'),
 ('ter','Termoidraulici','Acqua calda, bagni, scarichi, centrali termiche. E il pavimento che scalda, alimentato dalla pompa di calore.'),
 ('aria','Climatizzazione e aria','Canali, bocchette e ricambio d’aria. Per una casa, un albergo o un capannone.'),
 ('spe','Speciali','Rilevazione incendi, antifurto, telecamere, controllo degli accessi, rete e Wi-Fi.')]
pas = ''.join(f'<div class="passo" data-passo style="--c:{C[k]}"><h2><i aria-hidden="true"></i>{n}</h2><p>{t}</p></div>' for k,n,t in PAS)
vai = ''.join(f'<button type="button" data-vai="{p}" style="--c:{C[k]}"><i aria-hidden="true"></i>{n}</button>' for (k,n,_),p in zip(PAS,(.18,.36,.53,.69)))
LAV = [('p3','ele','Luci e aria per una struttura ricettiva','Lampade ad anello sotto la volta in mattoni',1500,1000),('p7','ele','Colonnina di ricarica','Struttura ricettiva',898,1600),('p1','ele','Fotovoltaico su una scuola','Edificio pubblico',960,720),('p5','ter','Pavimento radiante','Prima del massetto',1000,750),('p6','ter','Impianto idrico-sanitario','Tubazioni di un bagno',1200,900),('p4','ter','Pompa di calore idronica','Struttura ricettiva',1400,1050),('p2','ele','Fotovoltaico su un capannone','Edificio industriale',887,563)]
lav = ''.join(f'<figure><div>{img(f+".jpg",w,q,n)}</div><figcaption style="--c:{C[k]}"><i aria-hidden="true"></i><h3>{n}</h3><p>{t}</p></figcaption></figure>' for f,k,n,t,w,q in LAV)
SER = [('ele','Elettrici',['Cabine MT e BT','Quadri','Forza motrice','Illuminazione','Fotovoltaico','Domotica','Cancelli automatici','Audio']),('ter','Termoidraulici',['Centrali termiche','Idrico-sanitario','Scarichi','Antincendio ad acqua','Pavimenti radianti']),('aria','Climatizzazione e aria',['Pompe di calore','Climatizzazione','Ventilazione','Aria compressa']),('spe','Speciali',['Rilevazione incendi','Antintrusione','Videosorveglianza','Controllo accessi','Cablaggio strutturato','Wi-Fi','Evacuazione vocale EVAC'])]
ser = ''.join(f'<div class="r" style="--c:{C[k]}"><h3>{n}</h3><ul>{"".join(f"<li>{x}</li>" for x in v)}</ul></div>' for k,n,v in SER)
FAQ = [('Lavorate per i privati o per le aziende?','Per entrambi, e anche per gli enti pubblici. Facciamo impianti in case, scuole, capannoni, uffici e strutture ricettive.'),
 ('Fate anche manutenzione?','Sì, con reperibilità 24 ore su 24.'),
 ('Potete seguire un appalto pubblico?','Sì. Abbiamo l’attestazione SOA per le categorie OS28, classifica I, e OS30, classifica II.'),
 ('Potete fare insieme elettrico e idraulico?','Sì, ed è il modo in cui lavoriamo meglio: le squadre sono della stessa azienda e si coordinano in cantiere.')]
html = head(title='IM.EL., impianti elettrici, idraulici e climatizzazione a Barberino Tavarnelle', desc='Impianti elettrici, termoidraulici, climatizzazione e impianti speciali per case, aziende ed enti pubblici. Dal 1980 tra Firenze e Siena. Reperibilità 24 ore su 24. SOA, ISO 9001, F-Gas.', theme='#1f56a0', letter='I',
 fonts='family=Parkinsans:wght@400..700', css=CSS + """/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
""", faq=FAQ, js=['../shared/js/three-scelto.min.js','../shared/js/palco.js','sito.js'],
 ld={'@type':'Electrician','name':'IM.EL. Srl','telephone':'+39 055 8078567','email':'info@imel-srl.it','vatID':'00520330523','foundingDate':'1980','openingHours':'Mo-Fr 08:00-18:30','address':{'@type':'PostalAddress','streetAddress':'Via Pisana 84','postalCode':'50028','addressLocality':'Barberino Tavarnelle','addressRegion':'FI','addressCountry':'IT'}}) + f"""<body>{JS}
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#lavori','Lavori'),('#impianti','Impianti'),('#azienda','Azienda')],'Chiedete un sopralluogo','055 8078567','IM.EL.')}
<main id="main">
<section class="hero" data-casa><div class="palco"><canvas aria-hidden="true"></canvas>
<div class="passo" data-passo><h1 data-intro>Tutti gli impianti, una squadra sola</h1><p>Elettricità, acqua, aria e sicurezza per case, aziende ed edifici pubblici. Dal 1980, tra Firenze e Siena.</p><a class="btn" href="#contatti">Chiedete un sopralluogo</a><div class="vai" role="group" aria-label="Guardate un impianto">{vai}</div></div>
<img class="ferma" src="img/ferma-casa.webp" width="1100" height="720" alt="Una casa in sezione con gli impianti colorati dentro i muri">
{pas}
<div class="passo" data-passo><h2>Se si ferma di notte, rispondiamo</h2><p>Siamo reperibili 24 ore su 24: per un guasto chiamate, a qualunque ora.</p><a class="btn" href="tel:+390558078567">055 8078567</a></div></div></section>
<section class="lav pad" id="lavori"><div class="wrap"><div class="two"><h2 data-split>Impianti che potete andare a vedere</h2><p style="align-self:end;font-size:19px;max-width:32em">Sette lavori nostri, fotografati in cantiere o appena finiti.</p></div><div class="g">{lav}</div></div></section>
<section class="film">{video('video/4880.mp4','img/v-4880.jpg')}<div class="tx"><h2>Il sole paga una parte della bolletta</h2><p>Progettiamo e montiamo il fotovoltaico su case, scuole e capannoni, e lo colleghiamo a pompa di calore e ricarica dell’auto.</p></div></section>
<section class="ser pad" id="impianti"><div class="wrap"><h2 data-split>Quello che facciamo</h2>{ser}</div></section>
<section class="pad" style="padding-top:0;background:#fff"><div class="wrap duo">{video('video/10342.mp4','img/v-10342.jpg')}{video('video/1437.mp4','img/v-1437.jpg')}</div></section>
<section class="chi pad" id="azienda"><div class="wrap"><div class="g"><div>{img('m1.jpg',1600,1200,'Il magazzino di IM.EL. a Barberino Tavarnelle')}</div><div><h2 data-split>Più di venti persone e un magazzino pieno</h2><p class="lead">Teniamo i materiali nel nostro magazzino di Via Pisana, accanto agli uffici.</p><p class="lead">Lavoriamo per privati, enti pubblici, industria, uffici e alberghi.</p></div></div>
<div class="cert"><p><strong>SOA OS30</strong>classifica II, impianti elettrici e speciali</p><p><strong>SOA OS28</strong>classifica I, impianti termici</p><p><strong>ISO 9001</strong>gestione della qualità, 2015</p><p><strong>F-Gas</strong>per i gas dei climatizzatori</p></div></div></section>
<section class="film">{video('video/3891.mp4','img/v-3891.jpg')}</section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Da dove partiamo?</h2><p class="lead">Per un guasto chiamate, a qualunque ora. Per un impianto nuovo scriveteci cosa vi serve: veniamo a vedere.</p><a class="tel" href="tel:+390558078567">055 8078567</a><address>Uffici e magazzino: Via Pisana 84<br>50028 Barberino Tavarnelle (Firenze)<br><a href="mailto:info@imel-srl.it">info@imel-srl.it</a></address><address>Lunedì a venerdì, 8:00-18:30</address></div>{form('info@imel-srl.it','Richiesta di sopralluogo dal sito','Che impianto vi serve, e dove?','Mandate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>IM.EL. Srl, P.IVA 00520330523</span><span>Sede legale: Via della Fontana 12, 53037 San Gimignano (Siena)</span><span>Foto dei lavori: archivio IM.EL. La casa 3D e i video sono illustrativi.</span></div></footer>
</body></html>"""
write('imel/index.html', html)
