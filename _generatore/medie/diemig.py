"""Diemig: il pezzo che si vede in foto sul banco di misura, ricostruito in 3D. Uno o cinquecento, tutti uguali."""
from comune import *

S = 'diemig'
SERV = [('Tornitura','tornitura','Sei pezzi torniti in metallo e plastica su fondo bianco','Dal perno alla flangia, fino a 670 mm di diametro e due metri di lunghezza.'),
 ('Fresatura','fresatura','Quattro pezzi fresati, tra cui una piastra con due fori alesati','Centri di lavoro verticali e orizzontali, con corse fino a 3200 mm e quarto asse.'),
 ('Carpenteria e saldatura','saldatura','Scintille durante una lavorazione di carpenteria','Strutture e particolari saldati, pronti per la lavorazione o già finiti.'),
 ('Montaggio','montaggio','Banco di montaggio con minuteria e un gruppo in lavorazione','Vi consegniamo il gruppo assemblato, non solo i pezzi.'),
 ('Collaudo','collaudo','Il pezzo misurato con il tastatore della macchina di misura','Macchina di misura Dea Scirocco con testa motorizzata, corse 1500 x 1000 x 900 mm.')]
MAC = [('Tornio Doosan Puma 480 LM','diametro 670, lunghezza 2000'),('Tornio Daewoo Puma 20','diametro 320, lunghezza 1020'),('Tornio Daewoo Puma 230ms','diametro 250, lunghezza 500, utensili motorizzati e contromandrino'),('Tornio Romi G20','diametro 280, lunghezza 540'),('Centro orizzontale e verticale FIL','corse 2500 x 1000 x 1500, tavola girevole'),('Centro verticale Fagima Fast','corse 3200 x 700 x 500'),('Centro verticale Doosan DNM 650 II','corse 1200 x 650 x 650, quarto asse'),('Centro verticale Awea BM850','corse 800 x 600 x 600'),('Centro pallettizzato Daewoo Ace VC400','corse 560 x 400 x 570')]
FAQ = [
 ('Fate anche un solo pezzo?', 'Sì. Partiamo dal pezzo unico e arriviamo a produzioni in serie.'),
 ('Che materiali lavorate?', 'Ferro, alluminio e plastica.'),
 ('Quanto ci mettete?', 'Dipende dal pezzo e dalla quantità. Gestiamo gli ordini in fretta e rispettiamo anche consegne brevi: mandateci il disegno e vi diciamo la data.'),
 ('Consegnate i pezzi già montati?', 'Sì, abbiamo un reparto di montaggio. Prima di partire i pezzi passano dalla macchina di misura.')]
