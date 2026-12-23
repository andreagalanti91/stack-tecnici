from base import *
import json

RETI = [
 dict(nome='Pozzi artesiani', testo='Tubi e filtri in PVC blu, con certificato di atossicità.', tubo='#1566D8', riga='#1566D8', fondo='#BFE4F6', tinta='#1566D8', sup=[0, 0, 1, 0]),
 dict(nome='Fognature', testo='PVC liscio o strutturato, PEAD e cemento.', tubo='#C9571F', riga='#C9571F', fondo='#FFD8BD', tinta='#B4470F', sup=[0, 0, 0, 0]),
 dict(nome='Acque piovane', testo='Tubi strutturati, pozzetti, griglie e vasche di raccolta.', tubo='#7F8C97', riga='#7F8C97', fondo='#DCE7E9', tinta='#53616C', sup=[1, 0, 0, 0]),
 dict(nome='Acquedotti', testo='Polietilene ad alta densità e acciaio per acqua in pressione.', tubo='#24262D', riga='#2F8BFF', fondo='#C7DCFF', tinta='#1B57C2', sup=[0, 1, 0, 0]),
 dict(nome='Gasdotti', testo='Polietilene ad alta densità e acciaio per reti gas.', tubo='#24262D', riga='#FFC400', fondo='#FFE48A', tinta='#8A6500', sup=[0, 1, 0, 0]),
 dict(nome='Energia e telefonia', testo='Corrugati per la protezione dei cavi interrati.', tubo='#D8203A', riga='#D8203A', fondo='#FFD3D3', tinta='#B5142C', sup=[1, 0, 0, 0]),
]

