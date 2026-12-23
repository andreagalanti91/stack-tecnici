"""Elettro.Tec.: quadri elettrici, automazione e impianti a Colle di Val d'Elsa.
Direzione: ordine da quadro ben cablato. Bianco, grigio freddo, il rosso del marchio e il blu dei cavi.
Momento forte: si entra nella foto vera di un quadro in costruzione, un componente alla volta."""
from comune import *
CSS = OSSA + """
:root{--bg:#fff;--ink:#14181f;--soft:#525a66;--red:#cf1220;--blue:#1c3fa8;--gray:#e8ecf1;--focus:#1c3fa8;--err:#a30d13;--gut:clamp(20px,4.5vw,76px);--max:1400px;--font:"Onest",system-ui,sans-serif}
h1,h2,h3,.logo{font-weight:600;letter-spacing:-.035em}
h2{font-size:clamp(34px,4.4vw,68px);line-height:1.04}
.btn{background:var(--red);color:#fff;border-radius:8px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#a60c18}}
.nav{top:0;left:0;right:0;padding:12px var(--gut);background:rgba(255,255,255,.94)}
.logo{font-size:25px}
#menu{background:var(--ink);color:#fff}
.hero{padding:clamp(100px,15vh,150px) 0 clamp(36px,6vh,64px);background:var(--gray)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:24px 70px;align-items:end}
h1{font-size:clamp(42px,min(6.5vw,11.5vh),118px);line-height:.98;letter-spacing:-.055em;max-width:9.5em}
.hero p{font-size:clamp(18px,1.35vw,20px);color:var(--soft);max-width:38ch;margin-bottom:22px}
.quadro{position:relative;background:#1a1d22}
.scena{position:relative;overflow:hidden}
.scena>img{width:100%;height:min(86vh,75vw);object-fit:cover;object-position:50% 45%}
.tappe{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px;padding:40px var(--gut);color:#fff}
.tappe h2{font-size:clamp(24px,2.4vw,36px);margin-bottom:10px}.tappe p{color:#ccd3dd}
.guidata{height:620vh}.guidata .scena{position:sticky;top:0;height:100svh}
.guidata .scena>img{position:absolute;left:0;top:0;height:auto;width:max(100vw,133.4svh);max-width:none;aspect-ratio:4/3;will-change:transform}
.guidata .tappe{display:block;padding:0;position:absolute;inset:0}
.guidata .tappe li{position:absolute;left:var(--gut);bottom:clamp(28px,8vh,90px);width:min(430px,100vw - 2*var(--gut));background:#fff;color:var(--ink);padding:26px 28px 28px;border-radius:14px;visibility:hidden}
.guidata .tappe h2{font-size:clamp(28px,2.7vw,40px)}.guidata .tappe p{color:var(--soft)}
.usa .two{align-items:start}.usa .lead{font-size:clamp(20px,1.7vw,25px);line-height:1.42;max-width:32em}
.usa ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px clamp(20px,3vw,50px);margin-top:44px}.usa h3{font-size:23px;margin-bottom:6px}.usa li p{color:var(--soft)}
.soft{background:var(--ink);color:#fff}
.soft .capo{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:20px clamp(30px,6vw,110px);align-items:end}.soft .capo p{color:#bcc5d1;max-width:46ch}
.schermi{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.6vw,26px);margin-top:clamp(30px,4vw,64px);align-items:start}
.schermi img{width:100%;border-radius:8px}.schermi figure:nth-child(1){grid-column:1/8}.schermi figure:nth-child(2){grid-column:8/13}.schermi figure:nth-child(3){grid-column:1/7}.schermi figure:nth-child(4){grid-column:7/13}
.schermi figcaption{padding-top:12px;color:#bcc5d1;font-size:16px;max-width:44ch}
.film .vid{height:min(88vh,56.25vw);aspect-ratio:auto}
.pred .two{align-items:center}.pred p{color:var(--soft);font-size:19px;max-width:48ch;margin-top:20px}.pred img{width:100%;border-radius:14px}
.casa{background:var(--gray)}
.casa .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px clamp(16px,2.4vw,40px);margin-top:clamp(30px,4vw,60px)}
.casa img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:14px}.casa h3{font-size:clamp(23px,2vw,30px);margin:18px 0 8px}.casa p{color:var(--soft);max-width:42ch}
.storia ol{margin-top:clamp(30px,4vw,60px)}.storia li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr);gap:8px 40px;padding:24px 0;border-top:1px solid #c9d0d9;align-items:baseline}
.storia b{font-size:clamp(30px,3.4vw,52px);font-weight:600;letter-spacing:-.045em;line-height:1}.storia li p{font-size:clamp(19px,1.6vw,24px);max-width:36em;line-height:1.4}
.storia>.wrap>img{width:100%;margin-top:clamp(30px,4vw,60px);border-radius:14px;height:clamp(240px,36vw,520px);object-fit:cover}
.faq{background:var(--gray)}.faq details{border-bottom:1px solid #bcc5d1}.faq summary{padding:22px 0}.faq h3{font-size:20px;line-height:1.3;letter-spacing:-.015em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--blue);color:#fff}.end .lead{margin:22px 0 34px;max-width:40ch;font-size:19px;color:#dce4ff}.end form{--err:#ffd0c6;--focus:#fff}.end .btn{background:#fff;color:var(--ink)}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:#dce4ff}}
.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:8px}
footer{background:var(--ink);color:#bcc5d1;padding:34px 0;font-size:15px}
@media (max-width:960px){.hero .wrap,.soft .capo{grid-template-columns:minmax(0,1fr)}h1{font-size:clamp(42px,12vw,80px)}
.tappe{grid-template-columns:minmax(0,1fr)}.guidata{height:560vh}.guidata .tappe li{bottom:18px;padding:20px 22px}
.usa ul,.casa .g{grid-template-columns:minmax(0,1fr)}.schermi figure:nth-child(n){grid-column:1/-1}.film .vid{height:auto;aspect-ratio:16/10}.storia li{grid-template-columns:minmax(0,1fr)}}
"""
FAQ = [
 ('A chi serve la certificazione UL 508A?','A chi costruisce macchine o impianti da vendere negli Stati Uniti. Il quadro elettrico va progettato e prodotto secondo quella norma, e noi siamo certificati per farlo.'),
 ('Possiamo affidarvi solo il cablaggio?','Sì. Lavoriamo sia con chi chiede manodopera qualificata sia con chi vuole un lavoro chiavi in mano.'),
 ('Con quali PLC lavorate?','Con PLC e pannelli operatore di tutte le maggiori marche.'),
 ('Se la macchina è all’estero, come fate assistenza?','In teleassistenza: diagnostica e aggiornamenti del software si fanno da qui. Quando serve, installiamo anche presso clienti finali fuori dall’Italia.'),
 ('Fate anche impianti per abitazioni?','Sì, soprattutto ristrutturazioni di immobili di pregio, villette e piccoli lotti di appartamenti. E ci occupiamo anche delle riparazioni.'),
]
TAPPE = [(50.5,47,2.3,'Contattori','Accendono e spengono i motori. Ogni pezzo ha la sua sigla, la stessa che trovate sullo schema.'),
 (21.5,69,2.2,'Morsettiere','Qui entrano i cavi della macchina. Etichettate una per una: chi farà manutenzione tra dieci anni saprà dove guardare.'),
 (71,26,2.3,'Alimentatore e protezioni','Danno corrente ai comandi e la tolgono quando qualcosa non va.'),
 (80,88,2.1,'Relè','Portano gli ordini del PLC alla macchina. Sono a innesto: si cambiano in pochi secondi.')]
