from base import *

CSS = OSSA + AGGIUNTE + """
:root{--font:'Mona Sans',system-ui,sans-serif;--ink:#14181C;--bg:#EDF0F2;--focus:#D7232B;--gut:clamp(20px,4vw,64px);--max:1440px;--err:#B3151D;--rosso:#D7232B;--out:cubic-bezier(.23,1,.32,1)}
h1,h2,h3,.logo{font-stretch:125%;letter-spacing:-.035em}
h1{font-size:clamp(42px,7vw,124px);font-weight:700;line-height:.94}
h2{font-size:clamp(34px,4.8vw,78px);font-weight:700;line-height:1}
h3{font-size:clamp(24px,2.3vw,36px);font-weight:700}
.btn{background:var(--rosso);color:#fff;border-radius:2px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#14181C}}
.nav{top:0;left:0;right:0;height:74px;padding:0 var(--gut);background:rgba(237,240,242,.96)}
.logo{display:flex;align-items:center;gap:12px;font-weight:700;font-size:17px;line-height:1.02;letter-spacing:-.02em}
.logo svg{width:40px;height:40px}
#menu{background:#EDF0F2}#menu a{font-stretch:125%;font-weight:700;letter-spacing:-.03em;font-size:30px}
.percorso{position:relative;background:#EDF0F2}
.quadro{position:sticky;top:0;height:100svh}
.quadro canvas{width:100%;height:100%;display:block}
.passi{position:relative;margin-top:-100svh;pointer-events:none}.passi .via>*,.passo>*{pointer-events:auto}
.passi .via,.passo{min-height:135svh;display:flex;flex-direction:column;justify-content:center;padding-inline:var(--gut)}
.passi .via{min-height:100svh;justify-content:space-between;padding-block:clamp(110px,16vh,170px) 44px}
.passi .via h1{max-width:9ch}
.passi .via div{max-width:36ch;font-size:19px}.passi .via .btn{margin-top:22px}
.passi ol{display:contents}
.passo{max-width:calc(min(38vw,560px) + var(--gut))}
.passo p{margin-top:18px;font-size:19px;max-width:40ch}
.fermo .quadro{display:none}.fermo .passi{margin-top:0}.fermo .passi .via,.fermo .passo{min-height:60vh}
.auto{background:var(--rosso);color:#fff}
.scala{margin-top:60px;display:grid;grid-template-columns:5500fr 3300fr;gap:clamp(20px,4vw,70px);align-items:end}
.scala svg{display:block;width:100%;height:auto;overflow:visible}
.scala .corpo{fill:#fff}.scala [data-pezzo] path{fill:#14181C;transition:fill .2s}.scala [data-pezzo].no path{fill:none;stroke:#14181C;stroke-width:6;vector-effect:non-scaling-stroke;stroke-dasharray:14 10}
.scala figcaption{margin-top:18px;font-size:18px}.scala figcaption b{display:block;font-size:clamp(20px,2vw,30px);font-stretch:125%;letter-spacing:-.02em}
.misura{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.1fr);gap:26px clamp(24px,4vw,70px);margin-top:60px;align-items:end}
.misura label{display:flex;justify-content:space-between;font-weight:600}
.misura input{width:100%;height:44px;accent-color:#14181C}
.misura p{font-size:clamp(21px,1.9vw,28px);font-weight:600;line-height:1.25;min-height:2.5em;display:flex;align-items:flex-end}
.programmi .due{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.75fr);gap:clamp(28px,4vw,72px);margin-top:64px;align-items:start}
.programmi .foto{position:sticky;top:100px;aspect-ratio:885/447;background:#fff;overflow:hidden}
.programmi [data-panel]{position:absolute;inset:0;margin:0;opacity:0;clip-path:inset(0 0 0 100%);transition:clip-path .5s var(--out),opacity 0s .5s}
.programmi [data-panel].on{opacity:1;clip-path:inset(0);transition:clip-path .5s var(--out);z-index:1}
.programmi [data-panel] img{width:100%;height:100%;object-fit:cover}
.programmi li button{display:flex;justify-content:space-between;align-items:baseline;gap:16px;width:100%;text-align:left;padding:9px 0;min-height:48px;font-stretch:112%;font-weight:600;font-size:clamp(20px,1.75vw,27px);letter-spacing:-.02em;color:#5B646C;transition:color .16s,transform .25s var(--out)}
.programmi li button span{font-stretch:100%;font-size:16px;font-weight:400;letter-spacing:0}
.programmi li button[aria-pressed=true]{color:var(--rosso);transform:translateX(12px)}
.programmi .altri{margin-top:44px;max-width:62ch}
.corsa{position:relative;height:100svh;min-height:560px;color:#fff;overflow:hidden;display:flex;align-items:flex-end;background:#111}
.corsa .vid::after{content:'';position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(0,0,0,.6))}
.corsa h2{position:relative;font-size:clamp(44px,9.4vw,168px);padding-bottom:44px;letter-spacing:-.05em}
.lavoro{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(40px,6vw,100px) 24px}
.lavoro .a{grid-column:1/6;align-self:center}.lavoro .b{grid-column:6/13}.lavoro .c{grid-column:1/6}.lavoro .d{grid-column:7/13;align-self:center}
.lavoro .c .vid{aspect-ratio:1}
.lavoro p{margin-top:18px;max-width:50ch}
.contatti{background:#14181C;color:#fff}
input:not([type=range]),textarea,select{border:0;border-bottom:2px solid #6D7780;background:#22282E;color:#fff}
.contatti{--err:#FF9AA0}
address{margin-top:28px;font-size:18px}
footer{padding:30px 0;background:#14181C;color:#C9D0D5;font-size:15.5px;border-top:1px solid #2D343B}
@media (max-width:960px){
.nav{height:66px}
.passo{justify-content:flex-end;padding-bottom:9svh;min-height:125svh}.passi .via{padding-block:92px 30px}
.passi .via h1{font-size:12.6vw}
.passo{max-width:none}
.scala,.misura,.programmi .due{grid-template-columns:minmax(0,1fr)}.scala figure:nth-child(2){width:60%}
.misura p{min-height:3.8em;align-items:flex-start}
.programmi .foto{top:66px;order:-1;z-index:3;margin-inline:calc(-1*var(--gut))}
.lavoro>*{grid-column:1/-1!important}
.corsa h2{font-size:14vw}
}
@media (max-width:1140px){.calmo .nav nav a:first-child{display:none}}
"""
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" fill="#D7232B"/><g fill="none" stroke="#fff" stroke-width="3.4"><path d="M8 20a7 7 0 1 1 14 0 7 7 0 1 1-14 0M26.500 12v16"/></g><path d="M31 12h3v16h-3z" fill="#fff" opacity=".55"/></svg><span>Officine<br>Italiana Compositi</span>'
def cil(L, D, n, dida):
    r = D / 2; c = D * .16
    return (f'<figure><svg viewBox="0 0 {L} {D}" role="img" aria-label="{dida}"><path class="corpo" d="M{c} 0H{L-c}C{L} 0 {L} {D} {L-c} {D}H{c}C0 {D} 0 0 {c} 0Z"/><path d="M{c*1.7} 0V{D}" stroke="#D7232B" stroke-width="26"/>'
            f'<g data-pezzo><path d="M-500 330C-420-120-60-500 180-470C400-440 480-120 500 180L430 500H-380Z"/></g></svg><figcaption><b>{n}</b>{dida}</figcaption></figure>')
