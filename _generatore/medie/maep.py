"""Maep: l'utensile si disegna direttamente nella pagina, tirando i punti del profilo. Tutti gli utensili in foto sono suoi."""
from comune import *

S = 'maep'
from PIL import Image
U = [(1,'Punta testa piatta','p'),(6,'Punta a gradino','p'),(9,'Fresa sferica','f'),(7,'Fresa a sgrossare','f'),(20,'Utensile per boccole','v'),(5,'Fresa a T','f'),(15,'Fresa raggiata','f'),(47,'Fresa a coda di rondine','f'),(2,'Punta sede valvola','p'),(11,'Fresa per finitura','f'),(18,'Utensile sagomato','v'),(43,'Fresa per smussi tiro/spinta','f'),(49,'Punta per lamature','p'),(3,'Fresa per contornatura','f'),(13,'Fresa a T per ottone','f'),(8,'Utensile per boccole','v'),(30,'Fresa da stampi','f'),(48,'Punta sede valvola','p'),(14,'Utensile per gole trafile','v'),(22,'Fresa doppio smusso','f'),(12,'Alesatore lappatore','v'),(26,'Fresa 3T lappata','f'),(17,'Bulino per incisioni','v'),(28,'Fresa monotagliente','f'),(4,'Fresa per contornatura','f'),(16,'Fresa sede o-ring','f'),(31,'Fresa per ottone lappata','f'),(45,'Utensile per calzature','v'),(40,'Distruggi maschi','v'),(50,'Utensile per boccole','v'),(34,'Fresa per ottone lappata','f'),(38,'Fresa per ottone lappata','f'),(19,'Bulino per incisioni','v')]
FAQ = [
 ('Che cosa vi serve per un preventivo?', 'Il disegno dell’utensile, anche in formato DXF, oppure il disegno del pezzo che dovete lavorare. Potete mandarlo a preventivi@maepsrl.it.'),
 ('In quali materiali costruite gli utensili?', 'In metallo duro (HM) e in acciaio rapido (HSS).'),
 ('Riaffilate anche utensili comprati altrove?', 'Sì. Ripristiniamo, rigeneriamo e modifichiamo utensili usurati, sia standard sia speciali: frese, punte, maschi e tutto quello che riguarda il settore meccanico.'),
 ('Posso vedere l’utensile prima che venga costruito?', 'Prima di costruirlo lo generiamo e lo proviamo in una simulazione 3D della macchina, partendo dal disegno.'),
]
CSS = """
:root{--font:'Host Grotesk',Arial,sans-serif;--bg:#fff;--ink:#1c0d05;--ar:#ff6a1f;--sc:#e8edf0;--focus:#1c0d05;--err:#a30d0d;--gut:clamp(20px,4vw,64px);--max:1500px}
""" + OSSA + """
h1,h2,h3{font-weight:600;letter-spacing:-.045em}
h2{font-size:clamp(40px,6.4vw,108px);line-height:.95}h3{font-size:clamp(22px,1.8vw,28px);letter-spacing:-.025em;line-height:1.15}
.btn{background:var(--ink);color:#fff;border-radius:99px}.btn.b{background:#fff;color:var(--ink)}
.nav{inset:0 0 auto;padding:16px var(--gut);transition:background-color .25s}.nav.su{background:rgba(255,255,255,.985)}
.logo{font-weight:800;font-size:30px;letter-spacing:-.07em}.nav nav a{font-weight:500}
#menu{background:var(--ar)}#menu a{font-weight:600;letter-spacing:-.04em}
.hero{position:relative;height:100svh;min-height:680px;background:var(--ar);overflow:hidden}
.hero canvas{position:absolute;inset:0;width:100%;height:100%}
.hero h1{position:absolute;left:var(--gut);top:clamp(92px,13vh,140px);font-size:min(9.6vw,17.5vh);line-height:.86;letter-spacing:-.065em}
.hero h1 span{display:block}
.fermo{position:absolute;right:23vw;bottom:calc(46% - 23vw);height:46vw;transform:rotate(-90deg);transform-origin:center;display:none}
html:not(.js) .fermo,.senza .fermo{display:block}
.pt{position:absolute;left:0;top:0;width:56px;height:56px;margin:-28px 0 0 -28px;padding:0;touch-action:none;cursor:grab;display:none;place-items:center;border-radius:50%}
.vivo .pt{display:grid}.pt:active{cursor:grabbing}
.pt i{width:24px;height:24px;border-radius:50%;background:#fff;border:6px solid var(--ink);transition:transform .16s cubic-bezier(.2,.8,.2,1)}.pt:hover i,.pt:active i{transform:scale(1.25)}
.pt b{position:absolute;bottom:52px;left:50%;transform:translateX(-50%);font-size:17px;font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums}
.banco{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(20px,3vw,40px);display:flex;gap:16px 34px;align-items:center;flex-wrap:wrap}
.banco p{max-width:34ch;font-size:19px;line-height:1.35;font-weight:500}.banco .btn{flex:none}
.colori{display:none;gap:8px;margin-left:auto;align-items:center}.vivo .colori{display:flex}
.colori button{width:44px;height:44px;border-radius:50%;border:3px solid transparent;padding:4px;display:grid}.colori button i{border-radius:50%;background:var(--c);width:100%;height:100%}.colori button[aria-pressed=true]{border-color:var(--ink)}
.colori span{font-weight:500;min-width:8.6em;text-align:right;margin-right:8px}
.rast .testa{display:flex;flex-wrap:wrap;gap:24px 60px;align-items:flex-end;justify-content:space-between}
.fil{display:flex;gap:8px;flex-wrap:wrap}.fil button{min-height:48px;padding:0 20px;border-radius:99px;background:var(--sc);font-weight:500}.fil button[aria-pressed=true]{background:var(--ink);color:#fff}
.fila{display:flex;gap:clamp(34px,4.4vw,76px);align-items:flex-end;overflow-x:auto;padding:60px var(--gut) 34px;scrollbar-width:thin;scrollbar-color:var(--ink) transparent;cursor:grab}
.fila.tira{cursor:grabbing;user-select:none}
.fila figure{margin:0;flex:none;text-align:center;display:grid;justify-items:center;gap:22px}
.fila img{height:clamp(340px,58vh,600px);width:auto;pointer-events:none;transition:transform .28s cubic-bezier(.2,.8,.2,1)}
@media (hover:hover) and (pointer:fine){.fila figure:hover img{transform:translateY(-16px)}}
.fila figcaption{font-weight:500;font-size:17px;line-height:1.25;max-width:8.5em;min-height:2.6em}
.affi{background:var(--ink);color:#fff;--focus:#fff}
.affi .vid{aspect-ratio:21/9;border-radius:0}.affi .two{margin-top:clamp(36px,5vw,80px)}.affi li{font-size:clamp(24px,2.6vw,40px);font-weight:500;letter-spacing:-.03em;padding:12px 0;line-height:1.2}
.affi .two p{font-size:20px;max-width:42ch}
.riv .cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(40px,5vw,80px)}
.riv .cols div{height:clamp(420px,72vh,760px);position:relative;overflow:hidden;background:var(--c)}
.riv .cols img{position:absolute;top:110px;left:50%;height:150%;width:auto;max-width:none;transform:translateX(-50%)}
.riv .cols h3{position:absolute;left:24px;top:22px;z-index:1}
.riv p{max-width:46ch;font-size:20px;margin-top:24px}
.tec .due{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3vw,48px);margin-top:clamp(40px,5vw,80px)}.tec .due img{width:100%;aspect-ratio:16/9;object-fit:cover}.tec .due h3{margin:20px 0 8px}.tec .due p{max-width:50ch}
.striscia{overflow:hidden}.striscia img{width:100%;min-height:240px;object-fit:cover}
.chi .two{align-items:center}.chi p{font-size:20px;margin-top:22px;max-width:44ch}.chi img{width:100%}
.faq{background:var(--sc)}.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--ar)}.cont input,.cont textarea{background:#fff;border:0}.cont .btn{border-radius:99px}
.cont .big{display:block;font-size:clamp(36px,4.6vw,72px);font-weight:600;letter-spacing:-.05em;text-decoration:none;margin:26px 0;line-height:1}
.cont .err{color:var(--ink);font-weight:600}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero h1{font-size:min(17.5vw,12.4vh);top:96px}.riv .cols{grid-template-columns:repeat(2,minmax(0,1fr))}.riv .cols div{height:62vw;min-height:300px}.riv .cols img{top:80px}.affi .vid{aspect-ratio:4/3}}
@media (max-width:700px){.tec .due{grid-template-columns:minmax(0,1fr)}.banco p{font-size:17px}.colori{margin-left:0;width:100%}.colori span{order:2;text-align:left;margin-left:6px}.fila img{height:380px}.pt b{font-size:15px}}
"""
def fig(i, n, g):
    w, hh = Image.open(f'{ROOT}/{S}/img/u{i}.webp').size
    return f'<figure data-cat="{g}">{img(f"u{i}.webp", w, hh, n)}<figcaption>{n}</figcaption></figure>'
