from base import *
import json
from PIL import Image

ARIA = [
 dict(nome='Trucioli di legno', img='prod3', prod='Filtri a maniche', testo='Per falegnamerie: i trucioli si raccolgono nei sacchi, pronti da svuotare.', forma='ricciolo', col=['#FFFFFF', '#FFE3B8', '#FFD08A'], r=[2.5, 9], v=1, tu=1.2, su=0, al=1),
 dict(nome='Fumi di saldatura', img='prod6', prod='Filtri per saldatura', testo='Aspirano il fumo vicino al punto di saldatura, prima che arrivi al viso di chi lavora.', forma='fumo', col=['#FFFFFF', '#F6DCEA'], r=[5, 34], v=.7, tu=2.2, su=2.6, al=.11),
 dict(nome='Scintille e polveri di metallo', img='prod7', prod='Banchi aspiranti', testo='Per pulitura e sbavatura: il piano di lavoro aspira mentre lavorate.', forma='scia', col=['#FFFFFF', '#FFE08A', '#FFB74A'], r=[.8, 2.8], v=1.9, tu=1.4, su=-1, al=1),
 dict(nome='Vernice', img='prod4', prod='Cabine di verniciatura', testo='La nebbia di vernice si ferma nella parete filtrante della cabina.', forma='fumo', col=['#FFFFFF', '#8FD0FF', '#FFE08A'], r=[.8, 3.4], v=1.1, tu=1.6, su=0, al=.85),
 dict(nome='Polveri di pelle', img='prod5', prod='Filtri a cartucce', testo='Per la pelletteria: le cartucce fermano la polvere fine e hanno la pulizia meccanica.', forma='scaglia', col=['#FFFFFF', '#FFC7DD', '#E7B08C'], r=[1.2, 5], v=.95, tu=1.6, su=0, al=1),
 dict(nome='Taglio laser e plasma', img='prod1', prod='Filtri autopulenti ad aria compressa', testo='Lavorano in continuo: un getto d’aria pulisce il filtro senza fermare la macchina.', forma='scia', col=['#FFFFFF', '#BFE3FF'], r=[.6, 2], v=2.3, tu=2.2, su=1, al=.9),
]
PROD = [(1, 'Filtri autopulenti ad aria compressa'), (3, 'Filtri a maniche con scuotimento meccanico'), (5, 'Filtri a cartucce con pulizia meccanica'), (12, 'Filtri con ingresso dall’alto'), (10, 'Filtri a maniche con motore e interruttore'), (11, 'Filtri con sacchi filtranti'), (4, 'Cabine di verniciatura'), (7, 'Banchi aspiranti'), (6, 'Prodotti per saldatura'), (8, 'Cicloni'), (9, 'Cappe e cuffie aspiranti'), (2, 'Tubi e componenti per impianti')]

