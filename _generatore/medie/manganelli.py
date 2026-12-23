"""Manganelli Ascensori, Colle di Val d'Elsa.
Direzione: verde petrolio notturno e la luce calda di una cabina; dentro la pagina tutto chiaro e largo.
Momento forte: un ascensore in 3D che si comanda con i loro veri tasti in braille."""
from comune import *
CSS = OSSA + """
:root{--bg:#eef3f2;--ink:#0e2426;--soft:#47595a;--notte:#0c2629;--luce:#ffb84a;--focus:#1668d6;--err:#a3190f;--gut:clamp(20px,4.6vw,78px);--max:1420px;--font:"Hanken Grotesk",system-ui,sans-serif}
h1,h2,h3,.logo{font-weight:600;letter-spacing:-.045em}
h2{font-size:clamp(38px,5.2vw,86px);line-height:.98}
.btn{background:var(--luce);color:var(--ink);border-radius:14px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#ffcb78}}
.nav nav a,.nav .btn,.nav .logo{white-space:nowrap}.nav{top:0;left:0;right:0;padding:16px var(--gut);color:#fff}
.nav.su{background:var(--bg);color:var(--ink)}
.logo{font-size:24px}
#menu{background:var(--notte);color:#fff}
.hero{position:relative;background:var(--notte);color:#fff;--focus:#fff}
.scena{position:relative;overflow:hidden}.scena canvas{display:none;position:absolute;inset:0;width:100%;height:100%}
.piano{padding:clamp(100px,16vh,170px) var(--gut) 50px;max-width:1000px}.piano+.piano{padding-top:40px}
h1{font-size:clamp(50px,min(7.9vw,15vh),146px);line-height:.88;letter-spacing:-.065em;max-width:5.6em}
.piano h2{font-size:clamp(42px,min(6.2vw,12vh),112px);line-height:.92;letter-spacing:-.055em;max-width:7em}
.piano p{font-size:clamp(18px,1.4vw,21px);line-height:1.5;max-width:32ch;margin:clamp(18px,3vh,30px) 0 26px;color:#d3e2e1}
.tasti{display:none}
.vivo{height:430vh}.vivo .scena{position:sticky;top:0;height:100svh}.vivo canvas{display:block}
.vivo .piano{position:absolute;z-index:2;left:0;top:0;width:min(100%,56vw)}.vivo .piano+.piano{padding-top:clamp(100px,16vh,170px)}
.vivo .tasti{display:flex;gap:12px;position:absolute;z-index:3;left:var(--gut);bottom:clamp(20px,4.6vh,46px);align-items:center}
.tasti button{width:66px;height:66px;padding:0;border-radius:50%;position:relative;transition:transform .14s cubic-bezier(.2,.8,.2,1)}
.tasti button::before{content:'';position:absolute;inset:-4px;border-radius:50%;background:var(--luce);opacity:0;transition:opacity .25s}
.tasti button[aria-current=true]::before{opacity:1}.tasti img{position:relative;width:100%;height:100%}
.tasti button:active{transform:scale(.93)}
.tasti span{margin-left:8px;font-size:16px;color:#d3e2e1}
.cosa ul{margin-top:clamp(34px,5vw,80px)}
.cosa li{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) clamp(120px,14vw,220px);gap:20px clamp(20px,4vw,70px);align-items:center;padding:clamp(18px,2vw,30px) 0;border-top:2px solid var(--ink)}
.cosa li h3{font-size:clamp(28px,3.4vw,56px);line-height:1}.cosa li p{color:var(--soft);max-width:38ch}.cosa li img{width:100%;aspect-ratio:1;object-fit:cover;object-position:50% 62%;border-radius:14px}
.dove{background:#fff;overflow:hidden}.dove .two{align-items:end}.dove .two p{font-size:21px;color:var(--soft);max-width:36ch}
.colonne{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,1.6vw,26px);padding:clamp(60px,8vw,130px) var(--gut) clamp(90px,11vw,190px)}
.colonne>div{display:grid;gap:clamp(12px,1.6vw,26px);align-content:start}.colonne img{width:100%;border-radius:14px}
.pronto{background:var(--luce)}.pronto .n{display:block;font-size:clamp(56px,15.4vw,300px);font-weight:600;letter-spacing:-.075em;line-height:.86;text-decoration:none;white-space:nowrap;margin:clamp(24px,4vw,60px) 0 clamp(20px,3vw,44px) -.04em}
.pronto .two p{font-size:clamp(20px,1.7vw,25px);line-height:1.4;max-width:34em}.pronto h2{font-size:clamp(34px,4vw,64px)}
@media (hover:hover) and (pointer:fine){.pronto .n:hover{text-decoration:underline;text-decoration-thickness:.05em;text-underline-offset:.1em}}
.moder{background:var(--notte);color:#fff}.moder .two{align-items:center}.moder p{font-size:20px;color:#d3e2e1;max-width:42ch;margin-top:22px}.moder img{width:100%;border-radius:14px}
.film .vid{height:min(92vh,56.25vw);aspect-ratio:auto;background:#000}
.faq details{border-bottom:2px solid #c3d0cf}.faq summary{padding:22px 0}.faq h3{font-size:22px;line-height:1.25;letter-spacing:-.02em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:58ch}
.end{background:#fff}.end .lead{margin:22px 0 34px;font-size:20px;color:var(--soft);max-width:36ch}
.end input,.end textarea{background:var(--bg);border:2px solid #8fa3a3;border-radius:12px}
footer{background:var(--notte);color:#a9bfbf;padding:34px 0;font-size:15px}
@media (max-width:960px){h1{font-size:clamp(50px,15vw,100px)}.piano h2{font-size:clamp(40px,11.4vw,80px)}.vivo .piano{width:100%;padding-top:84px}.vivo .piano+.piano{padding-top:84px}.piano p{font-size:17px;margin:14px 0 18px}.vivo{height:380vh}
.vivo .scena::after{content:"";position:absolute;inset:0 0 46%;background:linear-gradient(rgba(12,38,41,.94) 40%,transparent);z-index:1}
.vivo .tasti{justify-content:center;right:var(--gut);bottom:22px;gap:14px}.tasti span{display:none}
.cosa li{grid-template-columns:minmax(0,1fr) 96px}.cosa li p{grid-row:2;grid-column:1/-1}.colonne{grid-template-columns:repeat(2,minmax(0,1fr))}.film .vid{height:auto;aspect-ratio:16/10}}
"""
FAQ = [('Il nostro palazzo non ha il vano. Si può fare lo stesso?','Spesso sì. Possiamo montare la cabina nel giro delle scale, oppure in una torre in acciaio e vetro all’esterno. Bisogna vedere e misurare: scriveteci e fissiamo il sopralluogo.'),
 ('Uscite anche la domenica?','Sì. Il pronto intervento è attivo 24 ore su 24, tutti i giorni dell’anno, festivi compresi.'),
 ('In quali zone lavorate?','Nelle province di Siena, Firenze, Grosseto e Arezzo.'),
 ('Potete rinnovare un impianto vecchio senza rifarlo?','Sì, ci occupiamo dell’ammodernamento: si tiene quello che funziona e si aggiorna il resto.'),
 ('Lavorate con condomini ed enti pubblici?','Sì, oltre che con privati e aziende.')]
