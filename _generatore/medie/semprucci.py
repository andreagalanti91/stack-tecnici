"""Semprucci Nello & Figlio: accessori bagno in metallo per conto terzi.
Direzione: la luce fredda di un bagno, petrolio profondo e una sola nota d'ottone.
Momento forte: la barra dell'apertura, che da acciaio diventa ottone per tutta la sua lunghezza."""
from comune import *

CSS = """
:root{--bg:#e3e9eb;--pale:#f4f7f7;--ink:#14323b;--soft:#47626a;--brass:#8a6420;--deep:#143a45;--focus:#b07a14;--err:#a02a1c;--gut:clamp(20px,4.5vw,72px);--max:1360px;--font:"Red Hat Text",system-ui,sans-serif;--disp:"Red Hat Display",system-ui,sans-serif}
h1,h2,h3,.logo,.tag{font-family:var(--disp);font-weight:500;letter-spacing:-.025em}
h2{font-size:clamp(34px,4.6vw,68px)}
.btn{display:inline-flex;align-items:center;min-height:52px;padding:0 26px;background:var(--deep);color:#fff;text-decoration:none;font-weight:500;border-radius:3px;transition:transform .16s cubic-bezier(.2,.8,.2,1),background-color .16s}
.btn:active{transform:scale(.97)}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#0d2a32}.nav a:not(.btn):hover,footer a:hover{text-decoration:underline;text-underline-offset:5px}}
.nav{position:fixed;z-index:50;top:14px;left:var(--gut);right:var(--gut);display:flex;align-items:center;gap:30px;padding:8px 8px 8px 22px;background:rgba(244,247,247,.8);-webkit-backdrop-filter:blur(16px) saturate(1.4);backdrop-filter:blur(16px) saturate(1.4);border-radius:5px}
.logo{font-size:23px;font-weight:700;text-decoration:none;margin-right:auto}
.nav nav{display:flex;gap:28px}.nav nav a{text-decoration:none}
.nav .btn{min-height:44px;padding:0 20px}
.burger{width:44px;height:44px;place-items:center}
#menu{background:var(--deep);color:#fff;padding:110px var(--gut) 40px}
#menu a{display:block;font-family:var(--disp);font-size:36px;text-decoration:none;padding:10px 0}
#menu .tel{font-size:22px;margin-top:30px}
.hero{position:relative;min-height:max(100svh,660px);overflow:hidden;background:#c3d2d6}
.hero .pic,.hero .pic span{position:absolute;inset:0}
.hero .pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.hero [data-over]{clip-path:inset(0 0 0 100%);transition:clip-path 1.3s cubic-bezier(.65,0,.2,1)}.hero [data-over].on{clip-path:inset(0)}
.hero .txt{position:relative;z-index:1;padding:clamp(104px,14vh,150px) var(--gut) 0}
h1{font-size:clamp(42px,min(5.9vw,10vh),112px);line-height:.98;letter-spacing:-.04em;max-width:11.2em}
.hero p{font-size:clamp(17px,1.3vw,20px);max-width:min(30ch,28vw);margin:26px 0 28px}
.fin{position:absolute;z-index:1;right:var(--gut);bottom:clamp(24px,4vh,44px);display:flex;align-items:center;gap:6px;color:#fff}
.fin span{margin-right:12px}
.fin button{min-height:48px;padding:0 20px;border-radius:3px;background:rgba(15,47,56,.6);transition:background-color .16s,color .16s}
.fin button[aria-pressed=true]{background:#fff;color:var(--ink)}
.say{padding:clamp(90px,14vw,210px) 0}
.say p{font-family:var(--disp);font-weight:500;font-size:clamp(28px,4vw,60px);line-height:1.16;letter-spacing:-.025em;max-width:22em}
.metals{background:var(--deep);color:#fff;padding:clamp(70px,8vw,120px) 0}
.metals .wrap{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(28px,5vw,90px);align-items:end}
.metals h2{font-size:clamp(20px,1.7vw,24px);letter-spacing:-.01em;font-weight:500;color:#b9ced3;margin-bottom:clamp(24px,4vw,56px);max-width:34ch;line-height:1.35}
.metals [data-pick]{display:block;width:100%;text-align:left;font-family:var(--disp);font-weight:500;font-size:clamp(46px,8.3vw,134px);letter-spacing:-.05em;line-height:1.02;padding:4px 0;color:#fff;opacity:.5;transition:opacity .2s ease-out}
.metals [data-pick][aria-pressed=true]{opacity:1}
.stage{position:relative;aspect-ratio:4/5;max-height:72vh;width:100%;overflow:hidden}
.stage figure{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .28s ease-out,visibility 0s .28s;display:flex;flex-direction:column}
.stage figure.on{opacity:1;visibility:visible;transition:opacity .28s ease-out}
.stage img{flex:1;min-height:0;width:100%;object-fit:cover}
.stage figcaption{background:var(--deep);padding-top:16px;color:#d6e3e6;min-height:92px}
.also{margin-top:34px;color:#b9ced3;max-width:46ch}
.make{padding-top:clamp(80px,10vw,150px);background:var(--pale)}
.make h2{max-width:12em}.make .lead{margin-top:20px;color:var(--soft);max-width:46ch;font-size:19px}
.wall{--h:clamp(280px,30vw,430px);display:grid;grid-template-columns:1.3fr 1.3fr 1fr .72fr .74fr;gap:0 clamp(18px,2.6vw,40px);margin-top:clamp(30px,4vw,60px);background:linear-gradient(#d3dee1,#d3dee1) 0 var(--h)/100% 12px no-repeat}
.wall li{display:grid;grid-template-rows:calc(var(--h) + 12px) auto}
.wall .hang{display:flex;gap:14px;align-items:center;justify-content:center;padding-bottom:clamp(40px,6vw,90px)}
.wall img{mix-blend-mode:multiply;max-height:100%;min-width:0;object-fit:contain}
.wall .floor{padding:0 0 5px;align-items:flex-end}.wall .floor img{height:100%;width:auto}
.wall h3{font-size:clamp(20px,1.6vw,24px);margin:20px 0 4px}.wall p{color:var(--soft);font-size:16px}
.duo{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,8fr);gap:clamp(18px,3vw,48px);padding:clamp(60px,8vw,120px) 0 clamp(80px,10vw,150px);align-items:start}
.duo img{width:100%;object-fit:cover}.duo img{height:clamp(300px,37vw,540px)}
.duo h3{font-size:clamp(23px,2vw,30px);margin:20px 0 6px}.duo p{color:var(--soft);max-width:46ch}
.shop{position:relative;color:#fff}
.shop .vid{height:min(88vh,860px);background:#1c1a19}
.shop .cap{position:absolute;inset:auto 0 0;padding:0 var(--gut) clamp(30px,5vw,64px);z-index:1;pointer-events:none}
.shop h2{max-width:11em;text-shadow:0 1px 24px rgba(0,0,0,.5)}
.steps{background:var(--pale);padding:clamp(80px,10vw,150px) 0}
.steps .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:clamp(30px,6vw,110px)}
.steps h2{position:sticky;top:120px;align-self:start}
.steps ol{counter-reset:s}
.steps li{counter-increment:s;display:grid;grid-template-columns:72px 1fr;padding:0 0 clamp(34px,4vw,56px)}
.steps li::before{content:counter(s);font-family:var(--disp);font-size:clamp(30px,2.6vw,38px);color:var(--brass);line-height:1.1}
.steps h3{font-size:clamp(24px,2.2vw,32px);margin-bottom:8px}
.steps li p{color:var(--soft);max-width:48ch}
.faq{padding:clamp(80px,10vw,150px) 0}
.faq .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:clamp(30px,6vw,110px)}
.faq details{border-bottom:1px solid #b4c4c9}.faq summary{padding:22px 0}.faq h3{font-size:21px;letter-spacing:-.01em;line-height:1.3}
.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--deep);color:#fff;padding:clamp(80px,10vw,150px) 0}
.end .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(40px,7vw,120px)}
.end .lead{color:#c5d7db;margin:22px 0 40px;max-width:42ch;font-size:19px}
.end address{font-style:normal;line-height:1.9}.end address a{text-underline-offset:4px}
.end form{display:grid;gap:12px;--err:#ffc3b0;--focus:#e6bb68}
.end input,.end textarea{width:100%;background:rgba(255,255,255,.08);border:1px solid #7f9da5;border-radius:3px;padding:13px 14px;min-height:50px}
.end [aria-invalid=true]{border-color:#ffc3b0}
.end .btn{background:#e6bb68;color:#1b2b2f;justify-content:center;justify-self:start}
@media (hover:hover){.end .btn:hover{background:#f1cd86}}
footer{background:#0d2a32;color:#c5d7db;padding:34px 0;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px 40px;justify-content:space-between}
@media (max-width:960px){.nav nav,.nav .btn{display:none}.nav{padding:6px 6px 6px 18px;gap:0}
.hero{min-height:0;background:var(--bg)}.hero .pic{position:relative;height:50svh;overflow:hidden}.hero .pic img{object-position:46% 34%}.hero .txt{padding:30px var(--gut) 48px}.hero p{max-width:44ch}
.fin{bottom:auto;top:calc(50svh - 62px);left:var(--gut);right:auto}.fin span{display:none}
.wall{--h:230px;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 18px;background:none}.wall .hang{padding:0 0 18px;border-bottom:8px solid #d3dee1}.wall li:nth-child(5){grid-column:1/-1}.duo{grid-template-columns:1fr;gap:44px}
.metals .wrap,.steps .wrap,.faq .wrap,.end .wrap{grid-template-columns:1fr}.steps h2{position:static}
.metals [data-pick]{font-size:clamp(48px,15vw,90px)}.stage{aspect-ratio:1;order:-1}.shop .cap{padding-right:86px}
.steps li{grid-template-columns:48px 1fr}}
"""
FAQ = [
 ('Possiamo partire da un campione invece che da un disegno?', 'Sì. Lavoriamo sia da disegno tecnico sia da un campione che ci fate avere.'),
 ('Vi occupate anche dell’acquisto dei materiali?', 'Sì. Ordiniamo noi acciaio inox, ottone, alluminio e ferro, e li lavoriamo nella nostra officina di Poggibonsi.'),
 ('Le finiture sono comprese?', 'Le finiture vengono eseguite da ditte esterne. Il pezzo rientra poi da noi per il montaggio, quando serve.'),
 ('Ci potete consegnare il prodotto già montato e imballato?', 'Sì, assemblaggio e imballaggio si fanno su richiesta.'),
 ('Fate solo pezzi su misura?', 'No. Oltre ai progetti su misura realizziamo anche prodotti a catalogo: mobili, complementi, lavabi, specchi e appliques.'),
]
NAV = [('#metalli','Metalli'),('#produzione','Cosa facciamo'),('#lavoro','Come lavoriamo'),('#domande','Domande')]
nav = ''.join(f'<a href="{a}">{t}</a>' for a, t in NAV)
def fig(id, img, w, hh, alt, cap): return f'<figure data-panel="{id}"{" class=on" if id=="inox" else ""}><img src="img/{img}.jpg" width="{w}" height="{hh}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