CSS = OSSA + AGGIUNTE + """
:root{--font:'Albert Sans',system-ui,sans-serif;--ink:#171A3D;--bg:#fff;--focus:#171A3D;--gut:clamp(20px,4vw,64px);--max:1440px;--err:#B30F4D;--mag:#CF1B6E;--chiaro:#F3EFF5;--out:cubic-bezier(.23,1,.32,1)}
h1,h2,h3,.logo,.anno{font-family:'Anybody',sans-serif;letter-spacing:-.02em}
h1{font-size:clamp(50px,9vw,164px);font-weight:800;font-stretch:125%;line-height:.94;letter-spacing:-.045em}
h2{font-size:clamp(36px,5.6vw,96px);font-weight:800;font-stretch:115%;line-height:.94;letter-spacing:-.035em}
h3{font-size:clamp(21px,1.8vw,28px);font-weight:700}
.btn{background:var(--ink);color:#fff;border-radius:0}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--mag)}}
.nav{top:0;left:0;right:0;height:74px;padding:0 var(--gut);background:#fff}
.nav .btn{background:var(--mag)}@media (hover:hover) and (pointer:fine){.nav .btn:hover{background:var(--ink)}}
.logo{display:flex;align-items:center;gap:11px;font-weight:800;font-size:25px;font-stretch:125%;color:var(--mag)}
.logo svg{width:38px;height:38px}
#menu{background:#fff}#menu a{font-family:'Anybody';font-weight:800;font-stretch:115%}
.aria{position:relative;min-height:max(100svh,720px);background:var(--mag);color:#fff;overflow:hidden;padding:clamp(100px,14vh,140px) var(--gut) 34px;display:flex;flex-direction:column;justify-content:space-between;gap:30px;isolation:isolate}
.fondo{position:absolute;inset:74px 0 0;z-index:-2;mix-blend-mode:multiply}
.fondo img{width:100%;height:100%;object-fit:cover;object-position:100% 55%;filter:contrast(1.12) brightness(1.3)}
.aria::before{content:'';position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(207,27,110,.86),rgba(207,27,110,.35) 45%,rgba(207,27,110,0) 72%)}
.aria canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.aria h1{position:relative;pointer-events:none}
.aria h1 span{display:block}
.comandi{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:30px 60px;align-items:end}
.domanda{font-size:19px;margin-bottom:14px}
.scelte{display:flex;flex-wrap:wrap;gap:8px;max-width:760px}
.scelte button{min-height:48px;padding:0 20px;background:rgba(23,26,61,.62);color:#fff;font-weight:600;transition:background-color .16s,color .16s,transform .16s var(--out)}
.scelte button:active{transform:scale(.97)}
.scelte button[aria-pressed=true]{background:#fff;color:var(--mag)}
@media (hover:hover) and (pointer:fine){.scelte button:not([aria-pressed=true]):hover{background:#171A3D}}
.scheda{display:grid;grid-template-columns:132px minmax(0,1fr);width:min(470px,36vw);background:#fff;color:var(--ink)}
.scheda img{width:132px;height:100%;min-height:158px;object-fit:contain;padding:8px;mix-blend-mode:multiply}
.scheda div{padding:16px 20px 16px 6px}.scheda b{display:block;font-family:'Anybody';font-weight:800;font-size:20px;line-height:1.1}
.scheda p{font-size:15.5px;line-height:1.42;margin:7px 0 6px}.scheda a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--mag);text-underline-offset:4px}
.testo{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}
.testo .g{font-family:'Anybody';font-weight:700;font-size:clamp(28px,3.7vw,60px);line-height:1.06;letter-spacing:-.03em}
.impianto{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);background:var(--ink);color:#fff}
.impianto .f{position:relative;aspect-ratio:1207/904;overflow:hidden}.impianto .f img{width:100%;height:100%;object-fit:cover}
.impianto svg.flusso{position:absolute;inset:0;width:100%;height:100%}
.flusso path{fill:none;stroke:#fff;stroke-width:9;stroke-linecap:round;stroke-dasharray:1 26;animation:corri 1.1s linear infinite}
.flusso .p2{stroke:#FF4F9E}
.f:not(.via) .flusso path{}
@keyframes corri{to{stroke-dashoffset:-27}}
.impianto [data-punto]{position:absolute;width:48px;height:48px;margin:-24px 0 0 -24px;display:grid;place-items:center}
.impianto [data-punto]::before{content:'';width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 0 0 5px rgba(23,26,61,.65);transition:transform .25s var(--out),background-color .2s}
.impianto [data-punto].on::before{transform:scale(1.6);background:#FF4F9E}
.impianto .t{padding:clamp(30px,4vw,70px);display:flex;flex-direction:column;justify-content:center}
.impianto h2{font-size:clamp(32px,3.6vw,60px)}
.impianto ol{margin-top:34px;display:grid;gap:4px}
.impianto li button{display:block;width:100%;text-align:left;padding:14px 20px;transition:background-color .2s}
.impianto li button b{display:block;font-family:'Anybody';font-weight:700;font-size:22px}
.impianto li button span{color:#CFD2EA}
.impianto li button[aria-pressed=true]{background:var(--mag)}.impianto li button[aria-pressed=true] span{color:#fff}
.settori{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:16px;margin-top:70px}
.settori figure{position:relative;color:#fff;overflow:hidden;background:#111}
.settori .vid{aspect-ratio:auto;height:100%}
.settori figcaption{position:absolute;inset:auto 0 0;padding:90px 26px 22px;background:linear-gradient(transparent,rgba(0,0,0,.75));pointer-events:none}
.settori figcaption p{max-width:34ch}
.settori figure:nth-child(1){grid-column:1/8;height:clamp(340px,40vw,600px)}.settori figure:nth-child(2){grid-column:8/13}.settori figure:nth-child(3){grid-column:1/6;height:clamp(320px,34vw,500px)}.settori figure:nth-child(4){grid-column:6/13}
.altri{margin-top:34px;font-size:19px;max-width:60ch}
.catalogo{background:var(--chiaro)}
.catalogo ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:44px 18px;margin-top:70px}
.catalogo li a{display:block;text-decoration:none}
.catalogo li span{display:block;background:#fff;aspect-ratio:4/4.4;overflow:hidden}
.catalogo li img{width:100%;height:100%;object-fit:contain;padding:9%;transition:transform .5s var(--out)}
@media (hover:hover) and (pointer:fine){.catalogo li a:hover img{transform:scale(1.07)}.catalogo li a:hover h3{color:var(--mag)}}
.catalogo h3{font-size:19px;font-weight:700;margin-top:14px;line-height:1.18}
.officina{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px;align-items:end}
.officina h2{grid-column:1/8}.officina>p{grid-column:9/13}
.officina figure{overflow:hidden}.officina img{width:100%;height:100%;object-fit:cover}
.officina figure:nth-of-type(1){grid-column:1/9;margin-top:44px;aspect-ratio:3/2}.officina figure:nth-of-type(2){grid-column:9/13;aspect-ratio:3/4}.officina figure:nth-of-type(3){grid-column:1/5;aspect-ratio:3/4}.officina figure:nth-of-type(4){grid-column:5/13;aspect-ratio:16/10.6}
.storia{background:var(--mag);color:#fff;overflow:hidden}
.nastro{display:grid;gap:70px;padding:90px var(--gut)}
.corre .nastro{display:flex;align-items:center;gap:clamp(60px,8vw,150px);height:100vh;width:max-content;padding:74px var(--gut) 0;will-change:transform}
.tappa{display:grid;gap:26px}
.corre .tappa{grid-template-columns:auto 34ch;align-items:end}
.corre .tappa.t0{grid-template-columns:auto;width:min(46vw,760px)}
.tappa img{width:auto;max-width:100%;height:auto}
.corre .tappa img{height:min(58vh,560px);max-width:none}
.anno{display:block;font-weight:900;font-stretch:75%;font-size:clamp(96px,13vw,230px);line-height:.78;letter-spacing:-.05em;margin-bottom:26px}
.tappa p{font-size:19px}
.contatti address{margin-top:26px;font-size:18px}
input:not([type=range]),textarea,select{border:2px solid #171A3D;background:#fff}
label{font-weight:600}
footer{padding:30px 0;background:var(--ink);color:#D6D8EE;font-size:15.5px}
@media (max-width:960px){
.nav{height:66px}
.fondo{inset:66px 0 0}.fondo img{object-position:100% 50%}
.aria{padding-top:92px;padding-bottom:22px}
.aria::before{background:linear-gradient(rgba(207,27,110,.88) 12%,rgba(207,27,110,.1) 45%,rgba(207,27,110,.6))}
.aria h1{font-size:15.4vw}
.comandi{grid-template-columns:minmax(0,1fr);gap:16px}.scheda{width:100%;grid-template-columns:108px minmax(0,1fr)}.scheda img{width:108px}
.scelte{flex-wrap:nowrap;overflow-x:auto;margin-inline:calc(-1*var(--gut));padding-inline:var(--gut);scrollbar-width:none}.scelte button{flex:none}.domanda{margin-bottom:10px}
.testo,.impianto{grid-template-columns:minmax(0,1fr)}
.settori figure:nth-child(n){grid-column:1/-1;height:76vw}
.catalogo ul{grid-template-columns:repeat(2,minmax(0,1fr));gap:30px 12px}.catalogo h3{font-size:17px}
.officina h2,.officina>p{grid-column:1/-1}
.officina figure:nth-of-type(1),.officina figure:nth-of-type(4){grid-column:1/-1;margin-top:20px}.officina figure:nth-of-type(2),.officina figure:nth-of-type(3){grid-column:span 6;margin:0}
}
"""
LOGO = '<svg viewBox="0 0 38 38" aria-hidden="true"><path d="M2 2h34v34H2z" fill="none" stroke="#171A3D" stroke-width="4"/><path d="M12 32V10h9a6.500 6.500 0 0 1 0 13h-9" fill="none" stroke="#CF1B6E" stroke-width="5"/></svg>Pettini'
def ph(k, alt, c='', lazy=True):
    w, hh = Image.open(f'{ROOT}/pettini/img/{k}.webp').size
    return f'<img src="img/{k}.webp" width="{w}" height="{hh}" alt="{alt}"{" loading=lazy" if lazy else " fetchpriority=high"}{c}>'