def li(t,p,f): return f'<li><h3>{t}</h3><p>{p}</p>{img(f+".jpg",900,1350,"")}</li>'
COSA = [('Ascensori','Per condomini, case, uffici ed edifici pubblici. Dentro la tromba delle scale o in un vano dedicato.','l4'),
 ('Torri esterne','Quando in casa non c’è posto: struttura in acciaio e vetro accostata alla facciata.','l8'),
 ('Piattaforme elevatrici','Per superare uno o due piani in poco spazio, anche con la carrozzina.','l2'),
 ('Montascale e poltroncine','Seguono il corrimano della scala che avete già.','l14'),
 ('Montacarichi','Per magazzini, officine e negozi.','l12')]
def col(*x): return '<div data-colonna>' + ''.join(img(f'l{n}.jpg',900,1350,a) for n,a in x) + '</div>'
html = head(title='Manganelli Ascensori, vendita, montaggio e assistenza a Colle di Val d’Elsa', desc='Ascensori, piattaforme, montascale e montacarichi nelle province di Siena, Firenze, Grosseto e Arezzo. Pronto intervento 24 ore su 24, festivi compresi.', theme='#0c2629', letter='M',
 fonts='family=Hanken+Grotesk:wght@400;500;600', css=CSS, faq=FAQ, js=['../shared/js/tre.js','sito.js'],
 ld={'@type':'HomeAndConstructionBusiness','name':'Manganelli Ascensori Srl','telephone':'+39 0577 920920','email':'info@manganelliascensori.com','areaServed':['Siena','Firenze','Grosseto','Arezzo'],'address':{'@type':'PostalAddress','streetAddress':'Via di Spugna 46','postalCode':'53034','addressLocality':'Colle di Val d’Elsa','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#cosa','Cosa montiamo'),('#lavori','Lavori'),('#pronto','Pronto intervento'),('#contatti','Contatti')],'Chiedete un sopralluogo','0577 920920','Manganelli Ascensori')}