def tub(i, n, c):
    w, hh = Image.open(f'{ROOT}/{S}/img/u{i}.webp').size
    return f'<div style="--c:{c}"><h3>{n}</h3>{img(f"u{i}.webp", w, hh, "Utensile Maep, finitura " + n.lower())}</div>'
html = head(title='Maep, utensili speciali a disegno a Certaldo', desc='Progettazione e costruzione di utensili speciali in metallo duro e HSS, affilatura CNC, rivestimenti antiusura e marcatura laser. Maep, Certaldo (FI).',
 theme='#ff6a1f', letter='M', fonts='family=Host+Grotesk:wght@400..800', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'],
 ld={'@type': 'LocalBusiness', 'name': 'Maep Srl', 'telephone': '+39 0571 651219', 'email': 'info@maepsrl.it', 'foundingDate': '2010', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Liguria 27', 'postalCode': '50052', 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'addressCountry': 'IT'}})
P = ''.join(f'<button type="button" class="pt" role="slider" aria-orientation="vertical" aria-label="Diametro {n}" aria-valuemin="4" aria-valuemax="40"><i></i><b></b></button>' for n in ('in punta', 'del primo gradino', 'del secondo gradino', 'del tagliente'))
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#utensili','Utensili'),('#affilatura','Affilatura'),('#rivestimenti','Rivestimenti'),('#tecnologia','Tecnologia'),('#azienda','Azienda')],'Mandateci il disegno','0571 651219','Maep')}
<main id="main" tabindex="-1">
<section class="hero" data-utensile>
<canvas aria-hidden="true"></canvas><img class="fermo" src="img/u6.webp" alt="" width="68" height="466">
<h1><span>Disegnatelo.</span><span>Lo costruiamo.</span></h1>
{P}
<div class="banco"><a class="btn" href="#contatti" data-usa>Mandateci il disegno</a><p>Utensili speciali su misura, a Certaldo. Tirate i punti e date forma al vostro.</p>
<div class="colori" role="group" aria-label="Rivestimento"><span data-nome aria-live="polite"></span><button type="button" style="--c:#b9bfc5" data-c="0" aria-label="Senza rivestimento"><i></i></button><button type="button" style="--c:#e3b21c" data-c="1" aria-label="Rivestimento oro"><i></i></button><button type="button" style="--c:#7a3f38" data-c="2" aria-label="Rivestimento bruno"><i></i></button><button type="button" style="--c:#20242c" data-c="3" aria-label="Rivestimento nero"><i></i></button></div></div>
</section>
<section class="rast pad" id="utensili" data-filter-group style="padding-bottom:40px"><div class="wrap testa"><h2 data-split>Usciti dalla nostra officina</h2><div class="fil" role="group" aria-label="Tipo di utensile"><button type="button" data-filter="*" aria-pressed="true">Tutti</button><button type="button" data-filter="f">Frese</button><button type="button" data-filter="p">Punte</button><button type="button" data-filter="v">Utensili vari</button></div></div>
<div class="fila" data-fila tabindex="0" role="region" aria-label="Utensili costruiti da Maep">{''.join(fig(*u) for u in U)}</div></section>
<section class="affi pad" id="affilatura" style="padding-top:0">{video('video/2248.mp4','img/v-2248.jpg')}<div class="wrap"><div class="two even"><h2 data-split>Consumato non vuol dire finito</h2><div><p>Riportiamo l’utensile usurato alle sue caratteristiche originali, su macchine CNC. Lo rigeneriamo o lo modifichiamo, che sia standard o speciale.</p><ul style="margin-top:26px"><li>Frese</li><li>Punte</li><li>Maschi</li><li>Utensili speciali</li></ul></div></div></div></section>
<section class="riv pad" id="rivestimenti" style="padding-bottom:0"><div class="wrap"><h2 data-split>Il rivestimento giusto lo fa durare di più</h2><p>Con aziende specializzate nei trattamenti superficiali applichiamo rivestimenti PVD antiusura, su utensili nuovi e rigenerati. Il tipo si sceglie in base alla lavorazione.</p></div><div class="cols">{tub(48,'Senza rivestimento','#e8edf0')}{tub(1,'Oro','#fbe9ae')}{tub(6,'Bruno','#f0d5cc')}{tub(7,'Nero','#ccd2da')}</div></section>
<section class="tec pad" id="tecnologia"><div class="wrap"><h2 data-split>Prima lo proviamo in 3D, poi tagliamo il metallo</h2><div class="due"><div>{img('cnc.webp',1200,667,'Affilatrice CNC al lavoro, con la simulazione 3D dell’utensile sullo schermo')}<h3>Dal DXF alla simulazione</h3><p>La forma, anche complessa, parte dal vostro disegno in DXF. Prima di costruire l’utensile lo generiamo e lo proviamo sulla macchina virtuale.</p></div><div>{img('misura.webp',1200,667,'Banco di misura con il profilo dell’utensile ingrandito a schermo')}<h3>Misurato, non a occhio</h3><p>Controlliamo ogni utensile con strumenti di misura di ultima generazione, fino al collaudo.</p></div></div></div></section>
<div class="striscia">{img('officina.webp',2000,468,'Le macchine di misura e affilatura nell’officina Maep')}</div>
<section class="chi pad" id="azienda"><div class="wrap two even"><div><h2 data-split>A Certaldo dal 2010</h2><p>Maep nasce nel 2010 da soci che costruivano e affilavano utensili già da vent’anni. Oggi fornisce aziende importanti della meccanica di precisione.</p><p>Facciamo anche marcature laser per piccoli particolari.</p></div><div>{img('sede.webp',1274,689,'La sede di Maep a Certaldo')}</div></div></section>
<section class="faq pad"><div class="wrap two"><h2>Prima di scriverci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Mandateci il disegno</h2><a class="big" href="tel:+390571651219">0571 651219</a><address>Preventivi: <a href="mailto:preventivi@maepsrl.it">preventivi@maepsrl.it</a><br>Ufficio tecnico: <a href="mailto:ufficiotecnico@maepsrl.it">ufficiotecnico@maepsrl.it</a><br>Informazioni: <a href="mailto:info@maepsrl.it">info@maepsrl.it</a><br>Via Liguria 27, 50052 Certaldo (FI)<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Maep+Srl+Via+Liguria+27+Certaldo" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('preventivi@maepsrl.it','Richiesta utensile speciale','Che lavorazione dovete fare? Materiale, misure, quantità','Prepara l’email')}</div></section>
</main><footer><div class="wrap"><span>Maep Srl, Certaldo</span><span>Il disegno si allega all’email, prima di inviarla.</span></div></footer></body></html>"""
write(S + '/index.html', html)
