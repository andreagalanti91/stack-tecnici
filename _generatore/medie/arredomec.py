"""Arredomec: scale, balaustre e infissi in metallo a Monteriggioni.
Direzione: malva grigio delle loro pareti, acciaio e il rosso della facciata che hanno costruito.
Momento forte: una scala elicoidale in 3D da girare e provare con gradini diversi, che dall'alto diventa una scala vera."""
from comune import *
CSS = OSSA + """
:root{--bg:#f1eff3;--ink:#1d1820;--soft:#5b5360;--malva:#c9c2cf;--rosso:#ad1f2d;--focus:#2a4fd0;--err:#a3132a;--gut:clamp(20px,4.6vw,78px);--max:1420px;--font:"Urbanist",system-ui,sans-serif}
body{font-size:18px;font-weight:500}
h1,h2,h3,.logo{font-weight:500;letter-spacing:-.04em}
h2{font-size:clamp(40px,5.6vw,92px);line-height:.96}
.btn{background:var(--rosso);color:#fff;border-radius:999px;padding:0 28px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#861420}}
.nav{top:0;left:0;right:0;padding:16px var(--gut)}
.logo{font-size:27px;font-weight:600}
.nav{transition:color .3s}.nav.chiara{color:#fff}.nav.su{background:var(--bg);color:var(--ink)}
.vera::before{content:'';position:absolute;inset:0 0 auto;height:180px;background:linear-gradient(rgba(20,8,10,.75),transparent);z-index:1}
#menu{background:var(--ink);color:#fff}
.hero{position:relative;background:var(--malva)}
.scena{position:relative;overflow:hidden}
.scena canvas{display:none;position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:grab}.scena canvas:active{cursor:grabbing}
.testo{position:relative;z-index:2;pointer-events:none;padding:clamp(110px,18vh,190px) var(--gut) 40px}.testo a{pointer-events:auto}
h1{font-size:clamp(52px,min(9.4vw,17vh),172px);line-height:.86;letter-spacing:-.06em;max-width:4.6em}
.testo p{font-size:clamp(19px,1.5vw,23px);line-height:1.4;max-width:29ch;margin:clamp(22px,3.4vh,38px) 0 28px}
.comandi{display:none}
.vera{position:relative}.vera img{width:100%;height:min(90vh,67vw);object-fit:cover}
.vera p{position:absolute;left:var(--gut);bottom:clamp(24px,6vh,60px);color:#fff;font-size:clamp(28px,3.4vw,54px);line-height:1.02;letter-spacing:-.035em;max-width:13em}
.vivo{height:400vh}.vivo .scena{position:sticky;top:0;height:100svh;transition:background-color .8s ease-out,color .8s ease-out}.vivo canvas{display:block}.vivo .vera{position:absolute;inset:0;z-index:4;clip-path:circle(0%);overflow:hidden}.vivo .vera img{height:100%}
.sera .scena{background:#170d12;color:#fff}
.vivo .comandi{display:block;position:absolute;z-index:3;left:var(--gut);bottom:clamp(20px,4.4vh,44px)}
.comandi p{font-size:16px;margin-bottom:10px}
.comandi div{display:flex;gap:6px;background:rgba(255,255,255,.55);padding:6px;border-radius:999px;width:max-content;max-width:100%}
.comandi button{min-height:46px;padding:0 20px;border-radius:999px;color:var(--ink);transition:background-color .18s}
.comandi button[aria-pressed=true]{background:var(--ink);color:#fff}.sera .comandi div{background:rgba(255,255,255,.88)}
@media (hover:hover) and (pointer:fine){.comandi button[aria-pressed=false]:hover{background:#fff}}
.apre .lead{font-size:clamp(28px,3.5vw,58px);line-height:1.08;letter-spacing:-.035em;max-width:21em}
.lavori .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(40px,6vw,100px) clamp(14px,2vw,32px)}
.lavori img{width:100%;border-radius:10px}.lavori h3{color:var(--ink);font-size:clamp(26px,2.4vw,38px);margin:20px 0 8px}.lavori figcaption p{color:var(--soft);max-width:40ch}
.lavori figure:nth-child(1){grid-column:1/6}.lavori figure:nth-child(2){grid-column:6/13;align-self:end}.lavori figure:nth-child(3){grid-column:1/8}.lavori figure:nth-child(4){grid-column:8/13;align-self:end}.lavori figure:nth-child(5){grid-column:3/13}
.lavori h2{margin-bottom:clamp(34px,5vw,80px)}
.luce{position:relative;background:#120a0d;color:#fff;overflow:hidden}
.luce>img{width:100%;height:min(110vh,81vw);object-fit:cover}
.luce>div{position:absolute;left:var(--gut);top:clamp(100px,16vh,170px);max-width:min(38vw,560px)}.luce p{margin-top:22px;font-size:20px;color:#e9d9d7;max-width:32ch}
.bala .two{align-items:end}.bala .two p{font-size:21px;color:var(--soft);max-width:38ch}
.bala .g{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:clamp(14px,2vw,32px);margin-top:clamp(30px,4vw,64px)}.bala .g img{width:100%;height:clamp(300px,46vw,720px);object-fit:cover;border-radius:10px}
.facc{background:var(--rosso);color:#fff}
.facc>img{width:100%;height:min(92vh,64vw);object-fit:cover;object-position:50% 45%}
.facc .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,32px);margin-top:clamp(36px,5vw,80px)}.facc .g img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:10px}.facc .g p{padding-top:14px;max-width:32ch}
.facc .lead{font-size:clamp(20px,1.7vw,25px);line-height:1.4;max-width:30em}
.off .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(14px,2vw,32px);margin-top:clamp(34px,5vw,80px);align-items:start}
.off img{width:100%;border-radius:10px}.off figure:nth-child(1){grid-column:1/8}.off figure:nth-child(2){grid-column:8/13}.off figure:nth-child(3){grid-column:1/6}.off figure:nth-child(4){grid-column:6/13}
.off .g img{height:100%;object-fit:cover}.off figure:nth-child(1) img,.off figure:nth-child(2) img{aspect-ratio:auto;height:clamp(260px,38vw,600px)}.off figure:nth-child(3) img,.off figure:nth-child(4) img{height:clamp(300px,48vw,760px)}
figcaption{padding-top:12px;color:var(--soft)}
.film .vid{height:min(86vh,56.25vw);aspect-ratio:auto}
.faq{background:var(--malva)}.faq details{border-bottom:1px solid #8f8597}.faq summary{padding:22px 0}.faq h3{font-size:23px;line-height:1.25;letter-spacing:-.02em}.faq details p{padding:0 40px 24px 0;max-width:58ch}
.end .lead{margin:22px 0 34px;font-size:21px;color:var(--soft);max-width:36ch}
.end input,.end textarea{background:#fff;border:1px solid #a59cac;border-radius:10px}
footer{background:var(--ink);color:#c2b9c8;padding:34px 0;font-size:16px}
@media (max-width:960px){h1{font-size:clamp(54px,16.5vw,110px)}.testo{padding-top:88px}.testo p{font-size:18px;margin:14px 0 18px}.vivo{height:340vh}
.vivo .comandi{left:16px;right:16px;bottom:18px}.comandi p{display:none}.comandi div{width:100%;justify-content:space-between;gap:2px}.comandi button{padding:0 9px;font-size:15px;flex:1}
.lavori figure:nth-child(n),.off figure:nth-child(n){grid-column:1/-1}.luce>img{height:auto;margin-top:0}.luce>div{position:static;max-width:none;padding:80px var(--gut) 30px}
.bala .g,.facc .g{grid-template-columns:minmax(0,1fr)}.film .vid{height:auto;aspect-ratio:16/10}.off figure:nth-child(n) img{height:auto;max-height:420px}}
"""
FAQ = [('Fate solo scale a chiocciola?','No. Costruiamo scale elicoidali, lineari e a sbalzo, balaustre, corrimano, infissi e pezzi speciali.'),
 ('Quali materiali si possono usare?','Per la struttura acciaio inox lucido o satinato, ferro verniciato o trattato a cera, ottone. Per i gradini cristallo, rovere, teak o ferro.'),
 ('Vanno bene anche all’esterno?','Sì. Una delle scale che trovate qui sopra è in giardino, in ferro verniciato con gradini in teak e una finitura ecologica per esterni.'),
 ('Ci serve già un disegno?','Aiuta, ma non è obbligatorio. Bastano due foto dello spazio, l’altezza da pavimento a pavimento e un’idea di cosa vi piace.'),
 ('Lavorate con architetti e imprese?','Sì, e con privati. Seguiamo il vostro progetto oppure vi proponiamo noi una soluzione.')]