<main id="main">
<section class="hero" data-corsa><div class="scena"><canvas aria-hidden="true"></canvas>
<div class="piano" data-piano="3"><h1>Su e giù per la Toscana</h1><p>Vendiamo, montiamo e teniamo in funzione ascensori, piattaforme e montacarichi. Da Colle di Val d’Elsa, dagli anni Settanta.</p><a class="btn" href="#contatti">Chiedete un sopralluogo</a></div>
<div class="piano" data-piano="2"><h2>Ascensori anche dove non c’è posto</h2><p>Nel giro delle scale, in una nicchia, o in una torre di vetro appoggiata alla facciata.</p><a class="btn" href="#lavori">Guardate i lavori</a></div>
<div class="piano" data-piano="1"><h2>Una scala in meno da fare</h2><p>Piattaforme, montascale e poltroncine per chi le scale non può più farle.</p><a class="btn" href="#cosa">Guardate cosa montiamo</a></div>
<div class="piano" data-piano="0"><h2>Aperti anche a Natale</h2><p>Il pronto intervento risponde 24 ore su 24, tutti i giorni dell’anno.</p><a class="btn" href="tel:+390577920920">Chiamate lo 0577 920920</a></div>
<div class="tasti" role="group" aria-label="Scegliete il piano">{''.join(f'<button type="button" data-tasto="{n}" aria-label="Piano {n}"><img src="img/tasto-{n}.webp" width="268" height="262" alt=""></button>' for n in (3,2,1,0))}<span>Premete un piano</span></div></div></section>
<section class="cosa pad" id="cosa"><div class="wrap"><h2 data-split>Cosa montiamo</h2><ul>{''.join(li(*x) for x in COSA)}</ul></div></section>
<section class="dove" id="lavori"><div class="wrap two" style="padding-top:clamp(80px,10vw,150px)"><h2 data-split>Qui prima c’erano solo le scale</h2><p>Palazzi del centro, condomini, cortili, giardini. Ogni impianto è disegnato intorno all’edificio che lo ospita.</p></div>
<div class="colonne">{col((5,'Torre in acciaio e vetro accanto a un muro in pietra'),(12,'Ascensore panoramico nel giro delle scale'),(16,'Torre in vetro tra i tetti di un centro storico'))}{col((10,'Torre in vetro sulla facciata di un condominio'),(3,'Ascensore panoramico in un vano scala'),(9,'Ascensore panoramico in un edificio moderno'))}{col((11,'Ascensore in un androne ad arco'),(8,'Torre in vetro su una terrazza in pietra'),(20,'Interno di una cabina in acciaio e vetro'))}{col((19,'Torre in vetro di cinque piani'),(6,'Ascensore accanto a una scala in marmo'),(13,'Ascensore panoramico in un vano scala antico'))}</div></section>
<section class="pronto pad" id="pronto"><div class="wrap"><h2>Bloccati? Chiamate.</h2><a class="n" href="tel:+390577920920">0577 920920</a><p style="font-size:clamp(20px,1.7vw,25px);line-height:1.4;max-width:34em">Pronto intervento continuo, 24 ore su 24, tutti i giorni dell’anno, festivi compresi.</p></div></section>
<section class="moder pad"><div class="wrap two even"><div><h2 data-split>Il vecchio impianto si può rinnovare</h2><p>Ci occupiamo anche dell’ammodernamento: dispositivi di sicurezza aggiornati, cabine nuove, comandi più semplici da usare, anche per chi ha difficoltà a muoversi o a vedere.</p></div>{img('vano.jpg',1800,1350,'Un vano ascensore visto dall’alto, con le scale intorno')}</div></section>
<section class="film">{video('video/4208.mp4','img/v-4208.jpg')}</section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Chiedete un sopralluogo</h2><p class="lead">Diteci dov’è l’edificio, quanti piani ha e se un ascensore c’è già. Se avete foto della scala, allegatele all’email.</p><address>Manganelli Ascensori Srl<br>Via di Spugna 46<br>53034 Colle di Val d’Elsa (Siena)<br><a href="tel:+390577920920">0577 920920</a><br><a href="mailto:info@manganelliascensori.com">info@manganelliascensori.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Manganelli+Ascensori+Via+di+Spugna+46+Colle+di+Val+d%27Elsa" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('info@manganelliascensori.com','Richiesta di sopralluogo dal sito','Di che edificio si tratta?','Chiedete un sopralluogo')}</div></section>
</main>
<footer><div class="wrap"><span>Manganelli Ascensori Srl</span><span>Foto dei lavori: archivio Manganelli Ascensori. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('manganelli-ascensori/index.html', html)
