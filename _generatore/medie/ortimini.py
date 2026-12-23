"""Ortimini Fonderia: getti in alluminio a San Gimignano.
Direzione: la sabbia dello stampo come fondo, lettere egiziane da targa fusa, il rosso del marchio solo sui comandi.
Momento forte: la parola Alluminio è uno stampo nella sabbia, il metallo la riempie e si raffredda."""
from comune import *
CSS = OSSA + """
:root{--bg:#e9e9ea;--ink:#1c1d21;--soft:#54565d;--red:#d0121b;--dark:#26282d;--focus:#d0121b;--err:#a30d13;--gut:clamp(20px,4.5vw,76px);--max:1360px;--font:"Zilla Slab",Georgia,serif}
body{font-size:20px;line-height:1.45}
h1,h2,h3,.logo{font-weight:700;letter-spacing:-.02em}
h2{font-size:clamp(38px,5vw,80px);line-height:1}
.btn{background:var(--red);color:#fff;border-radius:3px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#a50c14}}
.nav{top:0;left:0;right:0;padding:10px var(--gut);background:var(--bg)}
.logo{font-size:28px}
#menu{background:var(--dark);color:#fff}
.hero{min-height:100svh;background:linear-gradient(rgba(192,192,195,.36),rgba(192,192,195,.36)),#b3b3b5 url(img/sabbia.jpg) 50% 0/cover;padding:clamp(90px,13vh,130px) 0 clamp(34px,6vh,64px);display:flex;flex-direction:column;gap:clamp(20px,4vh,44px)}
h1{display:block;margin-block:auto}h1 .a{display:block;font-size:clamp(40px,min(6vw,10vh),100px);line-height:1;padding-inline:var(--gut);max-width:none}
.stampo{position:relative;width:calc(100% - 2*var(--gut) + 3.2vw);margin:clamp(6px,1.4vh,18px) auto 0;aspect-ratio:2000/354;display:block}
.stampo img,.stampo .met{position:absolute;inset:0;width:100%;height:100%}
.met{display:none;-webkit-mask:url(img/stampo.webp) 0 0/100% 100%;mask:url(img/stampo.webp) 0 0/100% 100%;background:#f08a1d;overflow:hidden}
.met video{width:100%;height:100%;object-fit:cover;object-position:0 14%;transform:scale(1.75);transform-origin:0 0}
.met::after{content:"";position:absolute;inset:0;background:linear-gradient(#ffc34d,#f0560c);mix-blend-mode:multiply;opacity:.8}
.met::before{content:"";position:absolute;inset:0;z-index:1;background:#6d1a08;opacity:0}
.pronto .met{display:block;clip-path:inset(100% 0 0)}
.pronto .getto{opacity:0}
.colato .met{clip-path:inset(0);transition:clip-path 2.9s cubic-bezier(.35,.1,.45,1)}
.freddo .met{opacity:0;transition:clip-path 2.9s,opacity .6s 2.8s}
.freddo .met::before{opacity:.92;transition:opacity 1.5s ease-in}
.freddo .getto{opacity:1;transition:opacity 2.1s ease-in .9s}
.hero .giu{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px 60px;align-items:end}
.hero p{font-size:clamp(20px,1.7vw,26px);max-width:36ch;font-weight:500}
.hero .az{display:flex;flex-wrap:wrap;gap:10px;justify-content:flex-end}
.hero .az button{min-height:52px;padding:0 22px;border-radius:3px;border:2px solid var(--ink);background:rgba(233,233,234,.6);font-weight:600;transition:transform .16s}.hero .az button:active{transform:scale(.97)}
.pezzi .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px clamp(20px,4vw,70px);align-items:start;margin-top:clamp(30px,5vw,70px)}
.pezzi .p{height:clamp(220px,25vw,360px);display:flex;align-items:center;justify-content:center}.pezzi .p img{max-height:100%;width:auto;filter:drop-shadow(0 26px 22px rgba(30,32,38,.32))}
.pezzi h3{font-size:clamp(24px,2vw,30px);margin-bottom:6px}.pezzi li p{color:var(--soft);max-width:36ch}
.pezzi .sett{margin-top:clamp(50px,6vw,90px);font-size:clamp(24px,2.9vw,44px);line-height:1.22;letter-spacing:-.015em;font-weight:500;max-width:27em}
.proc{background:var(--dark);color:#fff}
.proc ul{margin-top:clamp(30px,4vw,60px)}
.proc li{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:8px clamp(30px,6vw,110px);padding:clamp(24px,3vw,44px) 0;border-top:2px solid #4a4d55;align-items:baseline}
.proc h3{font-size:clamp(34px,4.6vw,74px);line-height:1}.proc li p{color:#cfd1d6;max-width:46ch}
.lega .two{align-items:start}.lega dl div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:4px 26px;padding:18px 0;border-bottom:2px solid #cbccd0;align-items:baseline}.lega dt{font-weight:700;font-size:26px}.lega dd{margin:0;color:var(--soft)}.lega .lead{margin-top:20px;max-width:34ch}
.cons{background:linear-gradient(rgba(192,192,195,.5),rgba(192,192,195,.5)),#b3b3b5 url(img/sabbia.jpg) 50% 50%/cover}
.cons .sc{display:flex;flex-wrap:wrap;gap:10px;margin:clamp(26px,3vw,44px) 0;border:0;padding:0}
.cons label{position:relative;cursor:pointer}
.cons input{position:absolute;opacity:0;inset:0;width:100%;height:100%;min-height:0;margin:0;cursor:pointer}
.cons label span{display:block;padding:14px 22px;font-size:clamp(22px,2.2vw,32px);font-weight:600;border:2px solid var(--ink);background:rgba(233,233,234,.6);border-radius:3px;transition:background-color .16s,color .16s,transform .16s}
.cons label:active span{transform:scale(.98)}.cons input:checked+span{background:var(--ink);color:#fff}.cons input:focus-visible+span{outline:3px solid var(--red);outline-offset:3px}
.cons .fr{display:flex;flex-wrap:wrap;gap:18px 34px;align-items:center;font-size:24px;font-weight:500}
.contr .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);align-items:start}
.contr ul{display:grid;gap:26px}.contr h3{font-size:28px;margin-bottom:4px}.contr li p{color:var(--soft);max-width:44ch}
.storia{background:#d8d9dc}.storia ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px clamp(18px,3vw,46px);margin-top:clamp(30px,4vw,60px)}
.storia b{display:block;font-size:clamp(46px,5.6vw,92px);line-height:1;letter-spacing:-.04em;margin-bottom:10px}.storia li p{max-width:30ch}
.storia .ft{display:grid;grid-template-columns:repeat(2,minmax(0,600px));gap:clamp(12px,1.6vw,24px);margin-top:clamp(40px,5vw,70px)}
.faq details{border-bottom:2px solid #cbccd0}.faq summary{padding:20px 0}.faq h3{font-size:23px;line-height:1.3;letter-spacing:-.01em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:58ch}
.end{background:var(--dark);color:#fff}.end .lead{margin:20px 0 34px;max-width:38ch;color:#d9dade}.end form{--err:#ffb9b0;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:3px}
footer{background:#1a1b1f;color:#c3c5ca;padding:34px 0;font-size:16px}
@media (max-width:960px){.stampo{aspect-ratio:1200/705;width:calc(100% - 2*var(--gut) + 6vw)}.met{-webkit-mask-image:url(img/stampo-t.webp);mask-image:url(img/stampo-t.webp)}.met video{object-position:0 20%}
.hero .giu,.contr .g{grid-template-columns:minmax(0,1fr)}.hero .az{justify-content:flex-start}h1 .a{font-size:clamp(44px,13vw,90px)}
.pezzi .g{grid-template-columns:minmax(0,1fr);gap:44px}.pezzi .p{height:220px;justify-content:flex-start;margin-bottom:20px}.proc li{grid-template-columns:minmax(0,1fr)}.storia ol{grid-template-columns:repeat(2,minmax(0,1fr))}.lega dl div{grid-template-columns:minmax(0,1fr)}.storia .ft{grid-template-columns:minmax(0,1fr)}}
"""
FAQ = [
 ('Partite dal nostro disegno?','Sì. Produciamo getti in lega di alluminio su specifica del cliente, per fusione in terra e per pressofusione.'),
 ('Fate anche pezzi grandi?','Sì, con la formatura in terra manuale, che usiamo proprio per i getti di grande dimensione.'),
 ('Ci consegnate il pezzo già lavorato?','Sì. Oltre al getto grezzo possiamo fornirlo lavorato, collaudato a tenuta, verniciato o assemblato.'),
 ('Come controllate la qualità?','Con prove distruttive e non distruttive, analisi spettrometriche e prove meccaniche. Abbiamo la certificazione ISO 9001 dal 2007.'),
]
def doppia(n,c): return f'<picture><source media="(max-width:960px)" srcset="img/{n}-t.webp" width="1200" height="705"><img class="{c}" src="img/{n}.webp" width="2000" height="354" alt="" fetchpriority="high"></picture>'
html = head(title='Ortimini Fonderia, getti in alluminio a San Gimignano', desc='Fonderia di alluminio a San Gimignano. Fusione in terra e pressofusione, getti grezzi, lavorati, verniciati o assemblati, su vostro disegno. ISO 9001 dal 2007.', theme='#26282d', letter='O',
 fonts='family=Zilla+Slab:wght@400;500;600;700', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/sabbia.jpg">\n',
 ld={'@type':'Organization','name':'Ortimini Fonderia Srl','foundingDate':'1991','telephone':'+39 0577 945013','email':'vendite@fonderiaortimini.com','vatID':'01391220520','address':{'@type':'PostalAddress','streetAddress':'Via Fonte di Campaino 20/22','postalCode':'53037','addressLocality':'San Gimignano','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#pezzi','I getti'),('#processi','Come fondiamo'),('#consegna','Consegna'),('#storia','La fonderia')],'Mandateci un disegno','0577 945013','Ortimini')}
