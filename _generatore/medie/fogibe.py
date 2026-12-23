"""FO.GI.BE.: scatole di cartone ondulato a Certaldo.
Direzione: il grigio lavanda dello studio in cui sono fotografate le loro scatole, cartone, bordeaux; caratteri strettissimi e giganti come la stampa sui cartoni.
Momento forte: la scatola si monta da sola e chi visita ci stampa sopra il nome della cantina. Poi si apre, escono le bottiglie, torna un foglio.
Foto: sito attuale di FO.GI.BE. Video Mixkit, licenza gratuita commerciale: 22734, 22744."""
from comune import *
from fermo import JS
CSS = OSSA + """
:root{--bg:#c6cad8;--ink:#2b0f1a;--soft:#4c3c4a;--vino:#7a1230;--cart:#c99a63;--focus:#7a1230;--err:#8f0f1f;--gut:clamp(18px,3vw,52px);--max:1640px;--font:"Sofia Sans",system-ui,sans-serif;--str:"Sofia Sans Extra Condensed","Arial Narrow",sans-serif}
body{font-size:18px}
h1,h2,.logo,.str{font-family:var(--str);font-weight:800;letter-spacing:-.022em}
h2{font-size:clamp(58px,9.4vw,172px);line-height:.84}
h3{font-weight:700;letter-spacing:-.015em}
.btn{background:var(--vino);color:#fff;border-radius:99px;font-weight:700}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--ink)}}
.nav{top:0;left:0;right:0;padding:14px var(--gut);transition:background-color .2s}.nav.su{background:var(--bg)}
.logo{font-size:38px;line-height:1;letter-spacing:-.01em;color:var(--vino)}
#menu{background:var(--vino);color:#fff}#menu a{font-family:var(--str);font-weight:700;font-size:54px;line-height:1.05}#menu .tel{font-size:32px}.nav:has([aria-expanded=true]){background:none!important}.nav:has([aria-expanded=true]) *{color:#fff}
.hero{position:relative}.palco{position:relative;padding:96px 0 40px}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden;z-index:1}.hero.viva canvas{opacity:1;visibility:visible}.gira{cursor:grab}.gira:active{cursor:grabbing}
.hero h1{font-size:min(19.4vw,43svh);line-height:.8;white-space:nowrap;color:var(--vino);text-align:center;letter-spacing:-.03em}
.hero.viva{height:520svh}.hero.viva .palco{position:sticky;top:0;height:100svh;overflow:hidden;padding:0}
.hero.viva h1{position:absolute;left:0;right:0;top:clamp(78px,11svh,120px)}
.ferma{display:block;width:min(92%,760px);margin:-4vw auto 0;position:relative}.hero.viva .ferma{display:none}
.prova{padding:30px var(--gut);display:grid;gap:18px;max-width:460px}
.hero.viva .prova{position:absolute;z-index:2;left:var(--gut);bottom:clamp(24px,5vh,56px);padding:0;width:min(30vw,400px)}
.prova label,.tinte>span{font-weight:700;font-size:19px}
.prova input{border:0;border-bottom:3px solid var(--ink);background:none;font-family:var(--str);font-weight:700;font-size:38px;padding:4px 0;line-height:1.1;border-radius:0}.prova input::placeholder{color:var(--ink);opacity:.62}
.tinte{padding:0 var(--gut) 30px;display:grid;gap:14px;justify-items:start}
.hero.viva .tinte{position:absolute;z-index:2;right:var(--gut);bottom:clamp(24px,5vh,56px);padding:0;justify-items:end;width:min(28vw,360px);text-align:right}
.tinte div{display:flex;gap:10px}.tinte button{width:48px;height:48px;border-radius:50%;background:var(--c);box-shadow:inset 0 0 0 1px rgba(43,15,26,.22);transition:transform .16s cubic-bezier(.23,1,.32,1)}.tinte button:active{transform:scale(.94)}.tinte [aria-pressed=true]{outline:3px solid var(--ink);outline-offset:3px}
.passo{padding:30px var(--gut);max-width:760px}.passo h2{font-size:clamp(64px,min(10vw,19svh),190px)}.passo p{font-size:clamp(18px,1.35vw,22px);max-width:30em;margin:20px 0 0}.passo .btn{margin-top:26px}
.hero.viva .passo{position:absolute;z-index:2;left:0;bottom:clamp(26px,6vh,64px);width:min(48%,760px);padding:0 0 0 var(--gut);visibility:hidden;pointer-events:none}.hero.viva .passo>*{pointer-events:auto}
.hero.viva .passo.largo{width:100%;max-width:none;padding:0 var(--gut);display:grid;grid-template-columns:auto minmax(0,34em) auto;gap:20px clamp(24px,4vw,70px);align-items:end}.hero.viva .largo h2{font-size:clamp(64px,min(8vw,16svh),150px)}.hero.viva .largo p{margin:0}.hero.viva .largo .btn{margin:0;justify-self:end}
.form{background:#fff}.form .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(24px,5vw,90px);margin-top:clamp(36px,5vw,80px);align-items:center}
.form .el button{display:block;width:100%;text-align:left;padding:20px 0;color:var(--ink);opacity:.5;transition:opacity .18s}.form .el strong{display:block;font-family:var(--str);font-weight:800;font-size:clamp(40px,4.4vw,78px);line-height:.92;letter-spacing:-.02em}.form .el span{display:grid;grid-template-rows:0fr;transition:grid-template-rows .3s cubic-bezier(.23,1,.32,1);max-width:40ch}.form .el span>em{overflow:hidden;font-style:normal}
.form .el [aria-pressed=true]{opacity:1;color:var(--vino)}.form .el [aria-pressed=true] span{grid-template-rows:1fr;color:var(--ink)}.form .el em i{display:block;font-style:normal;padding-top:10px}
.form .fo{display:grid;overflow:hidden}.form .fo img{grid-area:1/1;width:100%;opacity:0;transform:scale(1.03);transition:opacity .3s,transform .5s cubic-bezier(.23,1,.32,1)}.form .fo img.on{opacity:1;transform:none}
.nastri{overflow:hidden;padding-block:clamp(70px,9vw,140px)}.nastri .wrap{margin-bottom:clamp(36px,5vw,70px)}
.nastri ul{display:flex;gap:14px;width:max-content;will-change:transform}.nastri ul+ul{margin-top:14px}.nastri img{width:clamp(280px,31vw,560px)}
.conta{background:var(--cart);color:var(--ink);position:relative;overflow:hidden}
.conta .riga .n{max-width:none;font-size:clamp(150px,31vw,600px);line-height:.72;font-family:var(--str);font-variant-numeric:tabular-nums;color:var(--vino)}.conta .riga{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:30px clamp(30px,6vw,100px);align-items:end}
.conta .riga p{font-size:clamp(20px,1.7vw,27px);line-height:1.4;max-width:30em}
.pila{display:flex;flex-wrap:wrap;gap:5px;min-height:148px;align-content:flex-start;margin-top:clamp(30px,4vw,60px)}.pila i{width:32px;height:24px;background:linear-gradient(#a87641 0 0) center/100% 2px no-repeat,#e2ba86;animation:cade .4s cubic-bezier(.23,1,.32,1)}
@keyframes cade{from{transform:translateY(-26px);opacity:0}}
.film{position:relative;background:#000;color:#fff}.film .vid{height:min(94svh,56.25vw);aspect-ratio:auto}.film .tx{position:absolute;inset:0;padding:var(--gut);display:flex;flex-direction:column;justify-content:flex-end;pointer-events:none}.film .tx p{max-width:30em;font-size:20px;margin-top:20px}
.clienti{background:var(--vino);color:#fff}.clienti ul{margin-top:clamp(30px,4vw,60px);font-family:var(--str);font-weight:700;font-size:clamp(44px,6.4vw,118px);line-height:.96;letter-spacing:-.02em;display:flex;flex-wrap:wrap;gap:0 .42em}.clienti .due{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:center}.clienti .vid{aspect-ratio:9/14}.clienti .lead{font-size:20px;margin-top:30px;max-width:34em;color:#f3dcd6}
.storia ol{margin-top:clamp(36px,5vw,80px);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(20px,3vw,50px)}.storia li strong{display:block;font-family:var(--str);font-weight:800;font-size:clamp(76px,9vw,170px);line-height:.8;color:var(--vino);letter-spacing:-.03em}.storia li p{margin-top:18px;max-width:28ch}
.serv{background:#fff}.serv .g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(36px,6vw,110px)}.serv h2{font-size:clamp(52px,6.4vw,118px)}.serv p{font-size:20px;margin-top:22px;max-width:32em}
.faq details{border-bottom:2px solid rgba(43,15,26,.2)}.faq summary{padding:22px 0}.faq h3{font-size:clamp(20px,1.6vw,26px);line-height:1.3}.faq details p{padding:0 40px 26px 0;max-width:58ch;color:var(--soft)}
.end{background:var(--cart)}.end h2{font-size:clamp(70px,10.4vw,190px)}.end .lead{font-size:20px;margin:24px 0 34px;max-width:32em}.end address+address{margin-top:18px}
.end input,.end textarea{background:#fff;border:0;border-radius:2px}
footer{background:var(--ink);color:#dcc6cb;padding:32px 0;font-size:15px}
@media (max-width:960px){.hero h1{font-size:27vw;white-space:normal;line-height:.76}.hero.viva h1{top:84px}.hero.viva{height:460svh}
.hero.viva .prova{left:var(--gut);right:var(--gut);width:auto;max-width:none;bottom:104px;gap:6px}.prova input{font-size:32px}.hero.viva .prova .btn{display:none}.hero.viva .tinte{left:var(--gut);right:auto;width:auto;bottom:22px;justify-items:start}.hero.viva .tinte>span{display:none}
.hero.viva .passo,.hero.viva .passo.largo{width:100%;padding:0 var(--gut);display:block}.hero.viva .largo p{margin:16px 0 0}.hero.viva .largo .btn{margin-top:18px}.passo p{font-size:17px}
.form .g,.conta .riga,.clienti .due,.serv .g{grid-template-columns:minmax(0,1fr)}.form .fo{order:-1}.form .el button{padding:12px 0}.storia ol{grid-template-columns:repeat(2,minmax(0,1fr))}.film .vid{height:80svh}.clienti .vid{aspect-ratio:4/5}.pila i{width:22px;height:17px}}
@media (max-width:480px){.storia ol{grid-template-columns:minmax(0,1fr)}}
"""
TIPI = [('wrap','Wrap around','Il cartone si avvolge attorno alle bottiglie direttamente sulla linea automatica. In negozio può diventare espositore.','Sei bottiglie su un foglio di cartone che si chiude attorno a loro'),
 ('scatto','Fondo a scatto','Il fondo si blocca da solo aprendo la scatola. Si monta in un gesto, senza nastro.','Il fondo di una scatola con le ali a incastro'),
 ('fust','Fustellate','Tagliate su sagoma: maniglie, finestre, chiusure a incastro, forme fuori dal comune.','Confezione bordeaux con maniglia e finestra per due bottiglie, accanto a un astuccio bianco'),
 ('bag','Bag in box','La scatola con il foro per il rubinetto, per vino e altri liquidi sfusi.','Scatola bianca con il rubinetto per il vino sfuso')]