tap = ''.join(f'<li data-tappa data-x="{x}" data-y="{y}" data-z="{z}"><h2>{t}</h2><p>{p}</p></li>' for x,y,z,t,p in TAPPE)
def fg(f,w,hh,a,c): return f'<figure>{img(f+".jpg",w,hh,a)}<figcaption>{c}</figcaption></figure>'
html = head(title='Elettro.Tec., quadri elettrici UL 508A e automazione a Colle di Val d’Elsa', desc='Quadri elettrici certificati UL 508A per gli Stati Uniti, software PLC e supervisione, impianti civili, allarmi e videosorveglianza. A Colle di Val d’Elsa dal 2005.', theme='#cf1220', letter='E',
 fonts='family=Onest:wght@400;500;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/quadro-s.jpg">\n',
 ld={'@type':'Electrician','name':'Elettro.Tec. Srl','foundingDate':'2005-12','telephone':'+39 0577 929432','email':'info@elettrotec-impianti.it','vatID':'01171010521','openingHours':'Mo-Fr 08:30-12:30,14:00-18:00','address':{'@type':'PostalAddress','streetAddress':'Località Pian dell’Olmino, 82','postalCode':'53034','addressLocality':'Colle di Val d’Elsa','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#ul','Quadri UL 508A'),('#software','Software'),('#impianti','Impianti e allarmi'),('#storia','Chi siamo')],'Parliamone','0577 929432','Elettro.Tec.')}