<main id="main">
<section class="hero"><h1><span class="a">Qui si fonde</span><span class="sr">alluminio</span><span class="stampo" data-stampo aria-hidden="true">{doppia('cavita','cav')}<span class="met"><video muted playsinline preload="auto" src="video/2861.mp4"></video></span>{doppia('getto','getto')}</span></h1>
<div class="wrap giu"><p>Getti in lega di alluminio su vostro disegno, dal pezzo unico di grandi dimensioni alla serie. A San Gimignano.</p><div class="az"><a class="btn" href="#contatti">Mandateci un disegno</a><button type="button" data-cola hidden>Colate di nuovo</button></div></div></section>
<section class="pezzi pad" id="pezzi"><div class="wrap"><h2 data-split>Usciti da qui</h2><ul class="g">
<li><div class="p">{img('collettore.webp',350,232,'Collettore in alluminio con tre bocche')}</div><h3>Collettori</h3><p>Forme cave e curve che dal pieno non si possono ricavare.</p></li>
<li><div class="p">{img('baty.webp',350,295,'Scatola in alluminio pressofuso con due aperture ovali')}</div><h3>Scatole e carter</h3><p>Pareti, nervature e fori già nella fusione.</p></li>
<li><div class="p">{img('supporto.webp',600,263,'Supporto in alluminio con sedi per viti')}</div><h3>Supporti</h3><p>Con le sedi pronte per il montaggio.</p></li></ul>
<p class="sett" data-bright>Fondiamo supporti motore, scatole di trasmissione, pompe, distributori oleodinamici e compressori. Per auto, nautica e trattori, ma anche per arredamento, edilizia, stampi e macchine tessili.</p></div></section>
<section class="proc pad" id="processi"><div class="wrap"><h2 data-split>Tre modi di riempire uno stampo</h2><ul>
<li><h3>Terra verde automatica</h3><p>Lo stampo in sabbia si forma a macchina. È il processo per le serie, con getti uguali uno all’altro.</p></li>
<li><h3>Terra a mano</h3><p>La formatura la fanno le persone. Serve per i getti di grandi dimensioni.</p></li>
<li><h3>Pressofusione</h3><p>Il metallo entra in pressione in uno stampo d’acciaio. Superfici più lisce e dettagli più fini.</p></li></ul></div></section>
{video('video/2861.mp4','img/v-2861.jpg')}
<section class="lega pad"><div class="wrap two"><div><h2 data-split>La lega giusta per il lavoro che farà</h2><p class="lead">Ci dite dove lavorerà il pezzo e scegliamo insieme la lega. Le principali che fondiamo:</p></div><dl><div><dt>Alluminio-silicio</dt><dd>Riempie bene lo stampo, anche dove le pareti sono sottili.</dd></div><div><dt>Alluminio-magnesio</dt><dd>Resiste alla corrosione, anche in ambiente marino.</dd></div><div><dt>Alluminio-rame</dt><dd>Per i pezzi che devono sopportare carichi importanti.</dd></div><div><dt>Alluminio-nichel</dt><dd>Per chi lavora ad alte temperature.</dd></div></dl></div></section>
<section class="cons pad" id="consegna"><div class="wrap" data-consegna><h2 data-split>Come lo volete ricevere?</h2><fieldset class="sc"><legend class="sr">Stato di consegna dei getti</legend>{''.join(f'<label><input type="checkbox" value="{v}"><span>{t}</span></label>' for v,t in [('sbavati e sabbiati','Sbavato e sabbiato'),('lavorati a macchina','Lavorato a macchina'),('collaudati a tenuta','Collaudato a tenuta'),('verniciati','Verniciato'),('assemblati','Assemblato')])}</fieldset><div class="fr"><span data-frase role="status">Grezzo, lavorato, collaudato, verniciato o assemblato: scegliete voi.</span><a class="btn" href="#contatti">Mandateci un disegno</a></div></div></section>
<section class="contr pad"><div class="wrap g"><h2 data-split>Prima di partire, si controlla</h2><ul><li><h3>Composizione</h3><p>L’analisi spettrometrica dice esattamente cosa c’è nella lega.</p></li><li><h3>Resistenza</h3><p>Prove meccaniche e prove distruttive sui campioni.</p></li><li><h3>Integrità</h3><p>Controlli non distruttivi: il pezzo si verifica senza rovinarlo.</p></li><li><h3>ISO 9001</h3><p>Siamo certificati dal 2007 per la fusione e la pressofusione su specifica del cliente.</p></li></ul></div></section>
<section class="storia pad" id="storia"><div class="wrap"><h2 data-split>Una fonderia di famiglia</h2><ol><li><b>1958</b><p>L’inizio dell’attività.</p></li><li><b>1972</b><p>Diventa un’impresa familiare, con gli attuali soci.</p></li><li><b>1991</b><p>Nasce la Ortimini Fonderia Srl. La formatura passa da manuale ad automatica.</p></li><li><b>2007</b><p>Arriva la certificazione ISO 9001.</p></li></ol><div class="ft">{img('sede.jpg',600,399,'La sede della fonderia a San Gimignano')}{img('camion.jpg',600,399,'L’esterno della fonderia')}</div></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandateci un disegno</h2><p class="lead">Descrivete il pezzo in due righe. Il disegno si allega all’email che si apre alla fine.</p><address>Ortimini Fonderia Srl<br>Via Fonte di Campaino 20/22, 53037 San Gimignano (Siena)<br><a href="tel:+390577945013">0577 945013</a><br><a href="mailto:vendite@fonderiaortimini.com">vendite@fonderiaortimini.com</a><br>Lunedì-venerdì, 9-13 e 15-18<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Ortimini+Fonderia+San+Gimignano" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('vendite@fonderiaortimini.com','Richiesta di offerta dal sito','Che pezzo vi serve? Misure, quantità, impiego','Mandateci un disegno')}</div></section>
</main>
<footer><div class="wrap"><span>Ortimini Fonderia Srl, P.IVA 01391220520</span><span>Foto dei getti e della sede: archivio Ortimini. Il video della colata è illustrativo.</span></div></footer>
</body></html>"""
write('ortimini/index.html', html)