CSS = OSSA + AGGIUNTE + """
:root{--font:'Figtree',system-ui,sans-serif;--ink:#22103A;--bg:#fff;--focus:#1566D8;--gut:clamp(20px,4vw,64px);--max:1360px;--err:#B5142C;--viola:#4B1A6E;--rete:#1566D8;--out:cubic-bezier(.23,1,.32,1)}
h1,h2,h3,.logo,.grande{font-family:'Unbounded',sans-serif;letter-spacing:-.035em}
h2{font-size:clamp(32px,4.6vw,68px);font-weight:600}
h3{font-size:clamp(22px,2vw,30px);font-weight:600}
.btn{border-radius:99px;background:var(--viola);color:#fff}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#22103A}}
.nav{top:16px;left:var(--gut);right:var(--gut);height:64px;padding:0 10px 0 22px;border-radius:99px;background:rgba(255,255,255,.86);backdrop-filter:blur(14px)}
.nav.aperta{backdrop-filter:none}
.logo{display:flex;align-items:center;gap:10px;font-weight:700;font-size:21px;color:var(--viola)}
.logo svg{width:32px;height:32px}
#menu{background:#fff}#menu a{font-family:'Unbounded';font-size:28px;letter-spacing:-.03em}
.apertura{position:relative;min-height:max(100svh,680px);background:#BFE4F6;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:112px var(--gut) 34px}
.apertura canvas{position:absolute;inset:0;width:100%;height:100%}
.apertura.fermo canvas{display:none}
.apertura h1{position:relative;pointer-events:none;font-size:clamp(46px,9.6vw,176px);font-weight:700;line-height:.95;letter-spacing:-.06em;flex:1;display:flex;flex-direction:column;justify-content:space-between}
.apertura h1 span{display:block}
.apertura h1 .dieci{position:absolute;opacity:0}
.fermo h1 .dieci{position:static;opacity:1}
.apertura h1 .giu{padding-bottom:18px}
.sotto{position:relative;display:flex;align-items:flex-end;justify-content:space-between;gap:40px}
.dice{max-width:30ch;min-height:4.8em}.dice b{display:block;font-size:20px}
.reti{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end}
.reti button{display:flex;align-items:center;gap:9px;min-height:44px;padding:0 17px 0 12px;border-radius:99px;background:rgba(255,255,255,.62);font-weight:600;font-size:15.5px;transition:background-color .18s,color .18s,transform .16s var(--out)}
.reti button:active{transform:scale(.97)}
.reti button i{width:18px;height:18px;border-radius:50%;border:5px solid var(--c);background:var(--r,#fff)}
.reti button[aria-pressed=true]{background:var(--ink);color:#fff}
.intro{padding-block:clamp(90px,12vw,180px)}
.intro .grande{font-size:clamp(28px,4.1vw,62px);font-weight:500;line-height:1.18;max-width:22ch}
.intro .wrap{display:grid;grid-template-columns:minmax(0,2.1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);align-items:end}
.scavo{height:min(78vh,760px);position:relative}
.scavo .vid{aspect-ratio:auto;height:100%}
.strada{height:34px;background:#3B3942;position:relative;overflow:hidden}
.strada::after{content:'';position:absolute;inset:14px 0;background:repeating-linear-gradient(90deg,#fff 0 70px,transparent 70px 130px);opacity:.85}
.terra{position:relative;color:#fff;background:linear-gradient(#4B1A6E,#38105A 34%,#25083F 70%,#12032A);overflow:clip;padding-bottom:110px}
.terra>.wrap{padding-top:clamp(80px,9vw,140px)}
.terra h2{max-width:15ch}
.terra .wrap>p{max-width:46ch;margin-top:22px;color:#E4D6F3}
.strato{margin-top:clamp(80px,9vw,140px)}
.riga{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:18px clamp(30px,6vw,100px);margin-top:30px;padding-right:clamp(70px,11vw,190px)}
.riga p{color:#E4D6F3;max-width:52ch}
.riga small{display:block;font-size:15px;margin-top:10px;color:#C6AEE0}
.tubo{position:relative;height:var(--h);margin-inline:-30vw}
.corpo{position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.42),rgba(255,255,255,.34) 17%,rgba(255,255,255,.08) 34%,rgba(0,0,0,0) 52%,rgba(0,0,0,.5) 94%,rgba(0,0,0,.36)),var(--c)}
.corpo.cor{background:linear-gradient(rgba(0,0,0,.45),rgba(255,255,255,.3) 17%,rgba(255,255,255,.05) 34%,rgba(0,0,0,0) 52%,rgba(0,0,0,.52) 94%),repeating-linear-gradient(90deg,rgba(0,0,0,.42) 0 3px,rgba(255,255,255,.2) 9px,rgba(0,0,0,.06) 17px,rgba(0,0,0,.42) 22px),var(--c)}
.corpo.rig::before{content:'';position:absolute;left:0;right:0;top:27%;height:7%;background:var(--r);box-shadow:0 calc(var(--h)*.36) 0 var(--r)}
.corpo b{position:absolute;top:-6%;bottom:-6%;width:calc(var(--h)*.62);left:var(--x);border-radius:4px;background:linear-gradient(rgba(0,0,0,.4),rgba(255,255,255,.42) 17%,rgba(255,255,255,.12) 34%,rgba(0,0,0,.02) 52%,rgba(0,0,0,.5) 94%),var(--c);box-shadow:0 0 22px rgba(0,0,0,.28)}
.finestra{position:absolute;top:13%;bottom:13%;left:calc(30vw + var(--gut) + var(--fx,0px));width:min(var(--fw,46vw),76vw);border-radius:99px;overflow:hidden;box-shadow:inset 0 0 0 5px rgba(0,0,0,.35)}
.finestra .vid{aspect-ratio:auto;height:100%}.finestra .vid>button{width:44px;height:44px;bottom:50%;transform:translateY(50%)}
.finestra::after{content:'';position:absolute;inset:0;border-radius:99px;box-shadow:inset 0 16px 34px rgba(0,0,0,.55),inset 0 -4px 14px rgba(255,255,255,.18);pointer-events:none}
.pozzo{overflow:hidden;position:absolute;z-index:2;top:0;bottom:0;right:clamp(16px,5vw,90px);width:clamp(34px,4.4vw,66px)}
.pozzo i{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.4),rgba(255,255,255,.5) 24%,rgba(255,255,255,.06) 48%,rgba(0,0,0,.45)),#1566D8}
.pozzo i::after{content:'';position:absolute;left:0;right:0;bottom:0;height:300px;background:repeating-linear-gradient(transparent 0 9px,rgba(3,10,40,.8) 9px 12px);-webkit-mask:repeating-linear-gradient(90deg,#000 0 26%,transparent 26% 37%)}
.falda{position:relative;color:#fff;min-height:96vh;display:flex;align-items:flex-end;background:#03104a;overflow:hidden}
.falda .vid::after{content:'';position:absolute;inset:0;background:linear-gradient(#12032A,rgba(3,12,70,.12) 30%,rgba(3,12,70,.62))}
.falda .vid>button{bottom:auto;top:24px}
.falda .wrap{position:relative;padding-block:200px 80px;display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:30px clamp(30px,6vw,100px);align-items:end}
.falda h2{font-size:clamp(36px,6vw,96px);letter-spacing:-.05em}
.falda p{font-size:19px;max-width:44ch}
.sopra .due{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(40px,6vw,90px) 24px;margin-top:70px}
.sopra article:nth-child(1){grid-column:1/8}.sopra article:nth-child(2){grid-column:9/13;align-self:end}.sopra article:nth-child(3){grid-column:1/6}.sopra article:nth-child(4){grid-column:7/13}
.sopra h3{margin:22px 0 10px}
.sopra svg.d{display:block;width:100%;height:auto;border-radius:26px}
.listini{background:var(--viola);color:#fff}
.listini ul{border-top:0;display:grid;gap:10px}
.listini a{display:flex;justify-content:space-between;align-items:center;gap:20px;min-height:76px;padding:12px 30px;border-radius:99px;background:rgba(255,255,255,.1);text-decoration:none;font-weight:600;font-size:19px;transition:background-color .18s,color .18s}
.listini a span{font-weight:400;font-size:16px;opacity:.85;white-space:nowrap}
@media (hover:hover) and (pointer:fine){.listini a:hover{background:#fff;color:var(--viola)}}
.contatti address{margin-top:26px;font-size:18px}
input:not([type=range]),textarea,select{border:1.5px solid #B9A9CB;border-radius:16px;background:#fff}
label{font-weight:600}
form .btn{margin-top:6px}
footer{padding:34px 0;background:#12032A;color:#E4D6F3;font-size:15.5px}
@media (max-width:960px){
.apertura{padding-top:104px;padding-bottom:22px}
.apertura h1{font-size:15.2vw}
.sotto{flex-direction:column;align-items:stretch;gap:14px}.reti{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;margin-inline:calc(-1*var(--gut));padding-inline:var(--gut);scrollbar-width:none}.reti button{flex:none}
.dice{min-height:0;height:5.2em}
.intro .wrap,.riga,.falda .wrap{grid-template-columns:minmax(0,1fr)}
.scavo{height:56vh}
.riga{padding-right:76px}
.tubo{height:calc(var(--h)*.72)}.finestra{--fw:66vw!important;--fx:0px!important}
.sopra article:nth-child(n){grid-column:1/-1}
.listini a{padding:12px 22px;min-height:68px;font-size:17px}
}
"""

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" fill="#4B1A6E"/><g stroke="#fff" stroke-width="2.4"><path d="M16 15L9 9M16 15l8-3M16 15l-3 9"/></g><g fill="#fff"><circle cx="16" cy="15" r="4.6"/><circle cx="9" cy="9" r="2.8"/><circle cx="24" cy="12" r="2.8"/><circle cx="13" cy="24" r="2.8"/></g></svg>GVM'