el = ''.join(f'<button type="button" data-pick="{k}"><strong>{n}</strong><span><em><i>{t}</i></em></span></button>' for k,n,t,_ in TIPI)
fo = ''.join(f'<img data-panel="{k}" src="img/{k}.jpg" width="1200" height="800" alt="{h(a)}" loading="lazy">' for k,_,_,a in TIPI)
# Il sito attuale è solo http e le sue foto non si sono potute scaricare: scatole disegnate in 3D e foto libere (Unsplash). Da sostituire con l'archivio dell'azienda.
N1 = [('colori','Cinque scatole da sei bottiglie: avana, bianco, bordeaux, verde e nero'),('u1','Scatole aperte una accanto all’altra'),('alto','Sei bottiglie divise da un alveare di cartone'),('u2','Scatola bianca aperta'),('u6','Scatola bassa con il coperchio'),('u3','Scatole di cartone impilate')]
N2 = [('u4','Scatola quadrata in cartone avana'),('fogli','Fogli di cartone ondulato impilati'),('u7','Vassoio in cartone con le ali aperte'),('fust','Confezione bordeaux con maniglia e finestra'),('u8','Mucchio di scatole chiuse con il nastro'),('u5','Scatola chiusa su un tavolo')]
F = lambda n, a: img(n+'.jpg', *((900,600) if n[0]=='u' else (1200,800)), a)
nas = lambda L: '<ul data-nastro>' + ''.join(f'<li>{F(n,a)}</li>' for n,a in L) + '</ul>'
COL = [('avana','Avana','#c99a63'),('bianco','Bianco','#f3f1ec'),('bordeaux','Bordeaux','#7a1230'),('verde','Verde','#23483a'),('nero','Nero','#1d1b1e')]
tin = ''.join(f'<button type="button" data-colore="{k}" aria-label="{n}" aria-pressed="{str(k=="avana").lower()}" style="--c:{c}"></button>' for k,n,c in COL)
CLI = ['Cecchi','Piccini','Silvio Nardi','Guicciardini Strozzi','Camigliano','Talenti','Tenuta di Vaira','La Colombina','Il Lebbio','Filicaja']
FAQ = [('Fate anche scatole che non sono per il vino?','Sì. Facciamo scatole in cartone ondulato di qualunque misura, per ogni prodotto. Il vino è la nostra specialità, non l’unico lavoro.'),
 ('In quanto tempo consegnate?','Anche entro 24 ore dall’ordine. Abbiamo un magazzino e camion nostri, con sponda idraulica per scaricare.'),
 ('Potete stampare il nostro marchio?','Sì. Mandateci il logo o la grafica che usate oggi e prepariamo la stampa.'),
 ('Il cartone è riciclato?','Usiamo materiali riciclabili e riciclati, e gli scarti di produzione tornano al recupero.')]
