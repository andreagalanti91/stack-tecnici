"""Colorificio San Gimignano: si legge un colore da una foto e tutta la pagina si tinge di quello."""
from comune import *

S = 'colorificio-san-gimignano'
FOTO = [('finestra', 1200, 801, 'Una finestra bianca su una parete verde petrolio', 'Parete', .125, .5, 0), ('pavimento', 1200, 1030, 'Tavolo e sedute bianche su un pavimento rosso', 'Pavimento', .75, .55, .8), ('sedie', 1200, 801, 'Due sedie verdi intorno a un tavolo bianco', 'Pannelli', .67, .27, .62), ('persiane', 1200, 801, 'Persiane di legno aperte su un muro di mattoni', 'Persiane', .29, .45, .12), ('vernice', 400, 599, 'Vernice arancione versata in un barattolo', 'Vernice', .56, .3, .5)]
MARCHE = [('sayerlack', 336, 169, 'Sayerlack'), ('lineablu', 336, 142, 'Linea Blu Sayerlack'), ('icorip', 336, 100, 'Icorip Coatings'), ('bulova', 210, 169, 'Pennellificio Bulova')]
FAQ = [
 ('Come vi porto un campione?', 'Va bene un pezzo di qualsiasi materiale: legno, metallo, plastica, un frammento di intonaco. Lo leggiamo con lo spettrofotometro in negozio, a Poggibonsi.'),
 ('Se finisco la vernice, il colore si può rifare uguale?', 'Sì. Personalizzazione e ripetibilità del colore sono il nostro lavoro: la formula si pesa sulle bilance e la tinta si controlla in ogni fase.'),
 ('Lavorate solo con le imprese?', 'No. Seguiamo chi vernicia in casa e chi ha una commessa grande, con assistenza prima e dopo la lavorazione.'),
 ('Quali marche trattate?', 'Siamo rivenditore ufficiale Sayerlack per la Toscana. In negozio trovate anche Linea Blu, Icorip e i pennelli Bulova.'),
]
CSS = """
:root{--font:'Gabarito',Arial,sans-serif;--tinta:#1f6f73;--su:#fff;--bg:#fff;--ink:#17171c;--ch:#f1f1f3;--focus:#17171c;--err:#a3122a;--gut:clamp(20px,4vw,64px);--max:1480px}
""" + OSSA + """
body{font-size:18px}
h1,h2,h3{font-weight:700;letter-spacing:-.03em}
h2{font-size:clamp(42px,6.6vw,112px);line-height:.95}h3{font-size:clamp(24px,2vw,32px);letter-spacing:-.015em;line-height:1.1}
.btn{background:var(--ink);color:#fff;border-radius:14px;font-weight:600}
.nav{inset:0 0 auto;padding:14px var(--gut);color:var(--su);transition:color .3s}
.nav.su{background:rgba(255,255,255,.985);color:var(--ink)}
.logo{font-weight:800;font-size:22px;letter-spacing:-.02em;line-height:1}.nav nav a{font-weight:500}
@media (min-width:961px){.nav nav{margin-right:0}.nav:not(.su) nav{color:var(--ink);background:#fff;padding:10px 20px;border-radius:14px}}
#menu{background:var(--tinta);color:var(--su)}#menu a{font-weight:700;letter-spacing:-.02em}
.hero{position:relative;height:100svh;min-height:680px;background:var(--tinta);color:var(--su);overflow:hidden;--taglio:52%}
.hero .foto{position:absolute;inset:0 0 0 var(--taglio);background:#ddd}.hero .foto img{width:100%;height:100%;object-fit:cover;object-position:0 50%;-webkit-user-select:none;user-select:none}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.hero .testo{position:absolute;left:var(--gut);top:clamp(100px,16vh,170px);width:min(46vw,760px)}
.hero h1{font-size:min(7.3vw,14.5vh);line-height:.9;letter-spacing:-.04em;font-weight:800}
.hero .testo p{font-size:21px;line-height:1.4;max-width:27em;margin:26px 0 28px;font-weight:500}
.letto{position:absolute;left:var(--gut);bottom:clamp(20px,4vh,44px);display:flex;align-items:center;gap:14px;font-weight:600;font-size:19px;font-variant-numeric:tabular-nums}
html:not(.js) .letto,html:not(.js) .lente,html:not(.js) .prove{display:none}
.lente{position:absolute;left:0;top:0;width:112px;height:112px;margin:-56px 0 0 -56px;padding:0;border-radius:50%;cursor:grab;touch-action:none;border:14px solid var(--tinta);box-shadow:0 0 0 5px #fff,0 14px 34px rgba(0,0,0,.35),inset 0 0 0 4px #fff}
.lente:active{cursor:grabbing}.lente::after{content:'';position:absolute;left:50%;top:50%;width:12px;height:12px;margin:-6px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 1.5px var(--ink)}
.lente:focus-visible{outline:4px solid var(--ink);outline-offset:8px}
.prove{position:absolute;right:var(--gut);bottom:clamp(20px,4vh,44px);display:flex;gap:8px;align-items:center}
.prove button,.prove label{width:58px;height:58px;border-radius:14px;overflow:hidden;padding:0;border:4px solid #fff;background:#fff;transition:transform .16s cubic-bezier(.2,.8,.2,1)}.prove button:active,.prove label:active{transform:scale(.95)}
.prove button[aria-pressed=true]{border-color:var(--ink)}.prove img{width:100%;height:100%;object-fit:cover;border-radius:9px}
.prove label{width:auto;padding:0 18px;display:grid;place-items:center;font-weight:600;font-size:17px;color:var(--ink);cursor:pointer}.prove input{position:absolute;opacity:0;width:1px;min-height:1px;height:1px;padding:0}.prove label:focus-within{outline:3px solid var(--ink);outline-offset:3px}
.muro{position:relative;min-height:min(96svh,900px);display:flex;align-items:flex-start;overflow:hidden;background:#cfcfcf}
.muro img,.muro i{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.muro i{background:var(--tinta);mix-blend-mode:multiply;-webkit-mask:url(img/muro-m.webp) center/cover;mask:url(img/muro-m.webp) center/cover;transition:background-color .5s}
.muro .wrap{position:relative;padding-top:clamp(90px,13vh,150px);color:var(--su);transition:color .3s}
.passi .riga{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);margin-top:clamp(40px,5vw,80px);align-items:start}
.passi .riga>div:first-child{position:sticky;top:100px}.passi .riga img{width:100%;border-radius:28px;aspect-ratio:3/2;object-fit:cover}.passi .riga img+img{margin-top:20px}
.passi ol li{padding:0 0 clamp(30px,4vw,60px)}.passi ol p{margin-top:10px;max-width:40ch}
.gloss{position:relative;background:var(--tinta);color:var(--su);overflow:hidden;min-height:min(92svh,860px);display:flex;align-items:flex-end}
.gloss canvas{position:absolute;inset:0;width:100%;height:100%}
.gloss .wrap{position:relative;padding-block:clamp(50px,7vw,100px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px clamp(30px,6vw,110px);align-items:end}
.gloss label{display:flex;justify-content:space-between;font-weight:700;font-size:clamp(22px,2vw,30px)}.gloss .cur{background:#fff;color:var(--ink);padding:24px 26px;border-radius:24px}
input[type=range]{width:100%;height:40px;accent-color:var(--ink)}
.sup{background:var(--ch)}
.scelte{display:flex;flex-wrap:wrap;gap:4px 34px;margin:clamp(30px,4vw,60px) 0 30px}.scelte button{font-size:clamp(30px,4.4vw,72px);font-weight:700;letter-spacing:-.03em;padding:0;min-height:48px;line-height:1.1;color:#74747d;transition:color .2s}.scelte button[aria-pressed=true]{color:var(--ink)}
.pan{display:grid}.pan>div{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .25s,visibility 0s .25s;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(24px,4vw,70px)}.pan>div.on{opacity:1;visibility:visible;transition:opacity .25s}
.pan img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:28px}.pan h3+p{margin:8px 0 28px}
.gente ul{margin-top:clamp(30px,4vw,60px)}.gente li{display:flex;flex-wrap:wrap;gap:2px 30px;justify-content:space-between;align-items:baseline;padding:14px 0}.gente b{font-size:clamp(32px,4.6vw,76px);font-weight:700;letter-spacing:-.03em;line-height:1.05}
.mag{position:relative;color:#fff}.mag img.f{width:100%;min-height:560px;object-fit:cover}.mag::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,16,.72),rgba(10,10,16,.05))}
.mag .wrap{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;justify-content:center}.mag p{max-width:36ch;font-size:21px;margin-top:20px}
.marche{display:flex;flex-wrap:wrap;gap:30px 70px;align-items:center;justify-content:space-between;padding-block:44px}.marche img{height:64px;width:auto}
.casa .two{align-items:center}.casa .vid{border-radius:28px}.casa p{font-size:21px;margin-top:22px;max-width:40ch}
.faq details{padding:20px 26px;background:var(--ch);border-radius:20px;margin-bottom:10px}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--tinta);color:var(--su);--focus:currentColor;transition:background-color .5s}.cont input,.cont textarea{background:#fff;color:var(--ink);border:0;border-radius:14px}.cont .err{color:inherit;font-weight:600}
.cont .big{display:block;font-size:clamp(38px,5vw,84px);font-weight:800;letter-spacing:-.04em;text-decoration:none;margin:24px 0;line-height:1}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero{min-height:740px}.hero .foto{inset:47% 0 0 0}.hero .testo{width:auto;right:var(--gut);top:86px}.hero h1{font-size:min(14.6vw,9vh)}.hero .testo p{font-size:18px;margin:14px 0 16px}.letto{display:none}.prove{left:var(--gut);right:auto;gap:6px}.prove button{width:46px;height:46px;border-width:3px}.prove label{height:46px;padding:0 12px;font-size:16px}.lente{width:92px;height:92px;margin:-46px 0 0 -46px;border-width:12px}
.passi .riga,.gloss .wrap,.pan>div{grid-template-columns:minmax(0,1fr)}.passi .riga>div:first-child{position:static}.muro{min-height:78svh}.mag .f{height:560px}}
"""
P = ''.join(f'<button type="button" data-foto="img/{n}.webp" data-x="{x}" data-y="{y}" data-w="{w/hh:.4f}" data-ox="{ox}" aria-label="{l}" aria-pressed="{"true" if not i else "false"}"><img src="img/{n}-p.webp" width="160" height="160" alt=""></button>' for i, (n, w, hh, a, l, x, y, ox) in enumerate(FOTO))
SUP = [('legno', 'Legno', 'persiane', 'Persiane in legno verniciate', 'Mobili moderni e antichi, parquet, legno da esterno e da interno: prodotti per lavorarlo, proteggerlo e decorarlo.', 'Infissi, balconi, tetti e staccionate. Anche trattamenti preventivi e curativi contro gli insetti.'),
 ('metallo', 'Metallo', 'metallo', 'Verniciatura a spruzzo in rosso di un cassone in metallo', 'Antiruggine, anticorrosivi e smalti, con effetto brillante, satinato o antichizzato.', 'Consulenza sul trattamento e sul prodotto per ogni commessa, con assistenza prima e dopo la lavorazione.'),
 ('muro', 'Muro', 'rullo', 'Una persona dipinge una parete di giallo con il rullo', 'Traspiranti per gli ambienti umidi, igienizzanti contro le muffe, decorative per dare carattere alla stanza.', 'Vernici e tempere per interni ed esterni, anche su ordinazione per grandi commesse: antimuffa, ignifughe, decorative.'),
 ('plastica', 'Plastica', 'plastica', 'Sgabelli bianchi in plastica appena verniciati', 'Vernici ad acqua e non, a spruzzo o a pennello, che asciugano in fretta e aderiscono bene.', 'Soluzioni per PVC, policarbonato, polietilene, plastica e gomma.')]