html = head(title='Semprucci, accessori bagno in ottone e acciaio inox conto terzi', desc='Officina di Poggibonsi, dal 1955. Accessori bagno e complementi d’arredo in ottone e acciaio inox, prodotti per conto terzi su disegno o su campione.', theme='#143a45', letter='S',
 fonts='family=Red+Hat+Display:wght@500;700&family=Red+Hat+Text:wght@400;500', css=CSS, faq=FAQ,
 preload='<link rel="preload" as="image" href="img/barra.jpg">\n',
 ld={'@type':'LocalBusiness','name':'Semprucci Nello & Figlio Srl','foundingDate':'1955','telephone':'+39 0577 934158','email':'info@semprucci.it','vatID':'00052210523','address':{'@type':'PostalAddress','streetAddress':'Via Lombardia 10','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="nav"><a class="logo" href="#main">Semprucci</a><nav aria-label="Principale">{nav}</nav><a class="btn" href="#contatti">Inviateci un disegno</a><button class="burger" data-menu aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico('menu')}</button></header>
<div id="menu">{nav}<a href="#contatti">Inviateci un disegno</a><a class="tel" href="tel:+390577934158">0577 934158</a></div>
<main id="main">
<section class="hero" data-finish><div class="pic"><img src="img/barra.jpg" width="1400" height="2100" alt="Barra in metallo satinato fissata a una parete" fetchpriority="high"><span data-over><img src="img/barra-ottone.webp" width="1400" height="2100" alt=""></span></div>
<div class="txt"><h1 data-intro>Accessori bagno in metallo, costruiti sul vostro disegno</h1><p>Ci mandate un disegno o un campione, vi consegniamo il pezzo finito. A Poggibonsi dal 1955.</p><a class="btn" href="#contatti">Inviateci un disegno</a></div>
<div class="fin" role="group" aria-label="Metallo della barra"><button type="button" data-set="a" aria-pressed="true">Acciaio inox</button><button type="button" data-set="b" aria-pressed="false">Ottone</button></div></section>
<section class="say"><div class="wrap"><p data-bright>Ordiniamo il metallo, lo lavoriamo nella nostra officina di 1500 metri quadrati, facciamo eseguire le finiture e, se serve, montiamo e imballiamo. Voi ricevete il pezzo finito.</p></div></section>
<section class="metals" id="metalli"><div class="wrap" data-picker><div><h2>I quattro metalli che ordiniamo e lavoriamo</h2>
<button type="button" data-pick="inox" aria-pressed="true">Acciaio inox</button><button type="button" data-pick="ottone">Ottone</button><button type="button" data-pick="alluminio">Alluminio</button><button type="button" data-pick="ferro">Ferro</button>
<p class="also">Nei nostri arredi li abbiniamo a cristallo satinato o trasparente e a legno di rovere e wengé.</p></div>
<div class="stage" aria-live="polite">{fig('inox','inox',1100,1650,'Anello portasciugamani in acciaio con asciugamano','Con l’ottone è la nostra specialità, per accessori bagno e complementi.')}{fig('ottone','ottone',1400,933,'Appendini in ottone lucido','Anche cromato, come nei nostri accessori di serie.')}{fig('alluminio','alluminio',1100,1650,'Profilo chiaro in metallo su parete bianca','Lo ordiniamo e lo lavoriamo in officina insieme agli altri metalli.')}{fig('ferro','ferro',1400,1050,'Barra nera fissata a parete','Per minuterie e parti metalliche destinate al mobile.')}</div></div></section>
<section class="make" id="produzione"><div class="wrap"><h2 data-split>Dalla minuteria per il mobile al bagno completo</h2><p class="lead">Alcuni dei prodotti usciti dalla nostra officina. Li realizziamo a catalogo oppure sul vostro progetto.</p><ul class="wall">
<li><div class="hang"><img src="img/specchio-ovale.jpg" width="750" height="562" alt="Specchio ovale con fascia luminosa" loading="lazy"></div><div><h3>Specchi con luce</h3><p>Con illuminazione integrata.</p></div></li>
<li><div class="hang"><img src="img/specchio-luci-laterali.jpg" width="750" height="562" alt="Specchio rettangolare con due luci verticali ai lati" loading="lazy"></div><div><h3>Specchi e appliques</h3><p>Rettangolari, ovali, con punti luce.</p></div></li>
<li><div class="hang"><img src="img/specchio-contenitore.jpg" width="561" height="750" alt="Specchio scorrevole con ripiani interni" loading="lazy"></div><div><h3>Specchi contenitore</h3><p>Lo specchio scorre e scopre i ripiani.</p></div></li>
<li><div class="hang floor"><img src="img/colonna-chiusa.jpg" width="202" height="750" alt="Colonna contenitore chiusa" loading="lazy"><img src="img/colonna-aperta.jpg" width="207" height="750" alt="La stessa colonna aperta, con ripiani in cristallo" loading="lazy"></div><div><h3>Colonne</h3><p>Metallo fuori, cristallo dentro.</p></div></li>
<li><div class="hang"><img src="img/dosatore.jpg" width="480" height="750" alt="Dosatore di sapone in ottone cromato e vetro satinato" loading="lazy"></div><div><h3>Accessori</h3><p>Dosatori e mensole in ottone cromato.</p></div></li></ul>
<div class="duo"><div><img src="img/lavabo.jpg" width="800" height="800" alt="Lavabo in acciaio con mensola in cristallo e miscelatore" loading="lazy"><h3>Mobili e lavabi</h3><p>Elementi che uniscono acciaio, cristallo e legno.</p></div><div><img src="img/trucioli.jpg" width="1500" height="1000" alt="Trucioli di metallo di una lavorazione al tornio" loading="lazy"><h3>Minuterie metalliche</h3><p>Il lavoro con cui siamo partiti nel 1955: piccole parti in metallo per chi produce mobili.</p></div></div>
</div></section>
<section class="shop">{video('video/drill-steel-2247.mp4','img/drill-steel-2247.jpg')}<div class="cap"><h2 data-split>Lavoriamo il metallo nella nostra officina</h2></div></section>
<section class="steps" id="lavoro"><div class="wrap"><h2>Dal disegno alla scatola chiusa</h2><ol>
<li><div><h3>Disegno o campione</h3><p>Ci mandate un disegno tecnico oppure un pezzo da cui partire.</p></div></li>
<li><div><h3>Materiale</h3><p>Ordiniamo noi il metallo: acciaio inox, ottone, alluminio o ferro.</p></div></li>
<li><div><h3>Officina</h3><p>Lavoriamo il pezzo a Poggibonsi, su circa 1500 metri quadrati.</p></div></li>
<li><div><h3>Finitura</h3><p>Il pezzo va dalle ditte che si occupano della finitura e torna da noi.</p></div></li>
<li><div><h3>Montaggio e imballo</h3><p>Se ce lo chiedete, assembliamo e imballiamo: ricevete un prodotto pronto.</p></div></li></ol></div></section>
<section class="faq" id="domande"><div class="wrap"><h2>Prima di scriverci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end" id="contatti"><div class="wrap"><div><h2>Inviateci un disegno</h2><p class="lead">Raccontateci il pezzo che vi serve. Il disegno potete allegarlo all’email che si apre dopo aver compilato il modulo.</p><address>Semprucci Nello &amp; Figlio Srl<br>Via Lombardia 10, 53036 Poggibonsi (Siena)<br><a href="tel:+390577934158">0577 934158</a><br><a href="mailto:info@semprucci.it">info@semprucci.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Lombardia+10+Poggibonsi" target="_blank" rel="noopener">Apri la mappa</a></address></div>
<form data-mail="info@semprucci.it" data-subject="Richiesta dal sito">{field('nome','Nome e azienda',req=True,extra='autocomplete="name"')}{field('email','Email','email',True,'autocomplete="email"')}{field('telefono','Telefono (facoltativo)','tel',extra='autocomplete="tel"')}{field('messaggio','Che pezzo vi serve? Indicate metallo e quantità','area',True)}<button class="btn">Inviateci un disegno</button><p role="status"></p></form></div></section>
</main>
<footer><div class="wrap"><span>Semprucci Nello &amp; Figlio Srl, P.IVA 00052210523</span><span>Le foto di specchi, colonne, dosatore e lavabo sono di prodotti Semprucci. Le altre sono illustrative.</span></div></footer>
</body></html>"""
write('semprucci/index.html', html)