def fg(f,w,hh,a,t,p): return f'<figure>{img(f+".jpg",w,hh,a)}<figcaption><h3>{t}</h3><p>{p}</p></figcaption></figure>'
def f2(f,w,hh,a,t): return f'<figure>{img(f+".jpg",w,hh,a)}<figcaption>{t}</figcaption></figure>'
html = head(title='Arredomec, scale e balaustre in acciaio a Monteriggioni', desc='Scale elicoidali, lineari e a sbalzo, balaustre, infissi e pezzi speciali in acciaio inox, ferro e ottone. Costruiti su misura a Monteriggioni, vicino Siena.', theme='#ad1f2d', letter='A',
 fonts='family=Urbanist:wght@500;600', css=CSS, faq=FAQ, js=['../shared/js/tre.js','sito.js'],
 ld={'@type':'HomeAndConstructionBusiness','name':'Arredomec Srl','telephone':'+39 0577 304771','email':'info@arredomec.it','vatID':'00858570526','address':{'@type':'PostalAddress','streetAddress':'Strada di Rigoni 1','postalCode':'53035','addressLocality':'Monteriggioni','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#scale','Scale'),('#balaustre','Balaustre'),('#infissi','Infissi'),('#officina','Officina')],'Raccontateci lo spazio','0577 304771','Arredomec')}
