"""Gori Sistemi Elettrici: impianti in media e bassa tensione, automazione, supervisione.
Direzione: l'ora in cui si accendono le luci. Blu del crepuscolo preso dalla foto della sede e giallo delle finestre, niente altro.
Momento forte: la sede vera al tramonto, con le finestre che si accendono una per una."""
from comune import *
P = ['32.55% 17.06%,36.61% 9.29%,36.20% 30.52%,31.87% 36.11%','31.67% 43.13%,35.83% 38.67%,35.36% 61.61%,31.04% 63.60%','30.83% 66.82%,35.26% 64.83%,34.58% 94.03%,30.10% 92.70%','41.98% 6.82%,57.86% 16.49%,57.97% 37.91%,41.56% 30.71%','41.51% 33.74%,58.13% 40.57%,58.28% 64.17%,41.15% 61.33%','41.04% 64.45%,58.28% 67.01%,58.39% 85.31%,40.83% 85.31%','60.73% 18.86%,72.24% 26.64%,72.76% 44.64%,61.04% 39.72%','61.15% 41.99%,73.07% 46.54%,73.54% 67.20%,61.46% 65.02%','61.56% 65.31%,73.75% 69.29%,74.17% 88.15%,61.67% 85.31%','74.90% 28.82%,82.66% 33.55%,83.39% 49.57%,75.52% 46.35%','75.62% 48.44%,83.65% 51.28%,84.17% 69.10%,76.35% 67.58%','76.46% 70.24%,84.43% 71.18%,84.69% 88.15%,76.98% 88.15%','19.38% 72.51%,21.41% 71.28%,20.78% 89.57%,18.85% 88.63%']
CSS = OSSA + """
:root{--bg:#e9ebf3;--ink:#1a1e38;--soft:#4b5172;--dusk:#1f2444;--deep:#12152b;--lamp:#ffd873;--focus:#3a46a8;--err:#a3241c;--gut:clamp(20px,4.5vw,76px);--max:1400px;--font:"Schibsted Grotesk",system-ui,sans-serif}
h1,h2,h3,.logo{font-weight:600;letter-spacing:-.03em}
h2{font-size:clamp(34px,4.4vw,70px)}
.btn{background:var(--lamp);color:#1d1a0c;border-radius:999px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#ffe59f}}
.nav{top:0;left:0;right:0;padding:10px var(--gut);color:#fff;background:rgba(31,36,68,.9);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.logo{font-size:26px}
#menu{background:var(--dusk);color:#fff}
.hero{position:relative;background:var(--deep);color:#fff;min-height:100svh;overflow:hidden;display:flex;align-items:flex-end}
.casa{position:absolute;top:0;left:50%;transform:translateX(-50%);width:max(100%,1200px);aspect-ratio:1920/1055;max-height:none}
.casa img,.casa i{position:absolute;inset:0;width:100%;height:100%}
.casa [data-spenta],.casa i{display:none}
@media (scripting:enabled){.casa [data-spenta]{display:block}.casa i{display:block}}
.casa [data-spenta]{transition:opacity .9s ease-out .9s}.accesa .casa [data-spenta]{opacity:0}
.casa i{background:url(img/sede-accesa.jpg) 0 0/100% 100%;opacity:0;transition:opacity .28s cubic-bezier(.3,1.6,.6,1)}
.casa i.on{opacity:1}
.casa::after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 46%,rgba(18,21,43,.62) 72%,var(--deep) 97%);pointer-events:none}
.hero .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:18px 60px;align-items:end;padding:min(56vw,60vh) 0 clamp(28px,5vh,56px);pointer-events:none}
.hero .wrap>*{pointer-events:auto}
h1{font-size:clamp(40px,min(5.6vw,10vh),104px);line-height:1;letter-spacing:-.045em;max-width:11em}
.hero p{font-size:clamp(17px,1.3vw,20px);max-width:36ch;margin-bottom:20px;color:#dfe2f2}
.sw{display:flex;flex-wrap:wrap;gap:10px}
.sw button{min-height:52px;padding:0 24px;border-radius:999px;border:1.5px solid rgba(255,255,255,.6);font-weight:500;min-width:11.5em;transition:transform .16s}
.sw button:active{transform:scale(.97)}
.say{padding:clamp(90px,13vw,200px) 0;background:var(--dusk);color:#fff}
.say p{font-weight:500;font-size:clamp(27px,3.7vw,58px);line-height:1.18;letter-spacing:-.03em;max-width:23em}
.opera{padding-top:clamp(80px,10vw,150px)}
.opera .capo{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px clamp(30px,6vw,110px);align-items:end}
.opera .capo p{color:var(--soft);max-width:44ch;font-size:19px}
.fotos{display:grid;gap:clamp(10px,1.2vw,18px);margin-top:clamp(28px,4vw,60px)}
.fotos img{width:100%;height:100%;object-fit:cover}
.f3{grid-template-columns:2fr 1fr;grid-template-rows:repeat(2,clamp(170px,22vw,330px))}.f3 :first-child{grid-row:1/3}
.f4{grid-template-columns:repeat(4,minmax(0,1fr))}.f4 img{aspect-ratio:3/4}
.fatti{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px clamp(18px,3vw,48px);margin-top:clamp(28px,3.4vw,50px)}
.fatti b{display:block;font-size:clamp(28px,2.9vw,44px);font-weight:600;letter-spacing:-.04em;line-height:1.1;margin-bottom:6px}
.fatti li{color:var(--soft)}.fatti b{color:var(--ink)}
.villa{margin-top:clamp(80px,10vw,150px);background:var(--dusk);color:#fff;padding:clamp(80px,10vw,150px) 0}
.villa .opera{padding:0}.villa .capo p,.villa .fatti li{color:#c7cbe3}.villa .fatti b{color:var(--lamp)}
.schemi{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.2vw,18px);margin-top:clamp(28px,4vw,60px)}
.schemi figure{background:#fff;color:var(--ink);padding:clamp(10px,1.4vw,22px)}.schemi figcaption{padding-top:12px;font-size:16px;color:var(--soft)}
.altri{padding-top:clamp(50px,6vw,90px);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:30px clamp(30px,6vw,110px)}
.altri h3{font-size:clamp(24px,2vw,30px);margin-bottom:10px}.altri p{color:#c7cbe3;max-width:52ch}
.serv .two{align-items:start}
.serv [data-pick]{display:block;width:100%;text-align:left;font-size:clamp(25px,2.6vw,40px);font-weight:600;letter-spacing:-.03em;line-height:1.15;padding:13px 0;color:#7d83a4;transition:color .2s ease-out}
.serv [data-pick][aria-pressed=true]{color:var(--ink)}
.stage{position:sticky;top:100px;display:grid}
.stage figure{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .28s ease-out,visibility 0s .28s}
.stage figure.on{opacity:1;visibility:visible;transition:opacity .28s ease-out}
.stage img{width:100%;aspect-ratio:16/9;object-fit:cover}.stage figcaption{padding-top:18px;font-size:19px;max-width:54ch;color:var(--soft)}
.passi{background:#dde0ec}.passi ol{counter-reset:s;display:grid;gap:30px}
.passi li{counter-increment:s;display:grid;grid-template-columns:64px 1fr}.passi li::before{content:counter(s);font-size:32px;font-weight:600;line-height:1.1;color:#5660a8}
.passi h3{font-size:clamp(23px,2vw,30px);margin-bottom:6px}.passi li p{color:var(--soft);max-width:50ch}
.sede{display:grid;grid-template-columns:1fr 1fr}.sede img{width:100%;aspect-ratio:4/3;object-fit:cover}
.faq details{border-bottom:1px solid #b9bed6}.faq summary{padding:22px 0}.faq h3{font-size:20px;letter-spacing:-.01em;line-height:1.3}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--dusk);color:#fff}
.end .lead{font-size:19px;color:#c7cbe3;margin:22px 0 34px;max-width:42ch}
.end table{border-collapse:collapse;margin-bottom:24px}.end td{padding:4px 26px 4px 0}
.end form{--err:#ffc0ab;--focus:var(--lamp)}.end input,.end textarea{background:#2c325a;border:1px solid #8a92c4;border-radius:10px}
.end address{color:#dfe2f2}
footer{background:var(--deep);color:#b8bddc;padding:34px 0;font-size:15px}
@media (max-width:960px){.casa{width:auto;height:58svh;left:auto;right:-14%;transform:none}
.hero .wrap{grid-template-columns:minmax(0,1fr);padding-top:calc(58svh - 84px)}h1{font-size:clamp(38px,10.6vw,64px)}
.opera .capo{grid-template-columns:minmax(0,1fr)}.f3{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:auto}.f3 :first-child{grid-column:1/-1;grid-row:auto}.f3 img{aspect-ratio:4/3}
.f4{grid-template-columns:repeat(2,minmax(0,1fr))}.fatti{grid-template-columns:repeat(2,minmax(0,1fr))}.schemi{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:78%;overflow-x:auto;scroll-snap-type:x mandatory}.schemi figure{scroll-snap-align:start}
.altri{grid-template-columns:minmax(0,1fr)}.serv .stage{position:static;order:0}.passi li{grid-template-columns:44px 1fr}.sede{grid-template-columns:1fr}}
"""
FAQ = [
 ('Lavorate solo per l’industria?','No. Lavoriamo per industrie, enti pubblici, banche e residenze private: dallo stabilimento che non si può fermare alla villa con centinaia di punti luce.'),
 ('Potete rendere più efficiente un impianto che c’è già?','Sì. Analizziamo l’impianto esistente e proponiamo soluzioni per controllarlo e ridurre i consumi senza rifarlo completamente.'),
 ('Costruite voi i quadri elettrici?','Sì. Progettiamo e realizziamo quadri di media e bassa tensione: power center, MCC per il comando motori, distribuzione e automazione.'),
 ('Si può controllare l’impianto da lontano?','Sì, da computer, tablet o telefono con un normale browser. I dati vengono registrati e un guasto si vede prima che diventi un fermo.'),
 ('Lavorate anche all’estero?','Sì. Abbiamo seguito due grandi residenze in Francia e abbiamo un ufficio a Cap d’Antibes.'),
]
SERV = [('media','Media e bassa tensione','cavi',1280,582,'Cavi e connettori all’interno di un quadro elettrico','Cabine di trasformazione, trasformatori, quadri di distribuzione, power center e MCC. Dalla progettazione alla posa dei cavi, fino alla documentazione as-built di ogni dettaglio.'),
 ('auto','Automazione industriale','automazione',1700,934,'Particolare di una macchina con cablaggi e sensori','Dal piccolo PLC compatto al controllore su PC industriale. Quadri di automazione, reti di comunicazione, pannelli operatore e software di supervisione.'),
 ('smart','Edifici intelligenti','luce',1700,873,'Parete in pietra illuminata da una lampada a quattro fasci','Luci, clima, tende e audio in un unico sistema. Se una macchina rende poco, il monitoraggio lo segnala.'),
 ('energia','Efficienza e telecontrollo','fotovoltaico',1700,919,'Celle di un pannello fotovoltaico','Misuriamo i consumi, li confrontiamo con la produzione e correggiamo gli sprechi. La manutenzione si fa quando serve davvero.'),
 ('sicurezza','Sicurezza','pannello',1700,934,'Pannello di comando a parete','Antintrusione, videosorveglianza, controllo accessi e rivelazione incendi su rete IP. E la protezione dei sistemi collegati in rete.')]
