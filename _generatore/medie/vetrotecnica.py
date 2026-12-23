"""Vetrotecnica Valpesana: una lastra che si muove davanti a una terrazza fatta da loro. Si cambia tipo di vetro e la vista cambia con lui."""
from comune import *

S = 'vetrotecnica-valpesana'
BIS = [('freddo','Fa freddo vicino alla finestra','Vetrata isolante basso emissiva','Un vetro trattato trattiene il calore della stanza. Nell’intercapedine mettiamo gas argon, che isola meglio dell’aria.',['Vetro|v','Argon|g','Vetro basso emissivo|b']),
 ('caldo','D’estate entra troppo sole','Vetro a controllo solare','Lascia passare la luce e respinge buona parte del calore. Si può scegliere riflettente o selettivo.',['Vetro a controllo solare|s','Argon|g','Vetro|v']),
 ('rumore','Si sente la strada','Vetrata anti-rumore','Lastre stratificate intorno all’intercapedine smorzano il rumore che arriva da fuori.',['Stratificato|p','Argon|g','Stratificato|p']),
 ('ladri','Vorrei stare più sicuro','Stratificato anti-crimine','Più lastre incollate tra loro: se si rompe resta in piedi. Lo facciamo fino all’anti-proiettile, con certificazione.',['Vetro|v','Pellicola|l','Vetro|v','Pellicola|l','Vetro|v']),
 ('tende','Voglio luce, ma non farmi vedere','Vetrata con veneziana interna','Veneziane o plissé chiusi dentro il vetrocamera, manuali o elettrici: non prendono polvere.',['Vetro|v','Veneziana|t','Vetro|v'])]
LAV = [('scala2',1400,1867,'Scala con parapetto in vetro fissato a parete','Scale e parapetti'),('doccia2',1200,1600,'Box doccia in vetro con binari in acciaio','Box doccia'),('loggia',1200,1600,'Un porticato in mattoni chiuso con vetrate scorrevoli','Porticati chiusi'),('parete',1200,1600,'Parete in vetro satinato davanti a una camera','Pareti e porte'),('gradini',1024,768,'Gradinata illuminata con parapetto in vetro in un locale','Locali e uffici'),('copertura',1600,1200,'Copertura in ferro e vetro vista dal basso','Coperture'),('sospesa',800,1067,'Scala sospesa con parapetto in vetro','Scale interne'),('casa',1200,900,'Una casa con la parete della cucina tutta in vetro','Vetrate')]
FAQ = [
 ('Venite voi a prendere le misure?', 'Sì. Facciamo i rilievi, realizziamo su misura e installiamo con i nostri montatori.'),
 ('Lavorate anche fuori dalla Toscana?', 'Consegniamo e posiamo in tutta Italia con i nostri mezzi, uno dei quali ha la gru per le lastre più grandi.'),
 ('Le vetrate rispettano le norme di sicurezza?', 'Le vetrate isolanti sono realizzate e assemblate secondo la UNI 7697, la norma sulla sicurezza dei vetri per l’edilizia. Gli stratificati di sicurezza hanno la loro certificazione.'),
 ('Che vetro usate?', 'Vetro AGC. Per parapetti e pensiline usiamo anche Stratobel Strong, uno stratificato rigido che non ha bisogno di tempera.')]