<main id="main">
<section class="hero"><div class="wrap"><h1 data-intro>Quadri elettrici pronti per gli Stati Uniti</h1><div><p>Siamo certificati UL 508A. Progettiamo quadri, scriviamo il software che li comanda e seguiamo la macchina anche quando è dall’altra parte del mondo.</p><a class="btn" href="#contatti">Parliamone</a></div></div></section>
<section class="quadro" data-quadro aria-label="Dentro un quadro elettrico"><div class="scena" data-scena><img data-foto src="img/quadro.jpg" srcset="img/quadro-s.jpg 1400w, img/quadro.jpg 3000w" sizes="(max-width:960px) 300vw, 220vw" width="3000" height="2250" alt="Un tecnico stringe un cavo in un quadro elettrico in costruzione"><ul class="tappe">{tap}</ul></div></section>
<section class="usa pad" id="ul"><div class="wrap two"><h2 data-split>Un quadro solo per vendere anche in America</h2><div><p class="lead">Chi esporta macchine negli Stati Uniti ha bisogno di un armadio elettrico costruito secondo la norma UL 508A. Noi lo progettiamo e lo produciamo già così, a Colle di Val d’Elsa.</p><ul><li><h3>Progetto</h3><p>Schemi elettrici e scelta dei componenti.</p></li><li><h3>Costruzione</h3><p>Quadri e impianti a bordo macchina.</p></li><li><h3>Installazione</h3><p>Anche dal cliente finale, all’estero.</p></li><li><h3>Documenti</h3><p>Certificati di legge e documentazione tecnica completa.</p></li></ul></div></div></section>
<section class="soft pad" id="software"><div class="wrap"><div class="capo"><h2 data-split>Il software lo scriviamo noi</h2><p>PLC, pannelli operatore e supervisione, con tutte le maggiori marche. Queste sono schermate di impianti veri che abbiamo programmato.</p></div><div class="schermi">
{fg('supervisione',1700,956,'Schermata di supervisione di una centrale termica','Una centrale termica, con caldaie, pompe e temperature')}{fg('rotante',1493,943,'Pannello operatore di una satinatrice automatica a 180 teste','Una satinatrice automatica a 180 teste')}{fg('linea',1400,1027,'Pannello operatore di una linea di produzione','Una linea di produzione in ciclo automatico')}{fg('plc',1700,1275,'Un PLC modulare cablato su guida','Il PLC che riceve i segnali e dà gli ordini')}</div></div></section>
<section class="film">{video('video/2244.mp4','img/v-2244.jpg')}</section>
<section class="pred pad"><div class="wrap two"><div><h2 data-split>La macchina avvisa prima di rompersi</h2><p>Montiamo sensori che misurano corrente assorbita, vibrazioni e rumore. Quando un valore si allontana dal normale sapete dove intervenire, e quando.</p><p>Con il telecontrollo quei dati si leggono da qui, ovunque sia la macchina.</p></div>{img('collaudo.jpg',1200,640,'Un tecnico collauda una macchina dal computer portatile')}</div></section>
<section class="casa pad" id="impianti"><div class="wrap"><h2 data-split>Anche per case, negozi e capannoni</h2><div class="g"><div>{img('corrugati.jpg',600,450,'Un tecnico posa i tubi per un impianto elettrico')}<h3>Impianti elettrici</h3><p>Ristrutturazioni di pregio, villette, piccoli lotti. E un servizio rapido per le riparazioni.</p></div><div>{img('telecamera.jpg',600,450,'Una telecamera di sorveglianza puntata su una casa')}<h3>Allarmi e telecamere</h3><p>Siamo installatori autorizzati Sicurit Alarmitalia. Via filo o via radio, con controllo dal telefono.</p></div><div>{img('cancello.jpg',600,450,'Un cancello in ferro automatizzato')}<h3>Cancelli automatici</h3><p>Motorizzazione, sicurezza e assistenza programmata.</p></div></div></div></section>
<section class="storia pad" id="storia"><div class="wrap"><h2 data-split>È cominciata in un garage dell’Agrestone</h2><ol><li><b>2005</b><p>Quattro tecnici con mestieri diversi si mettono insieme. A dicembre nasce Elettro.Tec.</p></li><li><b>Viale dei Mille</b><p>La prima sede vera, in affitto. Dopo due anni arrivano la segretaria e il primo dipendente.</p></li><li><b>2013</b><p>Ci trasferiamo in una sede di proprietà, nella zona industriale di Pian dell’Olmino.</p></li><li><b>Oggi</b><p>Siamo in nove, e non ci siamo dimenticati del garage.</p></li></ol>{img('sede.jpg',1200,640,'La sede di Elettro.Tec. a Pian dell’Olmino')}</div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Parliamone</h2><p class="lead">Un quadro per l’America, una macchina da programmare o un allarme per casa. Raccontateci cosa vi serve.</p><address>Elettro.Tec. Srl<br>Località Pian dell’Olmino, 82<br>53034 Colle di Val d’Elsa (Siena)<br><a href="tel:+390577929432">0577 929432</a><br><a href="mailto:info@elettrotec-impianti.it">info@elettrotec-impianti.it</a><br>Lunedì-venerdì, 8.30-12.30 e 14-18</address></div>{form('info@elettrotec-impianti.it','Richiesta dal sito','Di cosa avete bisogno?','Parliamone')}</div></section>
</main>
<footer><div class="wrap"><span>Elettro.Tec. Srl, P.IVA 01171010521</span><span>Foto di quadri, schermate e sede: archivio Elettro.Tec. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('elettrotec/index.html', html)