btns = ''.join(f'<button type="button" data-pick="{i}" aria-pressed="{"true" if n==0 else "false"}">{t}</button>' for n,(i,t,*_) in enumerate(SERV))
figs = ''.join(f'<figure data-panel="{i}"{" class=on" if n==0 else ""}>{img(f+".jpg",w,hh,a)}<figcaption>{c}</figcaption></figure>' for n,(i,t,f,w,hh,a,c) in enumerate(SERV))
wins = ''.join(f'<i data-win style="clip-path:polygon({p})"></i>' for p in P)
def fatti(l): return '<ul class="fatti">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a,b in l) + '</ul>'

html = head(title='Gori Sistemi Elettrici, impianti elettrici e automazione a Colle di Val d’Elsa', desc='Impianti in media e bassa tensione, quadri, automazione e supervisione per industria, edifici e residenze. Centrale da 59 MW, cementificio, ville in Costa Azzurra.', theme='#1f2444', letter='G',
 fonts='family=Schibsted+Grotesk:wght@400;500;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/sede-spenta.jpg">\n<link rel="preload" as="image" href="img/sede-accesa.jpg">\n',
 ld={'@type':'Electrician','name':'Gori S.r.l. Sistemi Elettrici','foundingDate':'2007','telephone':'+39 0577 040370','email':'info@gorisrl.eu','vatID':'05707480488','openingHours':'Mo-Fr 08:30-13:00,14:00-19:00','address':{'@type':'PostalAddress','streetAddress':'Località Sant’Antonio 23, Zona Industriale Belvedere, ingresso 5','postalCode':'53034','addressLocality':'Colle di Val d’Elsa','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#lavori','Lavori'),('#servizi','Cosa facciamo'),('#metodo','Come lavoriamo'),('#domande','Domande')],'Parlateci dell’impianto','0577 040370','Gori')}