CSS = """
:root{--font:'Instrument Sans',Arial,sans-serif;--ve:#0b3a33;--bg:#fff;--ink:#0a2622;--ac:#d8ece6;--ch:#eef5f3;--focus:#0b3a33;--err:#a3122a;--gut:clamp(20px,4vw,64px);--max:1500px}
""" + OSSA + """
h1,h2,h3{font-weight:500;letter-spacing:-.045em}
h2{font-size:clamp(42px,6.6vw,112px);line-height:.94}h3{font-size:clamp(23px,2vw,32px);letter-spacing:-.03em;line-height:1.12}
.btn{background:var(--ve);color:#fff;border-radius:0}
.nav{inset:0 0 auto;padding:16px var(--gut);transition:background-color .25s}.nav.su{background:rgba(255,255,255,.985)}
.logo{font-weight:600;font-size:21px;letter-spacing:-.035em}.nav nav a{font-weight:500}
#menu{background:var(--ac)}#menu a{font-weight:500;letter-spacing:-.04em}
.hero{position:relative;height:100svh;min-height:680px;overflow:hidden;background:#cfdde2}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 8%}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;touch-action:pan-y}.vivo canvas{opacity:1}
.hero h1{position:absolute;left:var(--gut);top:clamp(92px,14vh,150px);font-size:min(9.2vw,19vh);line-height:.9;letter-spacing:-.06em;pointer-events:none}
.hero h1 span{display:block;width:max-content}@media (min-width:961px){.hero h1 span+span{display:inline-block}.hero h1 span:nth-child(2){margin-right:.2em}}.vivo h1{color:transparent}
.banco{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(20px,3.4vw,46px);display:flex;gap:14px 30px;align-items:flex-end;justify-content:space-between;flex-wrap:wrap;pointer-events:none}.banco>*{pointer-events:auto}
.banco .info{background:#fff;padding:20px 22px;max-width:430px}.banco .info p{font-size:18px;line-height:1.4;margin-bottom:16px}
.vetri{display:none;background:#fff}.vivo .vetri{display:flex}
.vetri button{min-height:58px;padding:0 22px;font-weight:500;font-size:17px;position:relative}.vetri button[aria-pressed=true]{background:var(--ve);color:#fff}
.bis{background:var(--bg)}
.bis .corpo{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);margin-top:clamp(40px,5vw,80px);align-items:start}
.bis .el button{display:block;text-align:left;width:100%;font-size:clamp(26px,2.9vw,46px);letter-spacing:-.04em;line-height:1.1;font-weight:500;padding:13px 0;min-height:48px;color:#6b807b;transition:color .2s}.bis .el button[aria-pressed=true]{color:var(--ink)}
.pan{display:grid}.pan>div{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .22s,visibility 0s .22s}.pan>div.on{opacity:1;visibility:visible;transition:opacity .22s}
.sez{display:flex;height:clamp(240px,34vh,340px);background:linear-gradient(90deg,#c9e2f2,#f4f1e6);padding:0 14%;margin-bottom:26px}
.sez i{font-style:normal;position:relative;display:block}.sez i span{position:absolute;left:50%;bottom:14px;writing-mode:vertical-rl;transform:translateX(-50%) rotate(180deg);font-size:15px;font-weight:600;white-space:nowrap}
.sez .v,.sez .b,.sez .s,.sez .p{flex:1;background:rgba(98,180,158,.62);border-inline:3px solid #2f8a73}.sez .b{border-left:9px solid #e08a2c}.sez .s{background:rgba(52,92,110,.72);color:#fff;border-left:9px solid #17323f}.sez .p{background:repeating-linear-gradient(90deg,rgba(98,180,158,.7) 0 30%,rgba(255,255,255,.85) 30% 36%,rgba(98,180,158,.7) 36% 66%)}
.sez .g{flex:2.1}.sez .l{flex:.42;background:rgba(255,255,255,.9)}.sez .t{flex:2.1;background:repeating-linear-gradient(0deg,rgba(255,255,255,.95) 0 9px,transparent 9px 20px)}
.pan p{margin-top:12px;max-width:44ch;font-size:19px}
.lav{background:var(--ch)}
.gal{columns:3;column-gap:clamp(14px,2vw,30px);margin-top:clamp(40px,5vw,80px)}.gal figure{margin:0 0 clamp(28px,3vw,46px);break-inside:avoid}.gal .t{overflow:hidden}.gal img{width:100%}.gal figcaption{margin-top:12px;font-weight:500;font-size:20px;letter-spacing:-.02em}
.come{background:var(--ve);color:#fff;--focus:#fff}.come .vid{aspect-ratio:21/9}.come ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:34px;margin-top:clamp(40px,5vw,80px)}.come ol p{margin-top:10px;max-width:30ch}
.pisc{position:relative}.pisc img{width:100%;height:min(94svh,900px);object-fit:cover}.pisc h2{position:absolute;left:var(--gut);bottom:clamp(30px,5vw,80px);color:#fff;max-width:9em;z-index:1}.pisc::after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(4,26,22,.66),rgba(4,26,22,0) 60%)}
.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--ac)}.cont input,.cont textarea{background:#fff;border:0}
.cont .big{display:block;font-size:clamp(38px,5vw,84px);font-weight:500;letter-spacing:-.055em;text-decoration:none;margin:26px 0;line-height:1}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero h1{font-size:min(15.6vw,11vh);top:92px;line-height:.92}.vetri{width:100%;display:none;overflow-x:auto}.vetri button{flex:1;padding:0 8px;font-size:15px;min-height:52px}.banco .info{max-width:none;width:100%;padding:16px 18px;order:2}.bis .corpo{grid-template-columns:minmax(0,1fr)}.gal{columns:2}.come ol{grid-template-columns:repeat(2,minmax(0,1fr))}.come .vid{aspect-ratio:16/9}}
@media (max-width:560px){.gal{columns:1}.come ol{grid-template-columns:minmax(0,1fr);gap:26px}.sez{padding:0 6%}}
"""
def stra(x):
    return ''.join(f'<i class="{c}"><span>{n}</span></i>' for n, c in (y.split('|') for y in x))