<main id="main">
<section class="hero" data-scala><div class="scena"><canvas aria-hidden="true"></canvas>
<div class="testo" data-testo><h1 data-intro>Una scala alla volta</h1><p>Scale in acciaio, vetro e legno, disegnate e costruite a Monteriggioni per una casa sola: la vostra.</p><a class="btn" href="#contatti">Raccontateci lo spazio</a></div>
<div class="comandi" data-comandi><p>Provate i gradini</p><div role="group" aria-label="Materiale dei gradini"><button type="button" data-gradino aria-pressed="true">Cristallo</button><button type="button" data-gradino aria-pressed="false">Rovere</button><button type="button" data-gradino aria-pressed="false">Ferro</button><button type="button" data-gradino aria-pressed="false">Luce</button></div></div>
<div class="vera" data-vera>{img('dallalto.jpg',1800,1209,'Una scala elicoidale in acciaio inox e cristallo vista dall’alto',eager=True)}<p>Questa è vera. Acciaio inox satinato e gradini in cristallo.</p></div></div></section>
<section class="apre pad"><div class="wrap"><p class="lead" data-bright>Dagli anni Novanta lavoriamo acciaio inox, ottone e ferro con un’idea fissa: una scala deve reggere come una macchina e stare in casa come un mobile.</p></div></section>
<section class="lavori" id="scale"><div class="wrap"><h2 data-split>Scale che abbiamo fatto</h2><div class="g">
{fg('tessuto',1033,1200,'Scala elicoidale in ferro nero con balaustra in tessuto d’acciaio','Ferro nero e tessuto d’acciaio','Fasce e scalini in ferro trattato a cera. La balaustra è un tessuto di acciaio inox, fermato con piccole clip.')}
{fg('elicoidale',1033,775,'Scala elicoidale autoportante in acciaio inox satinato','Senza montante centrale','Due fasce continue di acciaio satinato tengono tutto. I gradini sono in cristallo extra chiaro.')}
{fg('sbalzo',1033,775,'Gradini a sbalzo in rovere wengè lungo una parete in pietra','Gradini che escono dal muro','Rovere con finitura wengè, bordato in inox satinato. Il fissaggio non si vede.')}
{fg('teak',1033,689,'Scala esterna in ferro verniciato con gradini in teak','Anche in giardino','Struttura in ferro sagomato, scalini in teak con finitura ecologica per esterni.')}
{fg('rovere',1033,689,'Scala lineare bianca con gradini in rovere vista dall’alto','Bianca, con rovere sbiancato','Una sola trave centrale verniciata. Corrimano in ferro bianco con inserti in inox.')}</div></div></section>
<section class="luce" style="margin-top:clamp(80px,10vw,150px)">{img('luce.jpg',1800,1471,'Gradini a sbalzo in cristallo rosso illuminati dall’interno','" data-drift="')}<div><h2 data-split>Gradini che si accendono</h2><p>Cristallo serigrafato rosso, dentro vassoi di acciaio inox con la luce nascosta. Di sera la scala illumina la stanza.</p></div></section>
<section class="bala pad" id="balaustre"><div class="wrap"><div class="two"><h2 data-split>Balaustre e corrimano</h2><p>Tubolare inox lucido o satinato, pannelli in cristallo extra chiaro, rete d’acciaio. Dritti, curvi, attorno a un vano o lungo una passerella.</p></div><div class="g">{img('balaustra.jpg',1500,1000,'Balaustra curva in acciaio inox e cristallo attorno a un vano scala')}{img('passerella.jpg',1033,689,'Passerella con parapetti in acciaio inox')}</div></div></section>
<section class="facc" id="infissi">{img('facciata.jpg',1800,1239,'Facciata rossa con una grande finestra sagomata in acciaio inox')}<div class="wrap pad"><div class="two"><h2 data-split>Finestre fuori squadra</h2><p class="lead">Quando la finestra non è un rettangolo servono infissi sagomati. Questi sono in acciaio inox con aperture a bilico e cristalli extra chiari.</p></div><div class="g"><div>{img('finestra.jpg',1033,1550,'La stessa finestra sagomata vista dall’interno')}<p>La finestra della facciata, da dentro.</p></div><div>{img('anta.jpg',1033,775,'Particolare di un’anta scorrevole in acciaio inox satinato')}<p>Anta scorrevole scatolata in inox satinato.</p></div><div>{img('tetto.jpg',1033,689,'Copertura vetrata con struttura in acciaio')}<p>Copertura vetrata con struttura in acciaio.</p></div></div></div></section>
<section class="off pad" id="officina"><div class="wrap"><div class="two"><h2 data-split>Tutto nasce in officina</h2><p style="font-size:21px;max-width:36em">Taglio laser, piega, saldatura, satinatura. Siamo nati per costruire attrezzature speciali e dal 1997 ci dedichiamo agli elementi per l’architettura. La precisione è rimasta quella.</p></div><div class="g">{f2('laser',1033,687,'Il taglio laser in officina','Il laser taglia la lamiera')}{f2('saldatura',1033,687,'Un artigiano salda un pezzo in acciaio inox','La saldatura si fa a mano')}{f2('finitura',1033,1553,'Un artigiano rifinisce un telaio in acciaio','Ogni giunto si leviga finché sparisce')}{f2('officina',1033,1553,'L’officina di Arredomec','L’officina di Strada di Rigoni')}</div></div></section>
<section class="film">{video('video/2251.mp4','img/v-2251.jpg')}</section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Raccontateci lo spazio</h2><p class="lead">Quanto è alto, dove arriva la scala, che cosa vi piace. Le foto si allegano all’email che si apre alla fine.</p><address>Arredomec Srl<br>Strada di Rigoni 1<br>53035 Monteriggioni (Siena)<br><a href="tel:+390577304771">0577 304771</a><br><a href="mailto:info@arredomec.it">info@arredomec.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Arredomec+Strada+di+Rigoni+1+Monteriggioni" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('info@arredomec.it','Richiesta dal sito','Che cosa vorreste costruire?','Raccontateci lo spazio')}</div></section>
</main>
<footer><div class="wrap"><span>Arredomec Srl, P.IVA 00858570526</span><span>Foto di lavori e officina: archivio Arredomec. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('arredomec/index.html', html)