html = head(title='Colorificio San Gimignano, il vostro colore da un campione, a Poggibonsi', desc='Portateci un campione e rifacciamo il colore per legno, metallo, muro e plastica. Rivenditore ufficiale Sayerlack per la Toscana, a Poggibonsi.',
 theme='#1f6f73', letter='C', fonts='family=Gabarito:wght@400..900', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'], preload='<link rel="preload" as="image" href="img/finestra.webp">\n',
 ld={'@type': 'Store', 'name': 'Colorificio San Gimignano Srl', 'telephone': '+39 0577 913301', 'email': 'info@colorificiosangimignano.com', 'vatID': 'IT01058570522', 'openingHours': ['Mo-Fr 08:30-12:30', 'Mo-Fr 14:00-18:00'], 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Sardegna 2', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'}})
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#colore','Il colore'),('#lucido','Finitura'),('#superfici','Superfici'),('#persone','Chi siamo')],'Chiedete un colore','0577 913301','Colorificio<br>San Gimignano')}
<main id="main" tabindex="-1">
<section class="hero" data-hero>
<div class="foto"><img src="img/finestra.webp" width="1200" height="801" alt="{FOTO[0][3]}" fetchpriority="high" draggable="false"></div>
<canvas aria-hidden="true"></canvas>
<div class="testo"><h1>Portateci un campione. Rifacciamo il colore.</h1><p>Legno, metallo, muro o plastica. Provate qui: spostate la lente su una foto e la pagina prende quel colore.</p><a class="btn" href="#contatti">Chiedete un colore</a></div>
<p class="letto" role="status" data-letto></p>
<button type="button" class="lente" aria-label="Lente che legge il colore: si sposta con le frecce"></button>
<div class="prove" role="group" aria-label="Foto da cui leggere il colore">{P}<label>La vostra<input type="file" accept="image/*" data-file></label></div>
</section>
<section class="passi pad" id="colore"><div class="wrap"><h2 data-split>Dal campione al barattolo</h2><div class="riga"><div>{img('campione.webp',1200,801,'Due mani tengono un campione di colore marrone davanti alla finestra')}{img('tintometro.webp',1200,801,'Il tintometro dosa la tinta in una latta')}</div>
<ol><li><h3>Leggiamo il campione</h3><p>Lo spettrofotometro misura il colore, a campione o su vostra richiesta, e lo traduce in una formula.</p></li><li><h3>Componiamo la tinta</h3><p>Il tintometro la dosa in qualsiasi prodotto, all’acqua o a solvente.</p></li><li><h3>Pesiamo</h3><p>Le bilance da formulazione fanno sì che la prossima latta sia uguale alla prima.</p></li><li><h3>Proviamo</h3><p>In cabina di applicazione verniciamo un campione e lo confrontiamo con il vostro.</p></li><li><h3>Misuriamo la brillantezza</h3><p>Il glossometro controlla quanto la superficie riflette la luce.</p></li></ol></div></div></section>
<section class="muro" aria-label="Il colore letto, su un muro"><img src="img/muro.webp" width="1800" height="1200" alt="Una parete con la mano di colore a metà" loading="lazy"><i aria-hidden="true"></i><div class="wrap"><h2>Eccolo sul muro</h2></div></section>
<section class="gloss" id="lucido" data-gloss><canvas aria-hidden="true"></canvas><div class="wrap"><h2>Lo stesso colore, più o meno lucido</h2><div class="cur"><label for="gl"><span>Gloss</span><output data-ogl></output></label><input type="range" id="gl" min="2" max="95" value="62"></div></div></section>
<section class="sup pad" id="superfici"><div class="wrap" data-picker="click" data-start="legno"><h2 data-split>Che cosa dovete verniciare?</h2><div class="scelte">{''.join(f'<button type="button" data-pick="{k}">{n}</button>' for k, n, *_ in SUP)}</div><div class="pan">{''.join(f'<div data-panel="{k}">{img(f+".webp",1200,801,a)}<div><h3>In casa</h3><p>{c}</p><h3>In azienda</h3><p>{z}</p></div></div>' for k, n, f, a, c, z in SUP)}</div></div></section>
<section class="gente pad" id="persone"><div class="wrap"><h2 data-split>Cinque persone, un colore alla volta</h2><ul><li><b>David Marrucci</b><span>Titolare, responsabile commerciale</span></li><li><b>Luca Bernardi</b><span>Titolare, responsabile tecnico</span></li><li><b>Roberto Terzuoli</b><span>Tintometria e formulazione</span></li><li><b>Massimo Spataro</b><span>Produzione dei colori</span></li><li><b>Daniele Gobbini</b><span>Magazzino e consegne</span></li></ul></div></section>
<section class="mag">{img('corsia.webp',2000,821,'Le corsie del magazzino, piene di latte di vernice','f')}<div class="wrap"><h2>Pronto a magazzino</h2><p>Siamo rivenditore ufficiale Sayerlack per la Toscana, a Poggibonsi da oltre vent’anni.</p></div></section>
<div class="wrap marche">{''.join(img(f'marca-{n}.png', w, hh, a) for n, w, hh, a in MARCHE)}</div>
<section class="casa pad"><div class="wrap two even">{video('video/2296.mp4','img/v-2296.jpg')}<div><h2 data-split>Verniciate da soli? Vi diciamo come</h2><p>In negozio vi aiutiamo a scegliere il prodotto e vi spieghiamo come preparare la superficie e stenderlo. Trovate anche i materiali e gli utensili per farlo.</p></div></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Le domande al banco</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Che colore vi serve?</h2><a class="big" href="tel:+390577913301">0577 913301</a><address>Via Sardegna 2, 53036 Poggibonsi (SI)<br>Dal lunedì al venerdì, 8.30-12.30 e 14.00-18.00<br><a href="mailto:info@colorificiosangimignano.com">info@colorificiosangimignano.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Colorificio+San+Gimignano+Via+Sardegna+2+Poggibonsi" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('info@colorificiosangimignano.com','Richiesta colore dal sito','Su che cosa va il colore? Materiale, misure, interno o esterno','Prepara l’email',field('colore','Colore letto dalla foto'))}</div></section>
</main><footer><div class="wrap"><span>Colorificio San Gimignano Srl, P.IVA 01058570522</span><span>Lo schermo dà solo un’idea: la lettura vera la facciamo in negozio, con lo spettrofotometro.</span></div></footer></body></html>"""
write(S + '/index.html', html)
