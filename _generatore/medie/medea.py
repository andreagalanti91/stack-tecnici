"""Medea: l'anno della cantina è scritto sulle doghe di una botte che si fa rotolare. All'apertura si ferma sul mese in corso."""
from comune import *

S = 'medea'
MESI = [
 ('Gennaio','Travasi e freddo','I vini nuovi si travasano e si stabilizzano. Servono cartoni filtranti e coadiuvanti per la chiarifica.'),
 ('Febbraio','Prime chiarifiche','Bianchi e rosati si preparano alla bottiglia: analisi, chiarifica, prove di filtrazione.'),
 ('Marzo','Si imbottiglia','Filtrazione finale a cartuccia, poi bottiglie ed etichette. È il momento di controllare l’etichettatrice.'),
 ('Aprile','Il vino in legno','Colmature e analisi sulle barrique. Chi affina in acciaio può lavorare con chips e staves.'),
 ('Maggio','Spazio in cantina','Si svuotano le vasche e si lavano. Detergenti per acciaio, tubazioni e pompe.'),
 ('Giugno','I rossi in bottiglia','Escono dal legno e passano dal filtro. Tangenziali e cartucce fanno il lavoro delicato.'),
 ('Luglio','Si ordina il rovere','Barriques, tonneaux e botti in rovere francese si scelgono adesso, per averli a vendemmia.'),
 ('Agosto','Tutto pronto','Pompe, presse e vasche revisionate e pulite. Lieviti ed enzimi già a scaffale.'),
 ('Settembre','Vendemmia','Lieviti, enzimi e nutrimento per le fermentazioni. Se manca qualcosa, consegniamo con i nostri mezzi.'),
 ('Ottobre','Fermentazioni','Analisi frequenti in laboratorio e un enologo da chiamare quando una vasca rallenta.'),
 ('Novembre','Svinatura','Il vino lascia le bucce e va in legno o in acciaio. Batteri per la malolattica e barriques pulite.'),
 ('Dicembre','Si fa il punto','Analisi a fine malolattica e consulenza per decidere tagli, travasi e affinamento.')]
FAM = [('Biotecnologie','uva','Lieviti, batteri ed enzimi per guidare le fermentazioni.','28% 50%'),('Filtrazione','filtri','Cartoni e cartucce, filtri tangenziali, sistemi automatici.','52% 50%'),('Legno','legno','Barriques, tonneaux e botti in rovere francese. Chips e staves per chi affina in acciaio.','8% 50%'),('Coadiuvanti','bidoni','Prodotti per la chiarifica e la stabilità del vino.','60% 50%'),('Detersione','scaffali','Detergenti per vasche, tubazioni e macchine.','20% 50%'),('Macchine','linea','Pompe, impianti ed etichettatrici per etichette adesive e a colla.','25% 50%')]
GENTE = [('Giorgio Baldi','Enologo, tecnico commerciale','335 5923130','baldi'),('Veronica Paci','Tecnico commerciale','333 4771639','paci'),('Simone Becchi','Magazzino e logistica','335 1376524','becchi'),('Michela Bracali','Amministrazione','055 8078810','bracali')]
FAQ = [
 ('Consegnate voi?', 'Sì, consegniamo in cantina con i nostri mezzi.'),
 ('Fate analisi del vino?', 'Sì, nel nostro laboratorio, con metodi ufficiali. Offriamo anche consulenza viticolo-enologica.'),
 ('Come scelgo il materiale filtrante?', 'Dipende dal vino che volete ottenere. Ci dite l’obiettivo, vi aiutiamo a scegliere cartoni, cartucce o un filtro tangenziale.'),
 ('Trattate anche il legno senza barrique?', 'Sì: chips e staves dei migliori legni francesi, per affinare il vino in acciaio.')]