def tubo(h_, c, cl='', r='', giunti=(), fin=''):
    g = ''.join(f'<b style="--x:{x}%"></b>' for x in giunti)
    return f'<div class="tubo" style="--h:{h_}px;--c:{c}{";--r:" + r if r else ""}"><div class="corpo {cl}">{g}</div>{fin}</div>'

def fin(v, w, x=0):
    return f'<div class="finestra" style="--fw:{w}vw;--fx:{x}vw">{video(f"video/{v}.mp4", f"video/{v}.jpg")}</div>'

STRATI = [
 (tubo(74, '#D8203A', 'cor', giunti=(30, 71)), 'Energia e telefonia', 'Tubi corrugati per la protezione dei cavi elettrici, telefonici e della fibra, con i pozzetti e i chiusini che servono per arrivarci.', ''),
 (tubo(92, '#24262D', 'rig', '#FFC400', (38,)), 'Gas', 'Tubi in polietilene ad alta densità e in acciaio, con raccordi e pezzi speciali.', 'UNI EN 12201, UNI EN ISO 15494, ISO 4427'),
 (tubo(150, '#24262D', 'rig', '#2F8BFF', (76,), fin('acqua', 40)), 'Acquedotti', 'Condotte in pressione per l’acqua potabile e per l’irrigazione, in polietilene ad alta densità o in acciaio.', 'UNI EN 12201, UNI EN ISO 15494, ISO 4427'),
 (tubo(210, '#8795A1', 'cor', giunti=(27,), fin=fin('pioggia', 34, 34)), 'Acque piovane', 'Tubi lisci o strutturati, pozzetti in calcestruzzo, chiusini e griglie in ghisa, vasche per raccogliere l’acqua e riusarla.', 'UNI EN 13476'),
 (tubo(270, '#C9571F', giunti=(29, 74), fin=fin('scarico', 50, 6)), 'Fognature', 'Condotte lisce o strutturate in PVC, PEAD e cemento, dal condominio alla lottizzazione.', 'UNI EN 1401, UNI EN 13476, UNI 10972'),
]
strati = ''.join(f'<div class="strato">{t}<div class="wrap riga"><h3>{n}</h3><div><p>{p}</p>{f"<small>Norme di riferimento: {s}</small>" if s else ""}</div></div></div>' for t, n, p, s in STRATI)