html = head(title='Vetrotecnica Valpesana, vetrate, parapetti e box doccia su misura', desc='Vetrate isolanti, parapetti, scale, pensiline, porte scorrevoli e box doccia su misura. Rilievo, produzione e posa in tutta Italia, da Tavarnelle Val di Pesa.',
 theme='#0b3a33', letter='V', fonts='family=Instrument+Sans:wght@400..700', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'], preload='<link rel="preload" as="image" href="img/terrazza.webp">\n',
 ld={'@type': 'LocalBusiness', 'name': 'Vetrotecnica Valpesana Srl', 'telephone': '+39 055 8071649', 'email': 'info@vetrotecnicavalpesana.it', 'vatID': 'IT04732020484', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via del Ghirlandaio 8', 'postalCode': '50028', 'addressLocality': 'Tavarnelle Val di Pesa', 'addressRegion': 'FI', 'addressCountry': 'IT'}})
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#quale','Quale vetro'),('#lavori','Lavori'),('#come','Come lavoriamo')],'Chiedete un preventivo','055 8071649','Vetrotecnica Valpesana')}
<main id="main" tabindex="-1">
<section class="hero" data-vetro><img src="img/terrazza.webp" width="2000" height="1500" alt="Terrazza con piscina e parapetto in vetro, davanti alle colline toscane" fetchpriority="high"><canvas aria-hidden="true"></canvas>
<h1><span>Il vetro giusto </span><span>tra dentro </span><span>e fuori</span></h1>
<div class="banco"><div class="info"><p data-testo role="status">Vetrate, parapetti, porte e box doccia su misura, da Tavarnelle Val di Pesa a tutta Italia.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div>
<div class="vetri" role="group" aria-label="Tipo di vetro"><button type="button" data-v="0" aria-pressed="true">Trasparente</button><button type="button" data-v="1" aria-pressed="false">Satinato</button><button type="button" data-v="2" aria-pressed="false">Solare</button><button type="button" data-v="3" aria-pressed="false">Sicurezza</button></div></div>
</section>
<section class="bis pad" id="quale"><div class="wrap" data-picker="click" data-start="freddo"><h2 data-split>Partiamo da quello che vi dà fastidio</h2><div class="corpo"><div class="el">{''.join(f'<button type="button" data-pick="{k}">{q}</button>' for k, q, *_ in BIS)}</div><div class="pan">{''.join(f'<div data-panel="{k}"><div class="sez" aria-hidden="true">{stra(x)}</div><h3>{n}</h3><p>{t}</p></div>' for k, q, n, t, x in BIS)}</div></div></div></section>
<section class="pisc">{img('piscina.webp',1200,874,'Una piscina con la parete in vetro, vista dal prato')}<h2>Anche la parete di una piscina</h2></section>
<section class="lav pad" id="lavori"><div class="wrap"><h2 data-split>Vetri che abbiamo montato</h2><div class="gal">{''.join(f'<figure><div class="t">{img(n+".webp",w,hh,a)}</div><figcaption>{c}</figcaption></figure>' for n, w, hh, a, c in LAV)}</div></div></section>
<section class="come pad" id="come"><div class="wrap"><h2 data-split>Dal metro alla posa</h2><ol><li><h3>Misuriamo</h3><p>Veniamo sul posto e vi consigliamo il vetro in base all’uso e ai carichi.</p></li><li><h3>Assembliamo</h3><p>Linee per vetrate isolanti con sigillatura robotizzata e immissione di gas argon.</p></li><li><h3>Trasportiamo</h3><p>Con i nostri mezzi, in tutta Italia. Uno ha la gru.</p></li><li><h3>Montiamo</h3><p>I nostri montatori posano lastre di qualsiasi dimensione trasportabile.</p></li></ol></div><div style="margin-top:clamp(40px,6vw,100px);margin-bottom:calc(-1*clamp(80px,10vw,150px))">{video('video/2007.mp4','img/v-2007.jpg')}</div></section>
<section class="faq pad"><div class="wrap two"><h2>Prima del preventivo</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Raccontateci dove va il vetro</h2><a class="big" href="tel:+390558071649">055 8071649</a><address>Via del Ghirlandaio 8<br>50028 Tavarnelle Val di Pesa (FI)<br><a href="mailto:info@vetrotecnicavalpesana.it">info@vetrotecnicavalpesana.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Vetrotecnica+Valpesana+Tavarnelle+Val+di+Pesa" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('info@vetrotecnicavalpesana.it','Richiesta preventivo dal sito','Che cosa vi serve? Misure indicative e luogo','Prepara l’email')}</div></section>
</main><footer><div class="wrap"><span>Vetrotecnica Valpesana Srl, P.IVA 04732020484</span><span>Vetro AGC, lavorato a Tavarnelle.</span></div></footer></body></html>"""
write(S + '/index.html', html)