def vid(v, t, p): return f'<figure>{video(f"video/{v}.mp4", f"video/{v}.jpg")}<figcaption><h3>{t}</h3><p>{p}</p></figcaption></figure>'
sc = ''.join(f'<button type="button" data-aria aria-pressed="false">{a["nome"]}</button>' for a in ARIA)
cat = ''.join(f'<li><a href="#contatti" data-oggetto="Vorrei informazioni su: {n}. "><span>{ph(f"prod{i}", n)}</span><h3>{n}</h3></a></li>' for i, n in PROD)
TR = [('ciclone', 62.8, 45, 'Ciclone', 'L’aria gira veloce e le particelle pesanti cadono verso il basso.'), ('filtro', 27, 31, 'Filtro', 'Trattiene la polvere fine. Sotto si raccoglie il materiale.'), ('ventola', 44, 80, 'Ventilatore', 'È il motore dell’impianto: tira l’aria lungo tutto il percorso.'), ('camino', 43.6, 17, 'Camino', 'Esce l’aria filtrata.')]
voci = ''.join(f'<li><button type="button" data-tratto="{k}" aria-pressed="false"><b>{n}</b><span>{t}</span></button></li>' for k, _, _, n, t in TR)
punti = ''.join(f'<button type="button" data-punto="{k}" style="left:{x}%;top:{y}%" aria-label="{n}"></button>' for k, x, y, n, _ in TR)
def tappa(a, k, alt, t): return f'<div class="tappa">{ph(k, alt)}<div><span class="anno">{a}</span><p>{t}</p></div></div>'
items = [('#impianto', 'Come funziona'), ('#settori', 'Settori'), ('#prodotti', 'Prodotti'), ('#storia', 'Dal 1907')]