# Disegni piatti dei prodotti fuori terra
VASCA = '<svg class="d" viewBox="0 0 760 420" role="img" aria-label="Vasca interrata a tre camere per il trattamento delle acque"><rect width="760" height="420" fill="#BFE4F6"/><rect y="118" width="760" height="302" fill="#4B1A6E"/><rect x="110" y="150" width="540" height="210" rx="22" fill="#fff"/><path d="M130 214H282V340H150a20 20 0 0 1-20-20z" fill="#8a7a55"/><path d="M298 224H462V340H298z" fill="#5AA6C9"/><path d="M478 234H630V320a20 20 0 0 1-20 20H478z" fill="#1566D8"/><g fill="#C9571F"><rect y="180" width="128" height="26"/><rect x="274" y="196" width="32" height="22"/><rect x="454" y="206" width="32" height="22"/><rect x="632" y="216" width="128" height="26"/></g><g fill="#22103A"><rect x="176" y="106" width="70" height="46" rx="5"/><rect x="345" y="106" width="70" height="46" rx="5"/><rect x="514" y="106" width="70" height="46" rx="5"/></g></svg>'
GHISA = '<svg class="d" viewBox="0 0 420 420" role="img" aria-label="Chiusino in ghisa visto dall’alto"><rect width="420" height="420" fill="#DCE7E9"/><circle cx="210" cy="210" r="168" fill="#3B3942"/><circle cx="210" cy="210" r="146" fill="none" stroke="#5b5963" stroke-width="5"/>' + ''.join(f'<rect x="{66+x*42}" y="{66+y*42}" width="30" height="{12 if (x+y)%2 else 30}" rx="4" fill="#5b5963"/>' for x in range(7) for y in range(7) if (x-3)**2 + (y-3)**2 < 9.5) + '</svg>'
BOX = '<svg class="d" viewBox="0 0 560 400" role="img" aria-label="Box prefabbricato da cantiere"><rect width="560" height="400" fill="#FFE48A"/><rect y="318" width="560" height="82" fill="#E8BC2E"/><rect x="70" y="118" width="420" height="200" fill="#fff"/>' + ''.join(f'<path d="M{84+i*14} 128V318" stroke="#D9DEE6" stroke-width="3"/>' for i in range(29)) + '<rect x="58" y="100" width="444" height="22" fill="#4B1A6E"/><rect x="112" y="164" width="84" height="154" fill="#1566D8"/><circle cx="184" cy="244" r="5" fill="#fff"/><rect x="250" y="168" width="92" height="66" fill="#BFE4F6" stroke="#22103A" stroke-width="6"/><rect x="368" y="168" width="92" height="66" fill="#BFE4F6" stroke="#22103A" stroke-width="6"/></svg>'

