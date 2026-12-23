"""2C Macchine: macchine per la lavorazione del legno, nuove e usate.
Direzione: ardesia della loro sede e giallo del multistrato. Il catalogo dell'usato è il protagonista:
chi arriva cerca una macchina precisa, quindi foto vere e dati tecnici vengono prima di tutto.
Momento forte: un pannello grande quanto lo schermo che si taglia in due e scopre la sede vera."""
from comune import *

CSS = """
:root{--bg:#f3f5f6;--ink:#1f2b36;--soft:#51606d;--slate:#33424f;--ply:#edc06c;--line:#c9d1d7;--focus:#2563a8;--err:#a3231a;--gut:clamp(18px,3.4vw,56px);--max:1440px;--font:"Public Sans",system-ui,sans-serif;--disp:"Saira",system-ui,sans-serif}
h1,h2,h3,.logo{font-family:var(--disp);font-weight:600;font-stretch:88%;letter-spacing:-.02em}
h2{font-size:clamp(34px,4.4vw,66px)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;background:var(--ply);color:#1f2b36;font-weight:600;text-decoration:none;transition:transform .16s cubic-bezier(.2,.8,.2,1),background-color .16s}
.btn:active{transform:scale(.97)}
.nav{position:fixed;inset:0 0 auto;z-index:50;background:rgba(243,245,246,.88);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.nav .wrap{display:flex;align-items:center;gap:32px;height:72px}
.logo{font-size:27px;font-weight:700;text-decoration:none;margin-right:auto}
.nav nav{display:flex;gap:30px}.nav nav a{text-decoration:none}
.nav .tel{display:inline-flex;gap:8px;align-items:center;font-weight:600;text-decoration:none}
.nav .btn{min-height:46px;padding:0 20px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#f6d189}.nav nav a:hover,footer a:hover{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px}}
.burger{width:46px;height:46px;place-items:center}
#menu{background:var(--ply);padding:110px var(--gut) 40px}
#menu a{display:block;font-family:var(--disp);font-weight:600;font-size:38px;text-decoration:none;padding:9px 0}
.hero{padding-top:72px}
.hero .wrap{padding:clamp(34px,5vh,70px) 0 clamp(26px,4vh,46px)}
h1{font-size:clamp(46px,min(10.2vw,16.5vh),190px);line-height:.88;letter-spacing:-.04em;font-stretch:80%}
.hero .row{display:flex;justify-content:space-between;align-items:center;gap:20px 60px;margin-top:clamp(20px,3.4vh,40px)}
.hero p{font-size:clamp(18px,1.4vw,21px);color:var(--soft);max-width:56ch}.hero .btn{flex:none}
.cut{position:relative;height:100svh;min-height:560px;overflow:hidden;background:var(--slate)}
.cut .behind{position:absolute;inset:0;overflow:hidden}.cut .behind img{width:100%;height:100%;object-fit:cover;object-position:27% 42%}
.cut .say{position:absolute;left:0;bottom:0;background:var(--bg);padding:clamp(22px,2.6vw,42px) clamp(26px,4vw,64px) 26px var(--gut);max-width:min(820px,100%)}
.cut .say p{color:var(--soft);margin-top:12px;max-width:52ch}
.cut .half{display:none;position:absolute;top:0;bottom:0;width:50%;overflow:hidden;z-index:2;will-change:transform}
.cut .half img{position:absolute;top:-34%;height:136%;width:200%;max-width:none;object-fit:cover;object-position:50% 0}
.cut .half.a{left:0}.cut .half.b{right:0}.cut .half.b img{right:0}
.cut .blade{display:none;position:absolute;z-index:3;left:calc(50% - 2px);top:0;bottom:0;width:4px;background:#2a1a08;transform-origin:50% 0}
.cut.driven .half,.cut.driven .blade{display:block}
.used{padding:clamp(72px,8vw,130px) 0}
.used .top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px 40px;margin-bottom:36px}
.used .top p{color:var(--soft);max-width:48ch;margin-top:14px}
.filters{display:flex;flex-wrap:wrap;gap:8px}
.filters button{min-height:46px;padding:0 18px;border:1px solid #8896a1;transition:background-color .16s}
.filters button[aria-pressed=true]{background:var(--slate);border-color:var(--slate);color:#fff}
.count{color:var(--soft);margin:0 0 18px}
.list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(18px,2vw,32px)}
.m{background:#fff;display:flex;flex-direction:column}
.m .ph{aspect-ratio:4/3;overflow:hidden;background:#d9dfe3}
.m img{width:100%;height:100%;object-fit:cover;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
@media (hover:hover) and (pointer:fine){.m:hover img{transform:scale(1.025)}}
.m .t{padding:24px 26px 28px;display:grid;gap:8px;flex:1;align-content:start}
.m .r{color:var(--soft);font-size:16px}
.m h3{font-size:clamp(26px,2.3vw,34px)}
.m button{justify-self:start;margin-top:10px;font-weight:600;border-bottom:3px solid var(--ply);padding:6px 0;min-height:44px}
dialog{width:min(980px,94vw);max-height:90svh;background:#fff;overflow:auto}
.sheet{display:grid;grid-template-columns:1fr 1fr}
.sheet .g{display:flex;flex-direction:column;gap:4px;background:#d9dfe3}.sheet .g img{width:100%;flex:1 1 0;min-height:200px;object-fit:cover}
.sheet .c{padding:34px 34px 36px}
.sheet h3{font-size:34px;margin:4px 40px 18px 0}
.sheet ul{margin-bottom:26px}.sheet li{padding:11px 0;border-bottom:1px solid var(--line)}
dialog .x{position:absolute;top:14px;right:14px;width:48px;height:48px;display:grid;place-items:center;background:#fff}
.cycle{background:var(--slate);color:#fff}
.cycle .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.cycle .side{position:relative;min-height:520px;overflow:hidden}
.cycle .side img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cycle .txt{padding:clamp(60px,8vw,130px) var(--gut) clamp(60px,8vw,130px) clamp(28px,5vw,90px)}
.cycle ol{margin-top:clamp(34px,4vw,60px)}
.cycle li{padding:0 0 34px 34px;position:relative}
.cycle li::before{content:"";position:absolute;left:0;top:7px;width:16px;height:16px;background:var(--ply)}
.cycle li:not(:last-child)::after{content:"";position:absolute;left:7px;top:23px;bottom:-7px;width:2px;background:var(--ply)}
.cycle h3{font-size:27px;margin-bottom:6px}.cycle li p{color:#d5dde3;max-width:46ch}
.new{padding:clamp(72px,9vw,150px) 0}
.new .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(30px,6vw,110px)}
.new .lead{color:var(--soft);margin:18px 0 28px;max-width:42ch}
.cats{columns:2;column-gap:40px}
.cats li{font-family:var(--disp);font-weight:500;font-stretch:88%;font-size:clamp(22px,2vw,30px);padding:9px 0;break-inside:avoid}
.brands{grid-column:1/-1;padding-top:clamp(24px,3vw,44px);border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:12px clamp(26px,4vw,64px);align-items:baseline}
.brands p{flex:1 0 100%;color:var(--soft)}
.brands li{font-family:var(--disp);font-weight:600;font-size:clamp(20px,2vw,29px)}
.brands ul{display:contents}
.film{position:relative;color:#fff}
.film .vid{height:min(84vh,800px)}
.film .vid::after{content:"";position:absolute;inset:0;background:rgba(20,28,35,.42)}
.film .vid>button{z-index:3}
.film .cap{position:absolute;inset:auto 0 0;z-index:2;padding:0 96px clamp(30px,4vw,60px) var(--gut);pointer-events:none}
.film h2{max-width:13em}.film p{margin-top:14px;max-width:50ch;font-size:19px}
.who{padding:clamp(72px,9vw,150px) 0}
.who .wrap{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:center}
.who .ph{overflow:hidden}.who img{width:100%;aspect-ratio:4/3;object-fit:cover}
.who p{margin-top:18px;color:var(--soft);max-width:48ch}
.faq{padding:0 0 clamp(72px,9vw,150px)}
.faq h2{margin-bottom:30px}.faq details{background:#fff;margin-bottom:8px}.faq summary{padding:20px 26px}.faq h3{font-size:22px;letter-spacing:-.01em;line-height:1.3}.faq details p{padding:0 26px 24px;color:var(--soft);max-width:72ch}
.end{background:var(--ply);padding:clamp(70px,8vw,130px) 0}
.end .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(36px,6vw,110px)}
.end .big{font-family:var(--disp);font-weight:600;font-size:clamp(32px,3.6vw,54px);text-decoration:none;display:inline-block;margin:26px 0 20px;letter-spacing:-.02em}
.end address{font-style:normal;line-height:1.85}
.end form{background:#fff;padding:clamp(22px,3vw,40px);display:grid;gap:8px}
.end input,.end textarea{width:100%;border:1px solid #74828d;padding:13px;min-height:50px;background:#fff}.end [aria-invalid=true]{border-color:var(--err)}
.end .btn{background:var(--slate);color:#fff}
@media (hover:hover){.end .btn:hover{background:#26323c}}
footer{background:var(--ink);color:#c9d1d7;padding:32px 0;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 40px}
@media (max-width:1180px){.nav nav{gap:20px}.nav .tel{display:none}}
@media (max-width:960px){.nav nav,.nav .btn{display:none}.nav .tel{display:inline-flex}.nav .wrap{gap:14px;height:64px}.hero{padding-top:64px}
.cycle .in,.new .wrap,.who .wrap,.end .wrap,.sheet{grid-template-columns:1fr}.cycle .side{min-height:300px}.cycle .txt{padding-inline:var(--gut)}
.hero .row{flex-direction:column;align-items:flex-start}.hero p{max-width:40ch}.cut .say{padding-right:var(--gut)}.sheet .g img{max-height:240px}.sheet .c{padding:24px 22px 28px}}
@media (max-width:640px){h1{font-size:13.2vw}.list,.cats{grid-template-columns:1fr;columns:1}.nav .tel span{display:none}.nav .tel{width:46px;height:46px;justify-content:center}}
"""
M = [
 ('1058','Vitap Point 2','Centro di lavoro del 2014','lavoro','vitap-point2',788,788,'Centro di lavoro Vitap Point 2 bianco con rulliera di carico',
  ['Anno 2014, marcatura CE','9 mandrini verticali','2+2 mandrini orizzontali in X e 1+1 in Y','Lama per canali','Larghezza di lavoro 700 mm','Spessore massimo del pannello 50 mm']),
 ('1000','Bulleri FPM 34-14','Pantografo con piano nesting','pantografi','bulleri-3414',788,591,'Pantografo Bulleri con piano nesting nell’officina 2C Macchine',
  ['Piano nesting 3400 x 1400 mm','Elettromandrino HSD ISO30 da 8,5 kW','Cambio utensili a 8 posizioni','Controllo Osai','Pompa Becker da 250 mc']),
 ('1077','Giben Prismatic','Sezionatrice 3300 x 3300','sezionatrici','giben-prismatic',788,444,'Sezionatrice Giben Prismatic vista di fronte',
  ['Taglio 3300 x 3300 mm','6 pinze','Doppio allineatore laterale','3 tavoli a velo d’aria']),
 ('1053','Bulleri FPM 29-13','Pantografo con piano nesting','pantografi','bulleri-2913',788,591,'Pantografo Bulleri FPM 29-13 davanti alle finestre dell’officina',
  ['Piano nesting 2900 x 1300 mm','Attacco ISO30','Cambio utensili a 8 posizioni','2 pompe Becker da 100 mc','Controllo ISAC']),
]
EXTRA = {'1053':'<img src="img/bulleri-2913-piano.jpg" width="788" height="591" alt="Il piano nesting e la protezione dell’elettromandrino" loading="lazy">','1077':'<img src="img/giben-lato.jpg" width="788" height="444" alt="La stessa sezionatrice vista di lato" loading="lazy">'}
cards = ''.join(f'<article class="m" data-cat="{c}"><div class="ph"><img src="img/{i}.jpg" width="{w}" height="{hh}" alt="{alt}" loading="lazy"></div><div class="t"><p class="r">Rif. {r}</p><h3>{n}</h3><p>{k}</p><button type="button" data-open="m{r}" aria-label="Dati tecnici di {n}">Dati tecnici</button></div></article>' for r,n,k,c,i,w,hh,alt,s in M)
dialogs = ''.join(f'<dialog id="m{r}" aria-labelledby="t{r}" data-lenis-prevent><div class="sheet"><div class="g"><img src="img/{i}.jpg" width="{w}" height="{hh}" alt="{alt}" loading="lazy">{EXTRA.get(r,"")}</div><div class="c"><p class="r">Rif. {r}, {k.lower()}</p><h3 id="t{r}">{n}</h3><ul>{"".join(f"<li>{x}</li>" for x in s)}</ul><a class="btn" href="#contatti" data-oggetto="Vorrei informazioni sulla macchina rif. {r}, {n}.">Chiedete di questa macchina</a></div></div><button class="x" data-close aria-label="Chiudi">{ico("close")}</button></dialog>' for r,n,k,c,i,w,hh,alt,s in M)
FAQ = [
 ('Le macchine usate hanno una garanzia?','Sì. Le macchine usate che rivendiamo vengono prima ricondizionate e poi vendute con garanzia.'),
 ('Ritirate la mia macchina se ne compro un’altra?','Sì, ritiriamo macchine usate, le revisioniamo nella nostra officina e le rimettiamo in vendita.'),
 ('Fate assistenza anche in azienda da noi?','Sì. Abbiamo personale meccanico ed elettronico che interviene sul posto.'),
 ('Posso vedere le macchine prima di acquistarle?','Sì. A Barberino Tavarnelle c’è un’esposizione di macchine nuove e usate. Chiamate allo 055 8078012 per concordare la visita.'),
]
NAV = [('#usato','Macchine usate'),('#nuovo','Macchine nuove'),('#assistenza','Assistenza'),('#azienda','Azienda')]
nav = ''.join(f'<a href="{a}">{t}</a>' for a, t in NAV)
CATS = ['Centri di lavoro CNC','Bordatrici','Sezionatrici','Squadratrici','Levigatrici','Foratrici','Troncatrici elettroniche','Presse','Incollatrici','Verniciatura','Aspirazione','Utensili']
BR = ['Homag','Altendorf','Costa Levigatrici','Vitap','Italpresse','Omma','Salvamac','Leitz']