html = head(title='FO.GI.BE., scatole da vino e imballaggi in cartone a Certaldo', desc='Scatolificio a Certaldo dal 1964. Scatole in cartone ondulato su misura, specializzati nel vino: wrap around, fondo a scatto, fustellate, bag in box. Consegna anche in 24 ore.', theme='#7a1230', letter='F',
 fonts='family=Sofia+Sans+Extra+Condensed:wght@500;700;800&family=Sofia+Sans:wght@400..700', css=CSS + """/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
""", faq=FAQ, js=['../shared/js/three-scelto.min.js','../shared/js/palco.js','sito.js'],
 ld={'@type':'LocalBusiness','name':'FO.GI.BE. Srl','telephone':'+39 0571 650017','email':'ariella@fogibe.it','vatID':'03099600482','address':{'@type':'PostalAddress','streetAddress':'Via delle Città 75','postalCode':'50052','addressLocality':'Certaldo','addressRegion':'FI','addressCountry':'IT'}}) + f"""<body>{JS}
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#formati','Formati'),('#lavori','Scatole'),('#consegna','Consegna'),('#storia','Storia')],'Chiedete un preventivo','0571 650017','FO.GI.BE.')}
<main id="main">
<section class="hero" data-scatola><div class="palco"><h1 data-primo>Scatole per il vino</h1><canvas aria-hidden="true"></canvas>
<img class="ferma" src="img/ferma-scatola.webp" width="900" height="900" alt="Una scatola da sei bottiglie in cartone, chiusa e stampata">
<div class="prova" data-primo><label for="cantina">Come si chiama la vostra cantina?</label><input id="cantina" type="text" maxlength="28" autocomplete="organization" placeholder="Scrivetelo qui"><a class="btn" href="#contatti" data-porta style="justify-self:start">Chiedete un preventivo</a></div>
<div class="tinte" data-primo><span>Scegliete il cartone</span><div role="group" aria-label="Colore del cartone">{tin}</div></div>
<div class="passo" data-passo><h2>Sei bottiglie, ferme</h2><p>Un alveare di cartone le tiene separate. Il vino è la nostra specialità: lavoriamo per cantine del Chianti, di Bolgheri e di Montalcino.</p></div>
<div class="passo largo" data-passo><h2>Era un foglio</h2><p>Tagliato, stampato, piegato. Misura, spessore e grafica si decidono insieme.</p><a class="btn" href="#contatti" data-porta>Chiedete un preventivo</a></div></div></section>
<section class="form pad" id="formati"><div class="wrap"><h2 data-split>Quattro modi di chiudere</h2><div class="g" data-picker><div class="el">{el}</div><div class="fo">{fo}</div></div></div></section>
<section class="nastri" id="lavori"><div class="wrap two"><h2 data-split>Dal foglio alla cantina</h2><p style="align-self:end;font-size:20px;max-width:32em">Cartoni, astucci e confezioni regalo: il formato, il colore e la stampa li decidete voi.</p></div>{nas(N1)}{nas(N2)}</section>
<section class="conta pad" id="conta"><div class="wrap"><div class="riga"><p class="n str" aria-hidden="true" data-conta>0</p><p>È il numero di scatole che facciamo di solito nel tempo che avete passato qui sopra. Ne escono più di 60.000 al giorno, circa due al secondo in una giornata di otto ore.</p></div><div class="pila" data-pila aria-hidden="true"></div></div></section>
<section class="film" id="film">{video('video/22734.mp4','img/v-22734.jpg')}<div class="tx"><h2>Prima del vino<br>si vede la scatola</h2></div></section>
<section class="clienti pad" id="clienti"><div class="wrap due"><div><h2 data-split>Chi ci mette le bottiglie</h2><ul aria-label="Alcuni clienti">{''.join(f'<li>{x}</li>' for x in CLI)}</ul><p class="lead">E tante altre cantine e aziende che non fanno vino.</p></div>{video('video/22744.mp4','img/v-22744.jpg',720,1280)}</div></section>
<section class="serv pad" id="consegna"><div class="wrap g"><div><h2 data-split>Anche in 24 ore</h2><p>Teniamo scorte in magazzino e consegniamo con camion nostri, con la sponda idraulica. Se finite i cartoni, chiamateci: possiamo consegnare anche entro un giorno dall’ordine.</p></div><div><h2 data-split>Il cartone torna cartone</h2><p>Lavoriamo con materiali riciclabili e riciclati. Gli scarti del taglio non si buttano: tornano al recupero.</p></div></div></section>
<section class="storia pad" id="storia"><div class="wrap"><h2 data-split>I Fontanelli fanno scatole dal 1964</h2><ol><li><strong>1964</strong><p>Brunetto, Dario e Serafino Fontanelli iniziano con poche scatole al giorno.</p></li><li><strong>1971</strong><p>Nasce Imballaggi Fontanelli &amp; C., poi Scatolificio Fontanelli Serafino.</p></li><li><strong>1980</strong><p>Si registra il nome FO.GI.BE., quello di oggi.</p></li><li><strong>Oggi</strong><p>Più di 60.000 scatole al giorno, dalla stessa famiglia, a Certaldo.</p></li></ol></div></section>
<section class="faq pad" style="background:#fff"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Che scatola vi serve?</h2><p class="lead">Diteci cosa ci va dentro, le misure e quante ne servono. Vi rispondiamo con un preventivo.</p><address>Via delle Città 75<br>50052 Certaldo (Firenze)<br><a href="tel:+390571650017">0571 650017</a></address><address><a href="mailto:ariella@fogibe.it">ariella@fogibe.it</a><br><a href="mailto:duilia@fogibe.it">duilia@fogibe.it</a></address></div>{form('ariella@fogibe.it','Richiesta di preventivo dal sito','Cosa ci va dentro, che misura e quante?','Mandate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>FO.GI.BE. Srl, P.IVA 03099600482</span><span>Le scatole in 3D, le foto e i video sono illustrativi.</span></div></footer>
</body></html>"""
write('fogibe/index.html', html)