items = [('#sottosuolo', 'Reti'), ('#pozzi', 'Pozzi'), ('#sopra', 'Altri prodotti'), ('#listini', 'Listini')]
bottoni = ''.join(f'<button type="button" data-rete aria-pressed="{"true" if i == 0 else "false"}" style="--c:{r["tubo"]}{";--r:" + r["riga"] if r["riga"] != r["tubo"] else ""}"><i></i>{r["nome"]}</button>' for i, r in enumerate(RETI))
B = 'http://www.gvm.it/listini_PDF/'
LIST = [('Fognature', 'Fognature.pdf'), ('Acque piovane', 'Acque_Piovane.pdf'), ('Acqua e gas', 'Acqua_Gas.pdf'), ('Elettrico e telefonico', 'Elettrico_Telefonico.pdf'), ('Tubi e filtri per pozzi', 'list.%20pozzi%202P.pdf'), ('Manuale per pozzi', 'ManualePozzi.pdf')]
listini = ''.join(f'<li><a href="{B}{f}" target="_blank" rel="noopener">{n}<span>Apri il PDF</span></a></li>' for n, f in LIST)
opz = ''.join(f'<option>{r["nome"]}</option>' for r in RETI) + '<option>Trattamento acque</option><option>Attrezzature da cantiere</option><option>Prefabbricati su misura</option>'
scelta = f'<div class="field"><label for="rete">Cosa vi serve</label><select id="rete" name="rete">{opz}</select></div>'