html = head(title='2C Macchine, macchine per il legno nuove e usate a Barberino Tavarnelle', desc='Vendita e assistenza di macchine per la lavorazione del legno, nuove e usate revisionate. Esposizione e officina a Barberino Tavarnelle (Firenze), dal 1994.', theme='#33424f', letter='2C'[0:1],
 fonts='family=Public+Sans:wght@400;600&family=Saira:wdth,wght@75..100,500..700', css=CSS, faq=FAQ, preload='<link rel="preload" as="image" href="img/multistrato.jpg">\n',
 ld={'@type':'LocalBusiness','name':'2C Macchine Srl','foundingDate':'1994','telephone':'+39 055 8078012','email':'info@2cmacchine.it','vatID':'04875340483','address':{'@type':'PostalAddress','streetAddress':'Strada di Chiano 1','postalCode':'50028','addressLocality':'Barberino Tavarnelle','addressRegion':'FI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="nav"><div class="wrap"><a class="logo" href="#main">2C Macchine</a><nav aria-label="Principale">{nav}</nav><a class="tel" href="tel:+390558078012" aria-label="Chiama 055 8078012">{ico('phone')}<span>055 8078012</span></a><a class="btn" href="#contatti">Chiedete un preventivo</a><button class="burger" data-menu aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico('menu')}</button></div></header>
<div id="menu">{nav}<a href="#contatti">Chiedete un preventivo</a></div>
<main id="main">
<section class="hero"><div class="wrap"><h1 data-intro>Macchine per il legno, nuove e rimesse a nuovo</h1><div class="row"><p>Le vendiamo, le revisioniamo e veniamo a ripararle da voi. A Barberino Tavarnelle dal 1994.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div></div></section>
<section class="cut" data-cut><div class="behind"><img data-behind src="img/sede-fronte.jpg" width="2000" height="1500" alt="La sede di 2C Macchine vista di fronte" fetchpriority="high"></div>
<div class="say"><h2>Duemila metri quadrati tra esposizione e officina</h2><p>Dietro questa facciata trovate le macchine nuove, quelle usate e chi le rimette a posto.</p></div>
<div class="half a" data-half="a" aria-hidden="true"><img src="img/multistrato.jpg" width="1900" height="1267" alt=""></div><div class="half b" data-half="b" aria-hidden="true"><img src="img/multistrato.jpg" width="1900" height="1267" alt=""></div><div class="blade" data-blade></div></section>
<section class="used" id="usato" data-filter-group><div class="wrap"><div class="top"><div><h2>Macchine usate, pronte da vedere</h2><p>Fotografate nella nostra officina. Aprite la scheda per i dati tecnici.</p></div><div class="filters" role="group" aria-label="Filtra le macchine usate"><button data-filter="*" aria-pressed="true">Tutte</button><button data-filter="pantografi" aria-pressed="false">Pantografi</button><button data-filter="lavoro" aria-pressed="false">Centri di lavoro</button><button data-filter="sezionatrici" aria-pressed="false">Sezionatrici</button></div></div><p class="count" data-count data-one="macchina" data-many="macchine" role="status">4 macchine</p><div class="list">{cards}</div></div></section>
<section class="cycle"><div class="in"><div class="side"><img src="img/officina.jpg" width="500" height="375" alt="Centro di lavoro in revisione nell’officina 2C Macchine" loading="lazy"></div><div class="txt"><h2 data-split>Cosa facciamo a una macchina usata prima di venderla</h2><ol>
<li><h3>La ritiriamo</h3><p>Prendiamo in carico la macchina che non vi serve più.</p></li>
<li><h3>La revisioniamo</h3><p>Il nostro personale meccanico ed elettronico la ricondiziona in officina.</p></li>
<li><h3>La mettiamo a norma</h3><p>La revisione segue le normative CE.</p></li>
<li><h3>La vendiamo con garanzia</h3><p>Riparte in un’altra falegnameria, con la nostra garanzia.</p></li></ol></div></div></section>
<section class="new" id="nuovo"><div class="wrap"><div><h2 data-split>Il nuovo, dalla sezionatura alla verniciatura</h2><p class="lead">Marchi tedeschi e italiani. Diteci cosa producete e vi proponiamo la macchina adatta.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div><ul class="cats">{''.join(f'<li>{c}</li>' for c in CATS)}</ul><div class="brands"><p>Marchi che trattiamo</p><ul>{''.join(f'<li>{b}</li>' for b in BR)}</ul></div></div></section>
<section class="film" id="assistenza">{video('video/falegname-771.mp4','img/falegname-771.jpg')}<div class="cap"><h2 data-split>Se la macchina si ferma, veniamo noi</h2><p>Tecnici meccanici ed elettronici per l’assistenza nella vostra azienda.</p></div></section>
<section class="who" id="azienda"><div class="wrap"><div class="ph"><img src="img/sede.jpg" width="1500" height="1125" alt="La sede di 2C Macchine a Barberino Tavarnelle" loading="lazy"></div><div><h2>Un’azienda di famiglia dal 1994</h2><p>2C Macchine nasce dall’esperienza cinquantennale del suo fondatore, che oggi la porta avanti insieme ai figli.</p><p>Trattiamo macchine nuove e usate, le revisioniamo e seguiamo chi le usa con la nostra assistenza.</p></div></div></section>
<section class="faq"><div class="wrap"><h2>Domande frequenti</h2>{faqs(FAQ)}</div></section>
<section class="end" id="contatti"><div class="wrap"><div><h2>Chiedete un preventivo</h2><a class="big" href="tel:+390558078012">055 8078012</a><address>2C Macchine Srl<br>Strada di Chiano 1<br>50028 Barberino Tavarnelle (Firenze)<br><a href="mailto:info@2cmacchine.it">info@2cmacchine.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=2C+Macchine+Strada+di+Chiano+1+Barberino+Tavarnelle" target="_blank" rel="noopener">Apri la mappa</a></address></div>
<form data-mail="info@2cmacchine.it" data-subject="Richiesta di preventivo dal sito">{field('nome','Nome e azienda',req=True,extra='autocomplete="name"')}{field('email','Email','email',True,'autocomplete="email"')}{field('telefono','Telefono (facoltativo)','tel',extra='autocomplete="tel"')}{field('messaggio','Che macchina cercate?','area',True)}<button class="btn">Chiedete un preventivo</button><p role="status"></p></form></div></section>
</main>{dialogs}
<footer><div class="wrap"><span>2C Macchine Srl, P.IVA 04875340483</span><span>Le immagini del pannello e del falegname sono illustrative.</span></div></footer>
</body></html>"""
write('2c-macchine/index.html', html)