CSS = """
:root{--font:'Radio Canada Big',Arial,sans-serif;--vino:#54102b;--bg:#fff;--ink:#2a0715;--rosa:#ffd3dd;--ch:#f6eff2;--focus:#54102b;--err:#a3122a;--gut:clamp(20px,4vw,64px);--max:1480px}
""" + OSSA + """
h1,h2,h3{font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(40px,6vw,100px);line-height:.96}h3{font-size:clamp(23px,2vw,32px);letter-spacing:-.025em;line-height:1.1}
.btn{background:var(--rosa);color:var(--ink);border-radius:4px}
.nav{inset:0 0 auto;padding:16px var(--gut);color:#fff;transition:background-color .25s,color .25s}.nav.su{background:rgba(255,255,255,.985);color:var(--ink)}.nav.su .btn{background:var(--vino);color:#fff}
.logo{font-weight:700;font-size:28px;letter-spacing:-.06em}.nav nav a{font-weight:500}
#menu{background:var(--vino);color:#fff}#menu a{font-weight:700;letter-spacing:-.04em}
.hero{position:relative;height:100svh;min-height:700px;background:var(--vino);color:#fff;overflow:hidden;--focus:#fff}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;cursor:grab;touch-action:pan-y}.hero canvas:active{cursor:grabbing}
.hero .su2{position:absolute;left:var(--gut);right:var(--gut);top:clamp(88px,12.5vh,130px);display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(24px,5vw,90px);pointer-events:none}
.hero .su2 a,.hero .su2 button{pointer-events:auto}
.hero h1{font-size:min(6.9vw,13.4vh);line-height:.9;letter-spacing:-.055em}
.mesi{display:grid}.mesi article{grid-area:1/1}.mesi h2{font-size:clamp(25px,2.4vw,38px);letter-spacing:-.03em;line-height:1.05}.mesi h2 span{display:none}.mesi p{font-size:19px;line-height:1.42;max-width:36em;margin-top:10px}
.js .mesi article{opacity:0;visibility:hidden;transition:opacity .22s,visibility 0s .22s}.js .mesi article.on{opacity:1;visibility:visible;transition:opacity .22s .06s}
html:not(.js) .mesi article:not(:last-child){display:none}
.azi{margin-top:18px;display:flex;gap:10px;align-items:center}
.gira{width:52px;height:52px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center;transition:background-color .16s,transform .16s cubic-bezier(.2,.8,.2,1)}.gira:active{transform:scale(.94)}.gira.su3 .i{transform:rotate(180deg)}
@media (hover:hover) and (pointer:fine){.gira:hover{background:rgba(255,255,255,.28)}}html:not(.js) .gira{display:none}
html:not(.js) .hero,.piatto{background:linear-gradient(180deg,var(--vino),rgba(84,16,43,0) 40%) 0 100%/100% 62% no-repeat,url(img/linea.webp) 50% 100%/auto 62% no-repeat var(--vino)}.piatto canvas{display:none}.piatto .mesi h2 span{display:inline}
.fam .ban{display:flex;height:clamp(480px,74vh,720px);margin-top:clamp(40px,5vw,80px)}
.fam .ban button{position:relative;flex:1 1 0;min-width:0;overflow:hidden;color:#fff;text-align:left;padding:0;transition:flex-grow .5s cubic-bezier(.22,.8,.2,1)}
.fam .ban button[aria-pressed=true]{flex-grow:4.6}
.fam .ban img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;max-width:none}
.fam .ban button::after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(30,4,14,.86),rgba(30,4,14,.12) 62%)}
.fam .ban span{position:absolute;left:26px;bottom:26px;z-index:1;width:min(420px,60vw)}
.fam .ban b{display:block;font-size:clamp(23px,2vw,32px);letter-spacing:-.03em;line-height:1.05;font-weight:700;transform-origin:0 100%;white-space:nowrap}
.fam .ban button:not([aria-pressed=true]) b{writing-mode:vertical-rl;transform:rotate(180deg);transform-origin:center;width:max-content}
.fam .ban i{display:block;font-style:normal;margin-top:8px;font-size:18px;line-height:1.4;opacity:0;transition:opacity .2s}.fam .ban button[aria-pressed=true] i{opacity:1;transition:opacity .3s .22s}.fam .ban button:not([aria-pressed=true]) i{position:absolute;visibility:hidden}
.lab{background:var(--vino);color:#fff;--focus:#fff}.lab .two{align-items:center}.lab p{font-size:clamp(20px,1.6vw,24px);max-width:32em;margin-top:24px}.lab .vid{aspect-ratio:4/3}
.gente .foto{overflow:hidden;margin-top:clamp(40px,5vw,80px)}.gente .foto img{width:100%;aspect-ratio:1024/560;object-fit:cover;object-position:50% 60%}
.gente ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px;margin-top:40px}.gente li a{display:inline-block;margin-top:10px;font-weight:700;font-size:21px;text-underline-offset:5px;min-height:32px}.gente li p{margin-top:4px}
.cons{background:var(--ch)}.cons .gri{display:grid;grid-template-columns:1.25fr 1fr;gap:clamp(16px,2vw,30px);margin-top:clamp(40px,5vw,80px)}.cons img{width:100%;height:100%;object-fit:cover}.cons p{font-size:21px;max-width:38ch;margin-top:20px}
.marche p{font-size:clamp(34px,5.6vw,94px);font-weight:700;letter-spacing:-.05em;line-height:1.03}
.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--rosa)}.cont input,.cont textarea{background:#fff;border:0;border-radius:4px}.cont .btn{background:var(--vino);color:#fff}
.cont .big{display:block;font-size:clamp(36px,4.8vw,78px);font-weight:700;letter-spacing:-.055em;text-decoration:none;margin:26px 0;line-height:1}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero .su2{grid-template-columns:minmax(0,1fr);gap:18px;top:84px}.hero h1{font-size:min(12.6vw,8.4vh)}.mesi p{font-size:17px;max-width:none}.fam .ban{flex-direction:column;height:760px}.fam .ban span{left:20px;bottom:18px;width:auto;right:20px}.fam .ban button:not([aria-pressed=true]) b{writing-mode:initial;transform:none}.gente ul{grid-template-columns:repeat(2,minmax(0,1fr))}.cons .gri{grid-template-columns:minmax(0,1fr)}.gente .foto img{aspect-ratio:4/3}}
@media (max-width:480px){.gente ul{grid-template-columns:minmax(0,1fr);gap:22px}}
"""
html = head(title='Medea, servizi per l’enologia a Barberino Val d’Elsa', desc='Biotecnologie, filtrazione, legno, coadiuvanti, detersione e macchine per la cantina. Analisi e consulenza enologica. Medea, Barberino Val d’Elsa (FI).',
 theme='#54102b', letter='M', fonts='family=Radio+Canada+Big:wght@400..700', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'],
 ld={'@type': 'LocalBusiness', 'name': 'Medea Srl', 'telephone': '+39 055 8078810', 'email': 'info@medeaenologia.it', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Loc. Grillaie, via Caduti di Nassiriya 5/O', 'postalCode': '50021', 'addressLocality': 'Barberino Val d’Elsa', 'addressRegion': 'FI', 'addressCountry': 'IT'}})
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#prodotti','Prodotti'),('#laboratorio','Laboratorio'),('#persone','Persone'),('#consegne','Consegne')],'Chiamateci','055 8078810','Medea')}
<main id="main" tabindex="-1">
<section class="hero" data-botte><canvas aria-hidden="true"></canvas>
<div class="su2"><h1>Che cosa serve in cantina?</h1><div><div class="mesi" role="status">{''.join(f'<article data-mese="{m}"><h2><span>{m}. </span>{t}</h2><p>{x}</p></article>' for m, t, x in MESI)}</div>
<div class="azi"><a class="btn" href="#contatti">Chiedete a Medea</a><button type="button" class="gira su3" data-gira="-1" aria-label="Mese precedente">{ico('down')}</button><button type="button" class="gira" data-gira="1" aria-label="Mese successivo">{ico('down')}</button></div></div></div>
</section>
<section class="fam pad" id="prodotti" style="padding-bottom:0"><div class="wrap"><h2 data-split>Sei scaffali, una cantina intera</h2></div><div class="ban" data-banda role="group" aria-label="Famiglie di prodotti">{''.join(f'<button type="button" aria-pressed="{"true" if not i else "false"}"><img src="img/{f}.webp" alt="" loading="lazy" style="object-position:{o}"><span><b>{n}</b><i>{x}</i></span></button>' for i, (n, f, x, o) in enumerate(FAM))}</div></section>
<section class="lab pad" id="laboratorio"><div class="wrap two even"><div><h2 data-split>Prima l’analisi, poi il consiglio</h2><p>Nel nostro laboratorio facciamo analisi chimiche con metodi ufficiali. Con i numeri davanti, il nostro enologo vi segue in vigna e in cantina.</p><p>Dalla lettura del vino si arriva al filtro giusto, al lievito giusto, al legno giusto.</p></div>{video('video/2448.mp4','img/v-2448.jpg')}</div></section>
<section class="gente pad" id="persone"><div class="wrap"><h2 data-split>In quattro, e rispondiamo noi</h2><div class="foto">{img('squadra.webp',1500,932,'Le quattro persone di Medea sorridono tenendo in mano alcune doghe di rovere')}</div><ul>{''.join(f'<li><h3>{n}</h3><p>{r}</p><a href="tel:+39{t.replace(" ","")}">{t}</a></li>' for n, r, t, _ in GENTE)}</ul></div></section>
<section class="cons pad" id="consegne"><div class="wrap"><div class="two even"><h2 data-split>Dal magazzino alla vostra cantina</h2><p>Siamo a Barberino Val d’Elsa da oltre vent’anni. Teniamo a scaffale quello che serve durante l’anno e lo portiamo con i nostri mezzi.</p></div><div class="gri">{img('magazzino.webp',934,621,'Il furgone di Medea nel magazzino, davanti agli scaffali')}{img('sede.webp',706,525,'La sede di Medea a Barberino Val d’Elsa')}</div></div></section>
<section class="marche pad"><div class="wrap"><p data-bright>Distribuiamo in Toscana Oenopompe, Diemme Enologia, Radoux, Pronektar, Perdomini-IOC, Pall, Erbslöh, SeitzSchenk, P.E. Labellers e Reda.</p></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Domande da cantina</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Diteci che vino state facendo</h2><a class="big" href="tel:+390558078810">055 8078810</a><address>Loc. Grillaie, via Caduti di Nassiriya 5/O<br>50021 Barberino Val d’Elsa (FI)<br><a href="mailto:info@medeaenologia.it">info@medeaenologia.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Medea+Enologia+Barberino+Val+d%27Elsa" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('info@medeaenologia.it','Richiesta dal sito','Di che cosa avete bisogno?','Prepara l’email')}</div></section>
</main><footer><div class="wrap"><span>Medea Srl, Barberino Val d’Elsa</span><span>Il calendario è indicativo: ogni annata fa a modo suo.</span></div></footer></body></html>"""
write(S + '/index.html', html)