html = head(title='GVM, tubi e raccordi per fognature, acquedotti, gas e pozzi | Certaldo', desc='Dal 1971 tubi e raccordi per fognature, acque piovane, acquedotti, gas, cavi e pozzi artesiani. Pozzetti, ghise, vasche e trattamento acque a Certaldo (Firenze).', theme='#4B1A6E', letter='G',
 fonts='family=Unbounded:wght@500;600;700&family=Figtree:wght@400;600', css=CSS, js=('../shared/js/tre.js', 'sito.js'),
 ld={'@type': 'Organization', 'name': 'GVM Srl', 'foundingDate': '1971', 'telephone': '+39 338 1386447', 'email': 'm.burresi@gvm.it', 'vatID': 'IT06496220481', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via delle Città 19', 'postalCode': '50052', 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'addressCountry': 'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav(items, 'Chiedi un preventivo', '338 1386447', LOGO)}
<main id="main">
<section class="apertura"><canvas aria-hidden="true"></canvas>
<h1><span>Il </span><span class="dieci">10</span><span class="giu"> in condotta</span></h1>
<div class="sotto"><p class="dice" aria-live="off"><b data-nome>Pozzi artesiani</b><span data-testo>{RETI[0]['testo']}</span></p>
<div class="reti" role="group" aria-label="Scegliete la rete">{bottoni}</div></div>
</section>
<section class="intro"><div class="wrap"><p class="grande" data-bright>Dal 1971 ci occupiamo di quello che passa sotto la strada: acqua, gas, energia, telefonia e scarichi.</p><div><p>Tubi, raccordi, pozzetti, ghise e vasche da un solo fornitore, a Certaldo. Diteci che rete dovete posare: prepariamo il materiale e l’offerta.</p></div></div></section>
<div class="scavo">{video('video/scavo.mp4', 'video/scavo.jpg')}</div><div class="strada" aria-hidden="true"></div>
<section class="terra" id="sottosuolo"><div class="pozzo" aria-hidden="true"><i></i></div>
<div class="wrap"><h2 data-split>Un colore per ogni rete</h2><p>Chi scava riconosce la condotta dal colore. Scendete e trovate tutto quello che forniamo, dal cavidotto fino alla falda. Il disegno è indicativo: le profondità di posa dipendono dal progetto.</p></div>
{strati}</section>
<section class="falda" id="pozzi">{video('video/falda.mp4', 'video/falda.jpg').replace('class="vid"', 'class="vid pieno"')}
<div class="wrap"><h2 data-split>Il tubo blu per i pozzi è una nostra idea</h2><div><p>Siamo stati i primi in Italia a distinguere con il blu i tubi in PVC per pozzi artesiani, accompagnandoli con un certificato di atossicità. Oggi forniamo tubi ciechi e filtri fessurati, con la guida per scegliere la misura giusta.</p><p style="margin-top:22px"><a class="btn" href="{B}ManualePozzi.pdf" target="_blank" rel="noopener" style="background:#fff;color:#22103A">Apri il manuale dei pozzi</a></p></div></div></section>
<section class="sopra pad" id="sopra"><div class="wrap"><h2 data-split>Intorno al tubo, tutto il resto</h2>
<div class="due">
<article>{VASCA}<h3>Trattamento e depurazione</h3><p>Vasche di raccolta, impianti di prima pioggia, disoleatori e fitodepurazione, secondo il D.lgs. 152/06 e la norma UNI EN 858.</p></article>
<article>{GHISA}<h3>Pozzetti e ghise</h3><p>Pozzetti in calcestruzzo, chiusini e griglie in ghisa.</p></article>
<article>{BOX}<h3>Attrezzature da cantiere</h3><p>Baracche, box in lamiera e depositi per oli.</p></article>
<article><h3 class="grande" style="font-size:clamp(28px,3.4vw,50px);margin-top:0">Prefabbricati su misura</h3><p style="font-size:19px;max-width:44ch">Capannoni, uffici e refettori costruiti sulle vostre misure. Mandateci una pianta, anche a mano: partiamo da quella.</p><p style="margin-top:24px"><a class="btn" href="#contatti" data-oggetto="Vorrei un preventivo per un prefabbricato su misura. Misure indicative: ">Mandaci le misure</a></p></article>
</div></div></section>
<section class="listini pad" id="listini"><div class="wrap two"><div><h2 data-split>Listini e manuali</h2><p style="margin-top:20px;max-width:34ch">Misure, codici e schede in PDF. Per il prezzo aggiornato chiedete un’offerta.</p></div><ul>{listini}</ul></div></section>
<section class="contatti pad" id="contatti"><div class="wrap two"><div><h2 data-split>Che tubo vi serve?</h2><address><strong>GVM Srl</strong><br>Via delle Città 19, 50052 Certaldo (FI)<br>Massimo Burresi, <a href="tel:+393381386447">338 1386447</a><br><a href="mailto:m.burresi@gvm.it">m.burresi@gvm.it</a><br><a href="https://www.google.com/maps/search/?api=1&query=Via+delle+Citt%C3%A0+19+Certaldo" target="_blank" rel="noopener">Come arrivare</a></address></div>
{form('m.burresi@gvm.it', 'Richiesta preventivo dal sito', 'Diametri, metri e luogo di consegna', 'Invia la richiesta', scelta)}</div></section>
</main>
<footer><div class="wrap"><span>GVM Srl, P. IVA 06496220481</span><span>Sede legale: Via Raffaello Sanzio 196, 50053 Empoli (FI)</span></div></footer>
<script>window.GVM_RETI={json.dumps(RETI, ensure_ascii=False)}</script>
</body></html>"""
write('gvm/index.html', html)