PROG = [('peugeot', 'Peugeot Sport', 'Racing'), ('michelotto', 'Michelotto 458 GT2 e GT3', 'Racing'), ('signature', 'Signature', 'Racing'), ('avelon', 'Wolf, Campionato Prototipi', 'Racing'), ('lotus', 'Lotus Evora', 'Racing'), ('tz3', 'Alfa Romeo TZ3', 'Auto'), ('skoda', 'Skoda', 'Auto'), ('mv', 'MV Agusta', 'Moto'), ('tenere', 'Yamaha Super Ténéré', 'Moto'), ('battaglin', 'Battaglin', 'Ciclismo'), ('borella', 'Borella Design', 'Design')]
from PIL import Image
def ph(k, n):
    w, hh = Image.open(f'{ROOT}/italiana-compositi/img/{k}.webp').size
    return f'<img src="img/{k}.webp" width="{w}" height="{hh}" alt="{n}" loading="lazy">'
lista = ''.join(f'<li><button type="button" data-pick="{k}" aria-pressed="false">{n}<span>{s}</span></button></li>' for k, n, s in PROG)
foto = ''.join(f'<figure data-panel="{k}">{ph(k, n)}</figure>' for k, n, s in PROG)
items = [('#processo', 'Come nasce un pezzo'), ('#autoclavi', 'Autoclavi'), ('#programmi', 'Programmi'), ('#progetto', 'Progettazione')]