CSS = """
:root{--font:'Gantari',Arial,sans-serif;--na:#052640;--ro:#d02535;--bg:#fff;--ink:#052640;--ch:#edf1f4;--focus:#d02535;--err:#a3122a;--gut:clamp(20px,4vw,64px);--max:1480px}
""" + OSSA + """
h1,h2,h3{font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(42px,6.6vw,112px);line-height:.93}h3{font-size:clamp(23px,2vw,32px);letter-spacing:-.025em;line-height:1.12}
.btn{background:var(--ro);color:#fff;border-radius:6px}
.nav{inset:0 0 auto;padding:16px var(--gut);color:#fff;transition:background-color .25s,color .25s}.nav.su{background:rgba(255,255,255,.985);color:var(--ink)}
.logo{font-weight:800;font-size:29px;letter-spacing:-.05em}.nav nav a{font-weight:500}
#menu{background:var(--na);color:#fff}#menu a{font-weight:700;letter-spacing:-.04em}
.hero{position:relative;height:100svh;min-height:690px;background:var(--na);color:#fff;overflow:hidden;--focus:#fff}
.hero canvas{position:absolute;inset:0;width:100%;height:100%}
.hero .fermo{position:absolute;right:0;bottom:0;width:46%;height:58%;object-fit:cover;border-radius:10px 0 0 0}.vivo .fermo{display:none}
.hero h1{position:absolute;left:var(--gut);top:clamp(92px,14vh,150px);font-size:min(9vw,17vh);line-height:.86;letter-spacing:-.06em}
.hero h1 span{display:block}
.banco{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(20px,3.4vw,46px);display:flex;gap:20px clamp(24px,4vw,70px);align-items:flex-end;flex-wrap:wrap}
.banco .info{max-width:350px;flex:none}.banco .info p{font-size:19px;line-height:1.4;margin-bottom:18px}
.regola{display:none;flex:1;min-width:300px;gap:18px 30px;align-items:center;background:#fff;color:var(--ink);padding:14px 22px;border-radius:10px;--focus:var(--ro)}.vivo .regola{display:flex}
.regola label{display:flex;flex-direction:column;flex:1;font-weight:600;font-size:17px}
.regola output{font-size:clamp(46px,5vw,80px);font-weight:800;letter-spacing:-.06em;line-height:.9;min-width:2.05em;font-variant-numeric:tabular-nums}
input[type=range]{width:100%;height:38px;accent-color:var(--ro)}
.mat{display:flex;gap:4px}.mat button{min-height:46px;padding:0 14px;border-radius:6px;font-weight:600;font-size:16px}.mat button[aria-pressed=true]{background:var(--na);color:#fff}
.serv{padding-bottom:0}
.serv .riga{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:clamp(24px,5vw,90px);align-items:center;margin-top:clamp(50px,7vw,120px)}.serv .riga:nth-child(even){grid-template-columns:minmax(0,1fr) minmax(0,1.45fr)}.serv .riga:nth-child(even) .foto{order:2}
.serv .foto{overflow:hidden}.serv img{width:100%}.serv .riga h3{font-size:clamp(34px,4.4vw,74px);letter-spacing:-.05em;line-height:.95}.serv .riga p{margin-top:16px;font-size:21px;max-width:26em}
.uff{position:relative;color:#fff;margin-top:clamp(80px,10vw,150px)}.uff>img{width:100%;height:min(100svh,940px);object-fit:cover}.uff::after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(5,38,64,.88),rgba(5,38,64,.05) 75%)}
.uff .wrap{position:absolute;left:0;right:0;bottom:clamp(34px,6vw,90px);z-index:1}.uff p{font-size:clamp(20px,1.7vw,25px);max-width:36em;margin-top:22px}
.mac{background:var(--ch)}.mac .due{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:clamp(30px,6vw,110px);margin-top:clamp(40px,5vw,80px);align-items:start}.mac .due>div{position:sticky;top:100px}.mac li{padding:18px 0;border-bottom:2px solid var(--ink)}.mac li p{margin-top:4px}
.tre .two{align-items:center}.tre img{width:100%;border-radius:10px}.tre p{font-size:21px;margin-top:22px;max-width:38ch}
.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--ro);color:#fff;--focus:#fff}.cont input,.cont textarea{background:#fff;color:var(--ink);border:0;border-radius:6px}.cont .btn{background:var(--na)}.cont .err{color:#fff;font-weight:600}
.cont .big{display:block;font-size:clamp(38px,5vw,84px);font-weight:800;letter-spacing:-.055em;text-decoration:none;margin:26px 0;line-height:1}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero h1{font-size:min(13.2vw,9vh);top:88px}.banco{gap:14px}.banco .info{max-width:none;width:100%;order:2;display:flex;gap:16px;align-items:center}.banco .info p{margin:0;font-size:16px;line-height:1.35}.banco .info .btn{flex:none;padding:0 18px}.regola{flex-wrap:wrap;gap:6px 16px;padding:12px 16px;min-width:0;width:100%;flex:none}.regola output{font-size:48px}.mat{width:100%}.mat button{flex:1;padding:0 6px}
.serv .riga,.serv .riga:nth-child(even),.mac .due{grid-template-columns:minmax(0,1fr)}.serv .riga:nth-child(even) .foto{order:0}.mac .due>div{position:static}.hero .fermo{width:100%;height:44%;bottom:26%;border-radius:0}}
"""
html = head(title='Diemig Tecnomeccanica, componenti meccanici di precisione a Poggibonsi', desc='Tornitura, fresatura, carpenteria, montaggio e collaudo di componenti in ferro, alluminio e plastica. Dal pezzo unico alla serie, a Poggibonsi.',
 theme='#052640', letter='D', fonts='family=Gantari:wght@400..800', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'],
 ld={'@type': 'LocalBusiness', 'name': 'Diemig Tecnomeccanica Srl', 'telephone': '+39 0577 988129', 'email': 'info@diemig.it', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Piemonte 9', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'}})
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#lavorazioni','Lavorazioni'),('#macchine','Macchine'),('#chi','Chi siamo')],'Mandateci il disegno','0577 988129','Diemig')}
<main id="main" tabindex="-1">
<section class="hero" data-serie><img class="fermo" src="img/pezzi.webp" width="1600" height="1068" alt=""><canvas aria-hidden="true"></canvas>
<h1><span>Ne serve uno?</span><span>O cinquecento?</span></h1>
<div class="banco"><div class="info"><p>Componenti di precisione in ferro, alluminio e plastica, a Poggibonsi.</p><a class="btn" href="#contatti" data-usa>Mandateci il disegno</a></div>
<div class="regola"><output for="qta" data-n>1</output><label for="qta">Quanti pezzi<input type="range" id="qta" min="0" max="100" value="0" step="1"></label><div class="mat" role="group" aria-label="Materiale"><button type="button" data-m="0" aria-pressed="false">Ferro</button><button type="button" data-m="1" aria-pressed="true">Alluminio</button><button type="button" data-m="2" aria-pressed="false">Plastica</button></div></div></div>
</section>
<section class="serv pad" id="lavorazioni"><div class="wrap"><h2 data-split>Dal disegno al pezzo montato</h2>{''.join(f'<div class="riga"><div class="foto">{img(f+".webp",1600,1068,a)}</div><div><h3>{n}</h3><p>{t}</p></div></div>' for n, f, a, t in SERV)}</div></section>
<section class="uff">{img('officina.webp',1600,1068,'L’officina di Diemig a Poggibonsi, con le macchine ai lati della corsia')}<div class="wrap"><h2>Tutto nella stessa officina</h2><p>Lavoriamo per conto terzi: ogni progetto è fatto su misura del cliente, dalla prima prova alla serie.</p></div></section>
<section class="mac pad" id="macchine"><div class="wrap"><h2 data-split>Che cosa ci sta in macchina</h2><div class="due"><div>{video('video/2241.mp4','img/v-2241.jpg')}<p style="margin-top:16px">Misure in millimetri.</p></div><ul>{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in MAC)}</ul></div></div></section>
<section class="tre pad" id="chi"><div class="wrap two even"><div>{img('squadra.webp',900,652,'Tre persone di Diemig a braccia conserte in officina')}</div><div><h2 data-split>Officina da tre generazioni</h2><p>Diemig è un’azienda giovane con un mestiere imparato in famiglia. Prendiamo in carico tutto: progetto, lavorazione, montaggio e controllo.</p></div></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Prima di ordinare</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Quanti ve ne servono?</h2><a class="big" href="tel:+390577988129">0577 988129</a><address>Via Piemonte 9<br>53036 Poggibonsi (SI)<br><a href="mailto:info@diemig.it">info@diemig.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Diemig+Tecnomeccanica+Via+Piemonte+9+Poggibonsi" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('info@diemig.it','Richiesta dal sito','Che pezzo vi serve? Materiale, misure, quantità','Prepara l’email')}</div></section>
</main><footer><div class="wrap"><span>Diemig Tecnomeccanica Srl, Poggibonsi</span><span>Il disegno si allega all’email, prima di inviarla.</span></div></footer></body></html>"""
write(S + '/index.html', html)