<main id="main">
<section class="hero" data-luci><div class="casa"><img src="img/sede-accesa.jpg" width="1920" height="1055" alt="La sede di Gori al tramonto, con le vetrate illuminate dall’interno" fetchpriority="high"><img data-spenta src="img/sede-spenta.jpg" width="1920" height="1055" alt="">{wins}</div>
<div class="wrap"><h1 data-intro>Impianti elettrici, dalla cabina all’ultima lampada</h1><div><p>Media e bassa tensione, automazione e supervisione per industrie, edifici e residenze. Questa è la nostra sede, a Colle di Val d’Elsa.</p><div class="sw"><a class="btn" href="#contatti">Parlateci dell’impianto</a><button type="button" data-luce data-on="Accendete le luci" data-off="Spegnete le luci" hidden></button></div></div></div></section>
<section class="say"><div class="wrap"><p data-bright>La Gori è nata nel 2007, ma la famiglia fa impianti da oltre quarant’anni. Il gruppo Sacci, che produce cemento, è diventato nostro cliente nel 1972.</p></div></section>
<section class="opera" id="lavori"><div class="wrap"><div class="capo"><h2 data-split>Una centrale da 59 megawatt</h2><p>Greve in Chianti, 2011 e 2012. Centrale a ciclo combinato Volta, per CO-VER Engineering. Abbiamo collegato turbine, trasformatori e quadri, e seguito l’avviamento insieme ai tecnici di General Electric.</p></div>
<div class="fotos f3">{img('centrale.jpg',1200,900,'La centrale a ciclo combinato di Greve in Chianti, con il camino e le strutture in acciaio')}{img('turbina.jpg',1200,900,'La turbina a gas vista da vicino, con i cablaggi')}{img('generatore.jpg',1200,900,'Collegamento dei cavi di media tensione al generatore')}</div>
{fatti([('59 MW','la potenza nominale della centrale'),('1.600 kVA','il trasformatore della cabina per i servizi ausiliari'),('Media tensione','dai due alternatori fino alla cabina di distribuzione'),('Avviamento','prove, messa in funzione e assistenza alle turbine')])}</div></section>
<section class="opera"><div class="wrap"><div class="capo"><h2 data-split>Un cementificio, cliente dal 1972</h2><p>Stabilimento di Testi, Greve in Chianti, per il Gruppo Sacci. Tra il 2008 e il 2010 abbiamo rifatto gli impianti di interi reparti, dalla macinazione all’insacco.</p></div>
<div class="fotos f4">{img('sacci-quadro.jpg',900,1200,'Quadro di distribuzione dati dello stabilimento')}{img('sacci-reparto.jpg',900,1200,'Quadro elettrico del nuovo reparto')}{img('sacci-varchi.jpg',900,1200,'Quadro per la gestione degli ingressi dei camion')}{img('sacci-varchi2.jpg',900,1200,'Quadro di comando dei varchi di accesso')}</div>
{fatti([('3 linee','di insaccamento, comandate da PLC Siemens S7'),('Macinazione','impianti e quadri dei reparti crudo e cotto'),('Fibra ottica','la nuova rete dati di tutto lo stabilimento'),('Varchi','l’ingresso automatico degli autotrasportatori')])}</div></section>
<section class="villa"><div class="opera"><div class="wrap"><div class="capo"><h2 data-split>Una villa in Francia con duecentoquaranta linee luce</h2><p>2.700 metri quadrati, un parco di sei ettari e un porto privato. L’abbiamo progettata e realizzata tra il 2011 e il 2016. Ogni impianto si comanda da un unico sistema.</p></div>
<div class="schemi">{''.join(f'<figure>{img(f+".jpg",900,1086,c)}<figcaption>{c}</figcaption></figure>' for f,c in [('schema-energia','Schema della supervisione dell’energia'),('schema-rete','Schema della rete elettrica e dei dati'),('schema-guasti','Schema del controllo di stati e guasti')])}</div>
{fatti([('2 cabine','di trasformazione, con gruppi elettrogeni da 1.250 e 880 kVA'),('18 quadri','collegati in fibra ottica e comandati da PLC'),('2 km','di anello in fibra, ridondato'),('22 zone','di riscaldamento elettrico a pavimento')])}
<div class="altri"><div><h3>Filiali Monte dei Paschi di Siena</h3><p>Dal 2011 al 2017 abbiamo realizzato impianti di sicurezza per le filiali della banca, con antintrusione e telecamere collegate a una sala controllo centrale.</p></div><div><h3>Museo Civico e Diocesano di Colle</h3><p>Nel 2017 abbiamo installato la videosorveglianza del museo, con 19 telecamere di rete.</p></div></div></div></div></section>
<section class="serv pad" id="servizi"><div class="wrap"><div class="two" data-picker><div>{btns}</div><div class="stage" aria-live="polite">{figs}</div></div></div></section>
{video('video/4319.mp4','img/v-4319.jpg')}
<section class="passi pad" id="metodo"><div class="wrap two"><h2 data-split>Chi progetta è chi accende l’impianto</h2><ol>
<li><div><h3>Ascoltiamo</h3><p>Analizziamo di cosa avete bisogno e come usate l’energia oggi.</p></div></li>
<li><div><h3>Progettiamo</h3><p>Calcoli, schemi e scelta dei componenti. Lavoriamo anche su progetti di studi esterni.</p></div></li>
<li><div><h3>Costruiamo e installiamo</h3><p>Quadri, canalizzazioni, cavi, software. Poi le prove e la messa in funzione.</p></div></li>
<li><div><h3>Documentiamo</h3><p>Consegniamo la documentazione as-built: per una modifica tra dieci anni si sa già dove mettere le mani.</p></div></li>
<li><div><h3>Vi insegniamo a usarlo</h3><p>Formiamo chi userà l’impianto, perché lo sfrutti davvero.</p></div></li></ol></div></section>
<div class="sede">{img('scala.jpg',1700,934,'La scala in vetro e acciaio nella sede di Gori')}{img('interno.jpg',1700,934,'Gli uffici della sede visti dall’alto')}</div>
<section class="faq pad" id="domande"><div class="wrap two"><h2>Prima di chiamarci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Parlateci dell’impianto</h2><p class="lead">Bastano poche righe: dove si trova, cosa deve fare, a che punto siete. Rispondiamo dal lunedì al venerdì, 8.30-13 e 14-19.</p><table><tr><td>Centralino</td><td><a href="tel:+390577040370">0577 040370</a></td></tr><tr><td>Ufficio tecnico</td><td><a href="tel:+390577040375">0577 040375</a></td></tr><tr><td>Commerciale</td><td><a href="tel:+390577040371">0577 040371</a></td></tr></table><address>Località Sant’Antonio 23, Zona Industriale Belvedere, ingresso 5<br>53034 Colle di Val d’Elsa (Siena)<br>In Francia: 83 Boulevard Francis Meilland, 06160 Cap d’Antibes<br><a href="mailto:info@gorisrl.eu">info@gorisrl.eu</a></address></div>{form('info@gorisrl.eu','Richiesta dal sito','Che impianto avete in mente?','Parlateci dell’impianto')}</div></section>
</main>
<footer><div class="wrap"><span>Gori S.r.l. Sistemi Elettrici, P.IVA 05707480488</span><span>Foto di impianti, quadri e sede: archivio Gori. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('gori/index.html', html)