html = head(title='Officine Italiana Compositi, componenti in fibra di carbonio | Chianti', desc='Componenti in fibra di carbonio per racing, auto, moto, ciclismo, aerospazio e design. Clean room, taglio automatico e due autoclavi a Sambuca (Firenze).', theme='#D7232B', letter='O',
 fonts='family=Mona+Sans:wdth,wght@75..125,400..700', css=CSS, js=('../shared/js/tre.js', 'sito.js'),
 ld={'@type': 'Organization', 'name': 'Officine Italiana Compositi Srl', 'telephone': '+39 055 8071663', 'email': 'info@italianacompositi.it', 'vatID': 'IT05845860484', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Sangallo 45, loc. Sambuca', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav(items, 'Parliamo del pezzo', '055 8071663', LOGO)}
<main id="main">
<section class="percorso" id="processo"><div class="quadro" aria-hidden="true"><canvas></canvas></div>
<div class="passi">
<div class="via" data-passo><h1 data-intro>Dal tessuto al pezzo finito</h1><div><p>Costruiamo componenti in fibra di carbonio per chi corre, vola e progetta. Scorrete: questo telo sta per diventare un cofano.</p><a class="btn" href="#contatti">Parliamo del pezzo</a></div></div>
<ol>
<li class="passo" data-passo><h2>Taglio</h2><p>Il materiale esce dalla cella frigorifera direttamente sull’area di taglio. Una macchina automatica a nastro continuo taglia più strati insieme, in una clean room dedicata.</p></li>
<li class="passo" data-passo><h2>Laminazione</h2><p>Gli strati si sovrappongono con le fibre orientate secondo i carichi. Lavoriamo in una clean room di 250 m², costruita con specifiche aeronautiche.</p></li>
<li class="passo" data-passo><h2>Cura</h2><p>Calore e pressione compattano gli strati nella forma definitiva. Abbiamo due autoclavi e una pressa a piani caldi.</p></li>
<li class="passo" data-passo><h2>Finitura e controllo</h2><p>Rifiliamo e carteggiamo in cabina, poi ogni pezzo passa nell’area controllo qualità prima di partire.</p></li>
</ol></div></section>
<section class="auto pad" id="autoclavi"><div class="wrap"><h2 data-split>Il vostro pezzo ci entra?</h2>
<div class="misura"><div><label for="lung">Lunghezza <output data-l for="lung">2,4 m</output></label><input type="range" id="lung" min="300" max="6000" step="100" value="2400"></div><div><label for="larg">Diametro o larghezza <output data-h for="larg">1,0 m</output></label><input type="range" id="larg" min="200" max="2400" step="100" value="1000"></div><p data-esito aria-live="polite"></p></div>
<div class="scala">{cil(5500, 2100, 'Autoclave grande', 'Diametro 2.100 mm, lunghezza 5.500 mm')}{cil(3300, 1300, 'Autoclave piccola', 'Diametro 1.300 mm, lunghezza 3.300 mm')}</div></div></section>
<section class="programmi pad" id="programmi"><div class="wrap"><h2 data-split>Ci trovate in pista, su strada e in salotto</h2>
<div class="due" data-picker data-start="peugeot"><ul>{lista}</ul><div class="foto">{foto}</div></div>
<p class="altri">Abbiamo lavorato anche per Auto GP, Formula Academy, Formula Monza, Formula 3 Signatech, Audi R8 LM GT2, Alfa Romeo 8C, Suzuki Performance, Protek e, nell’aerospazio, Thales Alenia Space.</p></div></section>
<section class="corsa">{video('video/moto.mp4', 'video/moto.jpg', 1600, 900).replace('class="vid"', 'class="vid pieno"')}<div class="wrap"><h2 data-split>Meno peso, più strada</h2></div></section>
<section class="pad" id="progetto"><div class="wrap lavoro">
<div class="a"><h2 data-split>Partiamo anche solo da un’idea</h2><p>Con i nostri partner seguiamo disegno, analisi agli elementi finiti e lavorazioni CNC dei modelli e degli stampi. Voi parlate con un solo referente, dal file 3D alla consegna.</p></div><div class="b">{video('video/macchina.mp4', 'video/macchina.jpg')}</div>
<div class="c">{video('video/motore.mp4', 'video/motore.jpg')}</div><div class="d"><h3>Prototipi e piccole serie</h3><p>Vani motore, cofani, cupolini, scarichi, telai e arredi: pezzi unici o serie, con la stessa cura e gli stessi controlli.</p><h3 style="margin-top:44px">I nostri partner</h3><p>Carrozzeria Nuova GM, Delta Tech, Santa Barbara Meccanica.</p></div>
</div></section>
<section class="contatti pad" id="contatti"><div class="wrap two"><div><h2 data-split>Raccontateci il pezzo</h2><address>Officine Italiana Compositi Srl<br>Via Sangallo 45, località Sambuca<br>50028 Barberino Tavarnelle (FI)<br><a href="tel:+390558071663">055 8071663</a><br><a href="mailto:info@italianacompositi.it">info@italianacompositi.it</a><br><a href="https://www.google.com/maps/search/?api=1&query=Via+Sangallo+45+Sambuca+Val+di+Pesa" target="_blank" rel="noopener">Come arrivare</a></address></div>
{form('info@italianacompositi.it', 'Richiesta dal sito', 'Che pezzo è, che misure ha, quanti ne servono', 'Invia la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>Officine Italiana Compositi Srl, P. IVA 05845860484</span><span>Qualità: qualita@italianacompositi.it</span></div></footer>
</body></html>"""
write('italiana-compositi/index.html', html)