html = head(title='Pettini, impianti di aspirazione e filtrazione dell’aria | Firenze', desc='Progettiamo, costruiamo e installiamo impianti di aspirazione e filtrazione per officine, falegnamerie, pelletterie e carpenterie. Dal 1907, oggi nel Chianti.', theme='#CF1B6E', letter='P',
 fonts='family=Anybody:wdth,wght@75..125,700..900&family=Albert+Sans:wght@400;600', css=CSS, js=('sito.js',),
 ld={'@type': 'Organization', 'name': 'Pettini Franco E.S. Srl', 'foundingDate': '1907', 'telephone': '+39 055 8070052', 'email': 'info@pettini.it', 'vatID': 'IT05416050481', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Leonardo da Vinci 118/4/5, loc. Sambuca', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav(items, 'Chiedi un sopralluogo', '055 8070052', LOGO)}
<main id="main">
<section class="aria"><div class="fondo">{ph('curve', '', lazy=False)}</div><canvas aria-hidden="true"></canvas>
<h1><span>Aria pulita</span><span>in officina</span></h1>
<div class="comandi"><div><p class="domanda">Che cosa c’è nella vostra aria?</p><div class="scelte" role="group" aria-label="Che cosa dovete aspirare">{sc}</div></div>
<div class="scheda" data-scheda aria-live="polite"><img src="img/prod3.webp" width="399" height="450" alt=""><div><b>Filtri a maniche</b><p></p><a href="#contatti">Chiedi un consiglio</a></div></div></div></section>
<section class="pad"><div class="wrap testo"><p class="g" data-bright>Progettiamo, costruiamo e installiamo impianti che aspirano polveri, trucioli e fumi, e restituiscono aria filtrata.</p><p>Partiamo da un sopralluogo: misuriamo le macchine, disegniamo le tubazioni e costruiamo i pezzi nella nostra officina. Vendiamo in tutto il mondo, direttamente e con rivenditori.</p></div></section>
<section class="impianto" id="impianto" data-impianto><div class="f">{ph('impianto', 'Impianto di aspirazione costruito da Pettini, con filtro, ciclone e tubazioni')}<svg class="flusso" viewBox="0 0 1207 904" aria-hidden="true"><path d="M765 520Q700 450 760 400T765 330L690 215Q655 100 630 130L626 200Q625 250 540 262L440 300 250 270"/><path class="p2" d="M250 330Q420 380 545 330L556 480 540 660 532 720 528 640 530 300 528 110"/></svg>{punti}</div>
<div class="t"><h2 data-split>La strada della polvere</h2><ol>{voci}</ol></div></section>
<section class="pad" id="settori"><div class="wrap"><h2 data-split>Ogni mestiere sporca l’aria a modo suo</h2>
<div class="settori">{vid('legno', 'Falegnameria', 'Trucioli e segatura, aspirati macchina per macchina.')}{vid('scintille', 'Pulitura e sbavatura', 'Polveri metalliche e scintille.')}{vid('fumo', 'Saldatura', 'Fumi catturati vicino alla torcia.')}{vid('metallo', 'Officina meccanica', 'Nebbie e trucioli delle macchine utensili.')}</div>
<p class="altri">Lavoriamo anche per pelletterie, carpenterie e reparti di taglio laser e plasma.</p></div></section>
<section class="catalogo pad" id="prodotti"><div class="wrap"><h2 data-split>Quello che costruiamo</h2><ul>{cat}</ul></div></section>
<section class="pad"><div class="wrap officina"><h2 data-split>La lamiera la pieghiamo noi</h2><p>Macchine a controllo numerico per tagliare e calandrare, e mani esperte per saldare e finire.</p>
<figure>{ph('saldatore', 'Saldatura di un componente in officina')}</figure><figure>{ph('operaio', 'Artigiano accanto a un grande raccordo')}</figure><figure>{ph('pile', 'Raccordi impilati')}</figure><figure>{ph('cappe', 'Cappe aspiranti collegate al collettore')}</figure></div></section>
<section class="storia" id="storia"><div class="nastro"><div class="tappa t0"><h2>Tre generazioni di lamiera</h2></div>
{tappa('1907', 'bottega', 'La bottega di Leoniero Pettini a Firenze', 'Leoniero Pettini apre a Firenze una bottega di lamiere per la casa. Poi il figlio Franco passa a tubazioni, serbatoi, cabine e filtri.')}
{tappa('1967', 'officina', 'Interno dell’officina', 'Nuova sede a Firenze. L’azienda entra nel trattamento dell’aria.')}
{tappa('1996', 'sede', 'La sede di Sambuca', 'Ci trasferiamo nel Chianti, a Sambuca Val di Pesa, dove siamo ancora.')}
{tappa('Oggi', 'cappelli', 'Due persone del gruppo indossano grandi cappelli da camino in lamiera', 'Alla guida c’è Serena Pettini, con una squadra che si diverte ancora a lavorare la lamiera.')}</div></section>
<section class="contatti pad" id="contatti"><div class="wrap two"><div><h2 data-split>Veniamo a vedere</h2><address>Pettini Franco E.S. Srl<br>Via Leonardo da Vinci 118/4/5, località Sambuca<br>50028 Barberino Tavarnelle (FI)<br><a href="tel:+390558070052">055 8070052</a><br><a href="mailto:info@pettini.it">info@pettini.it</a><br>Ufficio tecnico: Francesco Matteini, <a href="tel:+393356490375">335 6490375</a><br><a href="https://www.google.com/maps/search/?api=1&query=Pettini+Franco+Via+Leonardo+da+Vinci+Sambuca+Val+di+Pesa" target="_blank" rel="noopener">Come arrivare</a></address></div>
{form('info@pettini.it', 'Richiesta sopralluogo dal sito', 'Che lavorazioni fate e quante macchine avete', 'Chiedi il sopralluogo')}</div></section>
</main>
<footer><div class="wrap"><span>Pettini Franco E.S. Srl, P. IVA 05416050481</span><span>Preventivi: pettini@pettini.it</span></div></footer>
<script>window.ARIA={json.dumps(ARIA, ensure_ascii=False)}</script>
</body></html>"""
write('pettini/index.html', html)
