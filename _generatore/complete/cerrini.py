"""Olio Cerrini (Cerrini Renato Srl): sito completo. Uso: python3 _generatore/complete/cerrini.py
Le foto dei prodotti sono in olio-cerrini/img/prodotti/<slug>.webp (1000 px) e <slug>-m.webp (500 px).
Video e foto d'ambiente da Pexels (uso commerciale libero): video 29615503, 40453919, 29618728, 8720278, 8880960, 11424271, 10068065, 5657574;
foto 36713237 (colline), 35636872 (pane-olio), 36989618 (uliveto)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from base_alimentari import *
from cerrini_dati import CATEGORIE, PRODOTTI
from cerrini_stile import CSS, JS_SITO

S = 'olio-cerrini'
TEL, TELN = '055 8077780', '+390558077780'
MAIL, COMM = 'info@oliocerrini.it', 'commerciale@oliocerrini.it'
MAPPA = 'https://www.google.com/maps/search/?api=1&query=Cerrini+Renato+Srl+Via+dell%27Artigianato+43+Tavarnelle+Val+di+Pesa'
VERDE = '#14432b'
CAT = {c[0]: c for c in CATEGORIE}
assert len({f[0] for x in PRODOTTI for f in x['formati']}) == sum(len(x['formati']) for x in PRODOTTI)
ICONA = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><ellipse cx='32' cy='32' rx='31' ry='24' fill='{VERDE}'/><text x='32' y='43' font-family='Arial,sans-serif' font-size='32' font-weight='700' fill='#fff' text-anchor='middle'>C</text></svg>"

VOCI = [('ristorazione', 'Ristorazione'), ('etichetta', 'Etichetta personalizzata'), ('azienda', 'Azienda'), ('guida', 'Guida all’olio'), ('contatti', 'Contatti')]

def ph(slug, alt, sizes='(max-width:700px) 50vw, 25vw', up='', eager=False):
    e = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return f'<img src="{up}img/prodotti/{slug}.webp" srcset="{up}img/prodotti/{slug}-m.webp 500w, {up}img/prodotti/{slug}.webp 1000w" sizes="{sizes}" width="1000" height="1000" alt="{h(alt)}"{e}>'

def misure(x):
    t = []
    for f in x['formati']:
        if f[3] not in t: t.append(f[3])
    return t
def misure_txt(x):
    m = misure(x)
    if all(s.endswith(' l') for s in m) and len(m) > 1: return ', '.join(s[:-2] for s in m[:-1]) + ' e ' + m[-1]
    return ' e '.join(m) if len(m) < 3 else ', '.join(m[:-1]) + ' e ' + m[-1]

def scheda(x, up, tag='h3', sizes='(max-width:700px) 50vw, 25vw'):
    dati = f'data-cat="{x["cat"]}" data-uso="{" ".join(x["uso"])}" data-origine="{orig(x)}" data-l="{" ".join(str(f[2] or .3) for f in x["formati"])}" data-testo="{h((x["nome"]+" "+x["tipo"]+" "+" ".join(x["consigli"])+" "+" ".join(f[0] for f in x["formati"])).lower())}"'
    return (f'<li class="pro" {dati} style="--t:{x["tinta"]}"><a href="{up}prodotti/{x["slug"]}/"><span class="pf">{ph(x["slug"], "", sizes, up)}</span>'
            f'<{tag}>{x["nome"]}</{tag}>{tipo(x,'<span class="pt">%s</span>')}<span class="pm">{misure_txt(x)}</span></a></li>')

def tipo(x, t):
    return '' if x['tipo'] == x['nome'] else t % x['tipo']

def orig(x):
    o = x['origine'] or ''
    return 'italia' if ('italiano' in o or 'Toscana' in o) else 'ue' if 'Europea' in o else ''

def testata(up, qui=''):
    cat = ''.join(f'<a href="{up}prodotti/#{c[0]}" style="--t:{c[3]}"><b>{c[1]}</b><span>{sum(x["cat"]==c[0] for x in PRODOTTI)} prodotti</span></a>' for c in CATEGORIE)
    v = ''.join(f'<a href="{up}{k}/"{" aria-current=page" if k==qui else ""}>{t}</a>' for k, t in VOCI)
    return f'''<a class="skip" href="#main">Vai al contenuto</a>
<header class="nav"><a class="logo" href="{up or "./"}" aria-label="Olio Cerrini, pagina iniziale"><img src="{up}img/logo.webp" width="500" height="{LOGO_H}" alt="Cerrini Renato, Firenze, dal 1971"></a>
<nav aria-label="Principale"><details><summary{" aria-current=page" if qui=="prodotti" else ""}>Prodotti {ico("down")}</summary><div class="tendina"><div class="wrap">{cat}<a class="tutti" href="{up}prodotti/">Tutto il catalogo</a></div></div></details>{v}</nav>
<a class="lingua" href="{up}en/" lang="en" aria-label="English version">EN</a><a class="lista" href="{up}richiesta/">La tua richiesta <span class="n" data-conta>0</span></a>
<button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico("menu","a")}{ico("close","c")}</button></header>
<div id="menu"><a href="{up}prodotti/">Prodotti</a><div class="sotto">{"".join(f'<a href="{up}prodotti/#{c[0]}">{c[1]}</a>' for c in CATEGORIE)}</div>{v}<a href="{up}en/" lang="en">English</a><a class="tel" href="tel:{TELN}">{TEL}</a></div>'''

def testata_en(up):
    v = '<a href="#range">Products</a><a href="#label">Private label</a><a href="#write">Contact</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav"><a class="logo" href="{up}en/" aria-label="Olio Cerrini, home page"><img src="{up}img/logo.webp" width="500" height="{LOGO_H}" alt="Cerrini Renato, Florence, since 1971"></a>
<nav aria-label="Main">{v}</nav><a class="lista it" href="{up}" lang="it">Italiano</a>
<button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico("menu","a")}{ico("close","c")}</button></header>
<div id="menu">{v}<a href="{up}" lang="it">Italiano</a><a class="tel" href="tel:{TELN}">+39 {TEL}</a></div>'''

def piede_en(up):
    return f'''<footer><div class="wrap"><div class="pa"><img src="{up}img/logo.webp" width="500" height="{LOGO_H}" alt="Cerrini Renato" loading="lazy"><p>Olive oil, seed oils and vinegars since 1971.</p></div>
<nav aria-label="Pages"><h2>On this page</h2><a href="#range">Products</a><a href="#label">Private label</a><a href="#write">Contact</a><a href="{up}" lang="it">Italiano</a></nav>
<div><h2>Contact</h2><address>Cerrini Renato Srl<br><a href="{MAPPA}" rel="noopener">Via dell’Artigianato, 43<br>50028 Tavarnelle Val di Pesa (FI), Italy</a><br><a href="tel:{TELN}">+39 {TEL}</a><br><a href="mailto:{COMM}">{COMM}</a></address></div>
<p class="fine">VAT IT03663740482. <a href="https://www.iubenda.com/privacy-policy/54921362" rel="noopener">Privacy policy</a>. Landscape and kitchen footage is illustrative.</p></div></footer>'''

def piede(up):
    return f'''<footer><div class="wrap"><div class="pa"><img src="{up}img/logo.webp" width="500" height="{LOGO_H}" alt="Cerrini Renato" loading="lazy"><p>Olio, oli di semi e aceti per ristoranti, negozi e distributori.<br>Dal 1971.</p></div>
<nav aria-label="Prodotti"><h2>Prodotti</h2>{"".join(f'<a href="{up}prodotti/#{c[0]}">{c[1]}</a>' for c in CATEGORIE)}</nav>
<nav aria-label="Azienda"><h2>Azienda</h2>{"".join(f'<a href="{up}{k}/">{t}</a>' for k,t in VOCI)}<a href="{up}en/" lang="en">English</a></nav>
<div><h2>Contatti</h2><address>Cerrini Renato Srl<br><a href="{MAPPA}" rel="noopener">Via dell’Artigianato, 43<br>50028 Tavarnelle Val di Pesa (FI)</a><br><a href="tel:{TELN}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address></div>
<p class="fine">P. IVA 03663740482, PEC <a href="mailto:cerriniolio@pec.it">cerriniolio@pec.it</a>. <a href="https://www.iubenda.com/privacy-policy/54921362" rel="noopener">Privacy policy</a>. I video e le foto di paesaggio, raccolta e cucina sono illustrativi.</p></div></footer>'''

AZ = {'@type': 'Organization', 'name': 'Cerrini Renato Srl', 'alternateName': 'Olio Cerrini', 'foundingDate': '1971', 'vatID': 'IT03663740482', 'telephone': TELN, 'email': MAIL, 'faxNumber': '+390558061187',
      'address': {'@type': 'PostalAddress', 'streetAddress': 'Via dell’Artigianato 43', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}}

def fai(path, titolo, desc, corpo, qui='', ld=(), lang='it', pre='', cls=''):
    n = path.count('/'); up = '../' * n
    corpo = corpo.replace('{up}', up)
    pre = f'<link rel="preload" href="{up}font/ysabeau.woff2" as="font" type="font/woff2" crossorigin>\n' + pre.replace('{up}', up)
    testa, fondo = (testata_en(up), piede_en(up)) if lang == 'en' else (testata(up, qui), piede(up))
    # moto.js è in ../shared rispetto alla cartella del sito
    html = pagina(lang=lang, titolo=titolo, desc=desc, theme='#ffffff', icona=ICONA, up=up, corpo=testa + '\n<main id="main">' + corpo + '</main>\n' + fondo, preload=pre, ld=ld or [AZ], bodyclass=cls)
    scrivi(f'{S}/{path}index.html', html); PAG.append(path or '/')
PAG = []

def testa_pagina(t, s, media='', cls=''):
    return f'<section class="tp {cls}"><div class="wrap"><h1>{t}</h1><p class="lead">{s}</p></div>{media}</section>'

CHIAMA = f'''<section class="chiama"><div class="wrap"><h2>Dicci che cucina hai, ti diciamo che olio serve.</h2><div><p>Prezzi, quantità, consegne e tempi li vediamo insieme, al telefono o per email.</p><p class="az"><a class="btn" href="{{up}}contatti/">Scrivi al commerciale</a><a class="btn vuoto" href="tel:{TELN}">Chiama {TEL}</a></p></div></div></section>'''

# ---------- Home
def home():
    P = {x['slug']: x for x in PRODOTTI}
    def tegola(slug, cls, tit, txt, cat):
        x = P[slug]
        return f'<a class="teg {cls}" style="--t:{x["tinta"]}" href="prodotti/#{cat}"><span class="pf">{ph(slug, "", "(max-width:700px) 100vw, 40vw")}</span><span class="tt"><b>{tit}</b><span>{txt}</span></span></a>'
    usi = [('crudo', 'da usare a crudo'), ('cucina', 'per cucinare'), ('friggere', 'per friggere'), ('forno', 'per pane e pizza')]
    form = [('piccolo', 'in bottiglia'), ('medio', 'da 3 o 5 litri'), ('grande', 'da 10 litri in su')]
    corpo = f'''
<section class="apre">{video("uliveti","Uliveti sulle colline toscane all’alba, visti dall’alto",subito=True)}
<div class="wrap"><h1>Da oltre cinquant’anni scegliamo l’olio per chi cucina.</h1><div class="sotto-h"><p>Extravergine, oli di semi e aceti, dalla bottiglia da un quarto alla latta da 25 litri. Selezionati e imbottigliati a Tavarnelle, nel Chianti.</p><p class="az"><a class="btn chiaro" href="prodotti/">Vedi i prodotti</a><a class="btn vetro" href="richiesta/">Chiedi un’offerta</a></p></div></div></section>

<section class="trova" id="trova"><div class="wrap"><h2 class="sr">Trova l’olio che ti serve</h2><form class="frase" data-trova><p><label for="uso">Cerco un olio</label> <select id="uso">{"".join(f'<option value="{a}"{" selected" if a=="friggere" else ""}>{b}</option>' for a,b in usi)}</select><label for="formato">,</label> <select id="formato" aria-label="Formato">{"".join(f'<option value="{a}"{" selected" if a=="grande" else ""}>{b}</option>' for a,b in form)}</select><span aria-hidden="true">.</span></p></form>
<p class="esito" role="status" data-esito></p><ul class="griglia" data-trovati>{"".join(scheda(x,"") for x in PRODOTTI if x["cat"]!="aceti")}</ul></div></section>

<section class="gamma"><div class="wrap"><div class="capo"><h2>Cinque linee, trentadue prodotti</h2><a href="prodotti/">Tutto il catalogo</a></div>
<div class="tegole"><a class="teg grande" href="prodotti/#extravergine"><span class="cop">{foto(S,"bottiglie","Quattro bottiglie di extravergine Cerrini su un tavolo di legno",1274,847,sizes="(max-width:900px) 100vw, 66vw")}</span><span class="tt"><b>Extravergine di oliva</b><span>Toscano IGP, biologico, 100% italiano, selezioni europee</span></span></a>
{tegola("olio-di-oliva","","Olio di oliva e di sansa","Per la cucina di tutti i giorni","oliva-e-sansa")}{tegola("semi-di-girasole","","Oli di semi","Per friggere, da 1 a 25 litri","semi")}{tegola("peperoncino","","Aromatizzati","Tartufo e peperoncino","aromatizzati")}{tegola("balsamico-quercia-argento","","Aceti e balsamici","Balsamico di Modena IGP e aceti di vino","aceti")}</div></div></section>

<section class="film">{video("frantoio","Olive raccolte a mano, la pasta di olive, i fiscoli e l’olio appena uscito dal frantoio")}<div class="wrap"><h2>Il nostro mestiere comincia dove finisce il frantoio.</h2><div><p>Scegliamo gli oli, li analizziamo, li assaggiamo e componiamo la miscela. Solo dopo si imbottiglia. È così che la stessa etichetta mantiene lo stesso gusto, stagione dopo stagione.</p><p><a class="btn chiaro" href="azienda/">Come lavoriamo</a></p></div></div></section>

<section class="due"><div class="wrap"><div class="tx"><h2>Per le cucine che lavorano</h2><p>Dame da 3 litri, latte e PET da 5, taniche da 10, latte da 25. Oli che reggono la friggitrice e un extravergine da mettere in tavola, con un solo fornitore.</p><ul class="lit">{"".join(f"<li><b>{n}</b> litri</li>" for n in (3,5,10,25))}</ul><p><a class="btn" href="ristorazione/">Formati per la ristorazione</a></p></div><div class="md">{video("friggere","Patatine che friggono nell’olio")}</div></div></section>

<section class="tua"><div class="wrap"><div class="scaffale" aria-hidden="true">{"".join(f'<span style="--t:{P[s]["tinta"]}">{ph(s,"","30vw")}</span>' for s in ("giglio-oro","donnina","selezione-oro"))}</div><div class="tx"><h2>Lo stesso olio, con il tuo nome sull’etichetta</h2><p>Per ristoranti, agriturismi, negozi e aziende che vogliono la propria bottiglia. Prova subito come viene: scegli il contenitore, scrivi il nome, cambia i colori.</p><p><a class="btn" href="etichetta/">Prova la tua etichetta</a></p></div></div></section>

<section class="storia"><div class="wrap"><figure>{foto(S,"storia","Renato Cerrini cammina per strada con un bambino per mano, foto d’epoca",590,826,sizes="(max-width:800px) 80vw, 36vw")}</figure><div class="tx"><h2>Tutto comincia con Renato</h2><p>Nel 1971 Renato Cerrini inizia a vendere olio extravergine a Firenze. Nove anni dopo l’azienda si trasferisce a Tavarnelle Val di Pesa, nel cuore del Chianti, dove lavora ancora oggi. Porta sempre il suo nome.</p><p><a href="azienda/">La storia dell’azienda</a></p></div></div></section>
{CHIAMA}'''
    fai('', 'Olio Cerrini, extravergine, oli di semi e aceti dal 1971', 'Cerrini Renato Srl seleziona e imbottiglia olio extravergine, oli di semi e aceti a Tavarnelle Val di Pesa, nel Chianti. Formati da 0,25 a 25 litri per ristoranti, negozi e distributori.', corpo,
        pre='<link rel="preload" as="image" href="{up}video/uliveti.jpg">\n', cls='home')

# ---------- Catalogo
def catalogo():
    sez = ''
    for c in CATEGORIE:
        l = [x for x in PRODOTTI if x['cat'] == c[0]]
        sez += f'<section class="linea" id="{c[0]}" data-linea style="--t:{c[3]}"><div class="wrap"><div class="capo"><h2>{c[1]}</h2><p>{c[2]}</p></div><ul class="griglia">{"".join(scheda(x,"{up}") for x in l)}</ul></div></section>'
    corpo = f'''{testa_pagina("Prodotti","Trentadue prodotti, ognuno con codici, formati e pezzi per cartone. Aggiungi quelli che ti servono alla richiesta e ti prepariamo l’offerta.")}
<div class="filtri" data-filtri><div class="wrap"><div class="field cerca"><label class="sr" for="q">Cerca per nome, uso o codice</label>{ico("cerca")}<input id="q" type="search" placeholder="Nome, uso o codice" autocomplete="off"></div>
<div class="field"><label class="sr" for="f-uso">Uso</label><select id="f-uso"><option value="">Tutti gli usi</option><option value="crudo">A crudo</option><option value="cucina">Per cucinare</option><option value="friggere">Per friggere</option><option value="forno">Pane e pizza</option><option value="condire">Per condire</option></select></div>
<div class="field"><label class="sr" for="f-origine">Origine</label><select id="f-origine"><option value="">Tutte le origini</option><option value="italia">100% italiano</option><option value="ue">Unione Europea</option></select></div>
<div class="field"><label class="sr" for="f-formato">Formato</label><select id="f-formato"><option value="">Tutti i formati</option><option value="piccolo">Fino a 1 litro</option><option value="medio">3 e 5 litri</option><option value="grande">10 e 25 litri</option></select></div>
<p role="status" data-conto>{len(PRODOTTI)} prodotti</p></div></div>
{sez}<section class="vuoto-esito" hidden data-vuoto><div class="wrap"><h2>Nessun prodotto con questi filtri</h2><p>Togli un filtro, oppure scrivici che cosa cerchi: ti diciamo se possiamo fornirlo.</p><p class="az"><button class="btn" type="button" data-azzera>Togli i filtri</button><a class="btn vuoto" href="{{up}}contatti/">Scrivici</a></p></div></section>{CHIAMA}'''
    fai('prodotti/', 'Prodotti e formati, Olio Cerrini', 'Il catalogo Cerrini: extravergine Toscano IGP, biologico e 100% italiano, oli di oliva e di semi, aromatizzati, aceti balsamici e di vino, con codici e confezioni.', corpo, 'prodotti')

# ---------- Schede
def schede():
    for i, x in enumerate(PRODOTTI):
        c = CAT[x['cat']]
        righe = ''.join(f'<tr><th scope="row">{f[1]}</th><td>{f[3]}</td><td>{f"{f[4]} pezzi" if f[4] else "Sfuso, a pezzo"}</td><td class="cod">{f[0]}</td><td class="ag"><button type="button" class="agg" data-codice="{f[0]}" aria-label="Aggiungi {h(x["nome"])}, {f[1]} {f[3]}">Aggiungi</button></td></tr>' for f in x['formati'])
        dati = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in (('Origine', x['origine']), ('Lavorazione', x['lavorazione']), ('Sapore', x['sapore']), ('Colore', x['colore'])) if v)
        altri = [y for y in PRODOTTI if y['cat'] == x['cat'] and y is not x]
        altri.sort(key=lambda y: (y['gruppo'] != x['gruppo'], abs(PRODOTTI.index(y) - i)))
        if len(altri) < 4: altri += [y for y in PRODOTTI if y['cat'] != x['cat'] and set(y['uso']) & set(x['uso'])][:4 - len(altri)]
        corpo = f'''<article class="sch" style="--t:{x["tinta"]}"><div class="quadro">{ph(x["slug"],f"{x['nome']}, {x['tipo']}: le confezioni","(max-width:900px) 100vw, 50vw","{up}",True)}</div>
<div class="dt"><p class="bric"><a href="{{up}}prodotti/">Prodotti</a> / <a href="{{up}}prodotti/#{c[0]}">{c[1]}</a></p><h1>{x["nome"]}</h1>{tipo(x,'<p class="tipo">%s</p>')}<p class="lead">{x["testo"]}</p>
{f'<dl class="dati">{dati}</dl>' if dati else ''}<h2>Come usarlo</h2><ul class="usi">{"".join(f"<li>{u}</li>" for u in x["consigli"])}</ul>
<h2 id="formati">Formati</h2><table class="formati"><thead><tr><th scope="col">Contenitore</th><th scope="col">Misura</th><th scope="col">Per cartone</th><th scope="col">Codice</th><th scope="col"><span class="sr">Richiesta</span></th></tr></thead><tbody>{righe}</tbody></table>
<p class="stato" role="status" data-avviso></p><p class="az"><a class="btn" href="{{up}}richiesta/">Vai alla richiesta</a><button class="btn vuoto" type="button" data-stampa>Stampa la scheda</button></p></div></article>
<section class="altri"><div class="wrap"><h2>Da confrontare</h2><ul class="griglia">{"".join(scheda(y,"{up}") for y in altri[:4])}</ul></div></section>'''
        ld = [{'@type': 'Product', 'name': x['nome'], 'description': x['testo'], 'brand': {'@type': 'Brand', 'name': 'Cerrini'}, 'category': c[1], 'sku': x['formati'][0][0]},
              {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Prodotti'}, {'@type': 'ListItem', 'position': 2, 'name': c[1]}, {'@type': 'ListItem', 'position': 3, 'name': x['nome']}]}]
        fai(f'prodotti/{x["slug"]}/', f'{x["nome"]}, {x["tipo"]} | Cerrini', x['testo'][:155], corpo, 'prodotti', ld=ld)

# ---------- Ristorazione
def ristorazione():
    gr = {}
    for x in PRODOTTI:
        for f in x['formati']:
            if f[2] and f[2] >= 3: gr.setdefault(f[2], []).append((x, f))
    blocchi = ''
    cop = {3: 'La dama impagliata, da tenere in sala.', 5: 'La misura di base: vetro, latta o PET, quattro pezzi per cartone.', 10: 'Per la friggitrice e i laboratori.', 25: 'La latta per chi frigge tutti i giorni.'}
    for l in sorted(gr):
        blocchi += f'<section class="taglia"><h2><b>{l}</b> litri</h2><div><p>{cop[l]}</p><ul>' + ''.join(f'<li style="--t:{x["tinta"]}"><a href="{{up}}prodotti/{x["slug"]}/"><span class="pf">{ph(x["slug"],"","72px","{up}")}</span><span><b>{x["nome"]}</b><span>{f[1]}{f", {f[4]} per cartone" if f[4] else ""}</span></span></a><button type="button" class="agg" data-codice="{f[0]}" aria-label="Aggiungi {h(x["nome"])} {f[1]} {f[3]}">Aggiungi</button></li>' for x, f in gr[l]) + '</ul></div></section>'
    opz = ''.join(f'<optgroup label="{h(x["nome"])}">' + ''.join(f'<option value="{f[0]}"{" selected" if x["slug"]=="semi-di-girasole" and f[2]==10 else ""}>{h(x["nome"])}, {f[1]} {f[3]}</option>' for f in x['formati'] if f[2] and f[2] >= 3) + '</optgroup>' for x in PRODOTTI if any((f[2] or 0) >= 3 for f in x['formati']))
    corpo = f'''<section class="apre bassa">{video("friggere","Patatine che friggono nell’olio",up="{up}",subito=True)}<div class="wrap"><h1>L’olio per la ristorazione</h1><div class="sotto-h"><p>Un fornitore solo per la friggitrice, i fornelli e la tavola. Formati da 3 a 25 litri.</p></div></div></section>
<section class="calcola"><div class="wrap"><div class="tx"><h2>Quanti cartoni ti servono?</h2><p>Scegli l’olio e scrivi quanti litri usi al mese.</p></div><form data-calcola><div class="field"><label for="c-olio">Olio e formato</label><select id="c-olio">{opz}</select></div><div class="field"><label for="c-litri">Litri al mese</label><input id="c-litri" type="number" min="1" max="5000" value="80" inputmode="numeric"></div><output for="c-olio c-litri" data-risultato></output><button class="btn" type="submit">Aggiungi alla richiesta</button><p class="stato" role="status" data-avviso></p></form></div></section>
<div class="taglie wrap">{blocchi}</div>
<section class="fritto"><div class="wrap"><h2>Quale olio per friggere</h2><table><thead><tr><th scope="col">Olio</th><th scope="col">Perché sceglierlo</th><th scope="col">Formati</th></tr></thead><tbody>
{"".join(f'<tr><th scope="row"><a href="{{up}}prodotti/{s}/">{n}</a></th><td>{t}</td><td>{misure_txt(next(x for x in PRODOTTI if x["slug"]==s))}</td></tr>' for s,n,t in (("girasole-martini","Girasole alto oleico Martini","Resta fluido, punto di fumo di almeno 230 °C"),("semi-di-arachide","Semi di arachide","Regge le alte temperature, fritto asciutto"),("girasole-alto-oleico","Girasole alto oleico","Circa 80% di acido oleico, stabile in cottura"),("fritop","Fritop","Miscela di arachide, palma e girasole"),("palma-bifrazionato","Palma bifrazionato","Molto resistente al calore, fritto croccante")))}</tbody></table></div></section>
<section class="film alta">{video("fettunta","Un filo d’olio su una fetta di pane tostato",up="{up}")}<div class="wrap"><h2>E uno buono da mettere in tavola.</h2><div><p>Per la fettunta e per finire i piatti: Giglio Oro, non filtrato, oppure l’Orcioro nella dama impagliata.</p><p class="az"><a class="btn chiaro" href="{{up}}prodotti/giglio-oro/">Giglio Oro Fruttato</a><a class="btn vetro" href="{{up}}prodotti/orcioro/">Orcioro</a></p></div></div></section>{CHIAMA}'''
    fai('ristorazione/', 'Olio per ristoranti e friggitorie, da 3 a 25 litri | Cerrini', 'Extravergine, oli di semi e miscele per friggere in dame, latte, PET e taniche da 3, 5, 10 e 25 litri. Calcola quanti cartoni ti servono e chiedi l’offerta.', corpo, 'ristorazione')

# ---------- Etichetta
RAMO = '<g class="ramo"><path d="M0 0C30-22 66-30 110-34" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="6" transform="rotate({r} {x} {y})" fill="currentColor"/>' for x, y, r in ((20, -30, -60), (36, -2, 28), (52, -44, -58), (68, -14, 24), (88, -52, -52), (104, -20, 18), (126, -38, -6))) + '<ellipse cx="42" cy="16" rx="9" ry="12" fill="currentColor"/><ellipse cx="78" cy="4" rx="9" ry="12" fill="currentColor"/></g>'
def etichetta():
    colori = [('#14432b', 'Verde bottiglia'), ('#1c1c1c', 'Nero'), ('#8c1f28', 'Rosso vino'), ('#c98a12', 'Oro'), ('#2f5d7c', 'Azzurro carta'), ('#d9632b', 'Arancio')]
    sw = ''.join(f'<label title="{n}"><input type="radio" name="colore" value="{v}" data-nome="{n}"{" checked" if i==0 else ""}><span style="background:{v}"></span><span class="sr">{n}</span></label>' for i, (v, n) in enumerate(colori))
    svg = f'''<svg viewBox="0 0 600 780" role="img" aria-label="Anteprima della tua etichetta" data-anteprima>
<defs><linearGradient id="vetro" x1="0" x2="1"><stop offset="0" stop-color="#0d1a0c"/><stop offset=".12" stop-color="#3f5a24"/><stop offset=".22" stop-color="#1b2c12"/><stop offset=".78" stop-color="#1b2c12"/><stop offset=".9" stop-color="#4b682b"/><stop offset="1" stop-color="#0d1a0c"/></linearGradient>
<linearGradient id="luce" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".28"/><stop offset=".1" stop-color="#fff" stop-opacity=".22"/><stop offset=".25" stop-color="#fff" stop-opacity="0"/><stop offset=".85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient></defs>
<ellipse cx="300" cy="742" rx="190" ry="14" fill="#000" opacity=".14"/>
<g data-forma="bottiglia"><rect x="266" y="26" width="68" height="78" rx="6" fill="var(--c)"/><rect x="266" y="26" width="68" height="78" rx="6" fill="url(#luce)"/><path d="M272 104h56v104c0 34 82 40 82 92v420a20 20 0 0 1-20 20H210a20 20 0 0 1-20-20V300c0-52 82-58 82-92z" fill="url(#vetro)"/>
<g><rect x="204" y="378" width="192" height="270" fill="#fbfaf5"/><g class="stile s-cornice"><rect x="214" y="388" width="172" height="250" fill="none" stroke="var(--c)" stroke-width="2.5"/><g transform="translate(236 470)" color="var(--c)" style="color:var(--c)">{RAMO}</g></g><g class="stile s-fascia"><rect x="204" y="378" width="192" height="96" fill="var(--c)"/><g transform="translate(236 442)" style="color:#fff">{RAMO}</g></g><g class="stile s-piena"><rect x="204" y="378" width="192" height="270" fill="var(--c)"/><g transform="translate(236 470)" style="color:#fff">{RAMO}</g></g>
<text class="e-nome" x="300" y="536" text-anchor="middle" data-largo="160" data-corpo="30">La tua bottega</text><text class="e-riga" x="300" y="566" text-anchor="middle" data-largo="160" data-corpo="17">Siena</text><text class="e-tipo" x="300" y="608" text-anchor="middle" data-largo="160" data-corpo="13">Olio extravergine di oliva</text><text class="e-mis" x="300" y="628" text-anchor="middle" data-corpo="13" data-largo="160">0,50 l</text></g></g>
<g data-forma="latta" hidden><rect x="250" y="66" width="46" height="34" rx="5" fill="#d8d8d2"/><path d="M330 98c0-34 76-34 76 0" fill="none" stroke="#b9bab5" stroke-width="9"/><rect x="132" y="96" width="336" height="640" rx="9" fill="#fbfaf5"/>
<g class="stile s-cornice"><rect x="152" y="118" width="296" height="596" fill="none" stroke="var(--c)" stroke-width="5"/><rect x="164" y="130" width="272" height="572" fill="none" stroke="var(--c)" stroke-width="1.5"/><g transform="translate(190 330) scale(1.75)" style="color:var(--c)">{RAMO}</g></g><g class="stile s-fascia"><rect x="132" y="96" width="336" height="270" rx="9" fill="var(--c)"/><g transform="translate(190 300) scale(1.75)" style="color:#fff">{RAMO}</g></g><g class="stile s-piena"><rect x="132" y="96" width="336" height="640" rx="9" fill="var(--c)"/><g transform="translate(190 330) scale(1.75)" style="color:#fff">{RAMO}</g></g>
<text class="e-nome" x="300" y="470" text-anchor="middle" data-largo="262" data-corpo="52">La tua bottega</text><text class="e-riga" x="300" y="520" text-anchor="middle" data-largo="262" data-corpo="28">Siena</text><text class="e-tipo" x="300" y="630" text-anchor="middle" data-largo="262" data-corpo="21">Olio extravergine di oliva</text><text class="e-mis" x="300" y="664" text-anchor="middle" data-largo="262" data-corpo="21">5 l</text><rect x="132" y="96" width="336" height="640" rx="9" fill="url(#luce)"/></g></svg>'''
    corpo = f'''{testa_pagina("La tua etichetta, il nostro olio","Scegli il contenitore, scrivi il nome e cambia i colori. L’anteprima si aggiorna mentre scrivi, poi ce la mandi e ci pensiamo noi.")}
<section class="conf"><div class="wrap"><div class="vetrina" data-tavolo>{svg}</div>
<form data-mail="{COMM}" data-oggetto="Etichetta personalizzata, richiesta dal sito" data-allegato="testoEtichetta" data-etichetta><fieldset><legend>Contenitore</legend><div class="scelte"><label><input type="radio" name="forma" value="bottiglia" checked><span>Bottiglia Marasca</span></label><label><input type="radio" name="forma" value="latta"><span>Latta da 5 litri</span></label></div></fieldset>
<div class="field" data-solo="bottiglia"><label for="e-misura">Misura</label><select id="e-misura"><option>0,25 l</option><option selected>0,50 l</option><option>0,75 l</option></select></div>
{campo("e-nome","Nome sull’etichetta",extra='maxlength="26" placeholder="La tua bottega"')}{campo("e-riga","Seconda riga (facoltativa)",extra='maxlength="32" placeholder="Siena"')}
{campo("e-tipo","Che olio c’è dentro",["Olio extravergine di oliva","Olio extravergine 100% italiano","Olio extravergine biologico","Olio extravergine Toscano IGP"])}
<fieldset><legend>Stile</legend><div class="scelte"><label><input type="radio" name="stile" value="cornice" checked><span>Cornice</span></label><label><input type="radio" name="stile" value="fascia"><span>Fascia</span></label><label><input type="radio" name="stile" value="piena"><span>Tinta piena</span></label></div></fieldset>
<fieldset><legend>Colore</legend><div class="tinte">{sw}</div></fieldset>
<div class="coppia">{campo("nome","Il tuo nome e l’azienda",req=True,extra='autocomplete="name"')}{campo("email","Email","email",True,'autocomplete="email"')}</div>{campo("pezzi","Quante bottiglie o latte, più o meno",extra='placeholder="Per esempio 300"')}
<button class="btn">Invia la tua etichetta</button><p class="stato" role="status"></p></form></div></section>
<section class="note3"><div class="wrap"><h2>Che cosa succede dopo</h2><ol><li><b>Ti rispondiamo con l’offerta</b><span>Olio, contenitore, quantità minima e tempi, in base a quello che ci hai chiesto.</span></li><li><b>Sistemiamo la grafica</b><span>Se hai già un logo o un disegno ce lo mandi. L’etichetta completa contiene anche le diciture di legge.</span></li><li><b>Approvi e imbottigliamo</b><span>Si stampa solo dopo il tuo sì.</span></li></ol><p>Le diciture IGP e biologico si possono usare solo sugli oli certificati e secondo le regole dei rispettivi organismi: le verifichiamo prima di stampare.</p></div></section>'''
    fai('etichetta/', 'Olio con etichetta personalizzata, prova la tua | Cerrini', 'Crea l’anteprima della tua bottiglia o latta di olio: nome, stile e colori. Per ristoranti, agriturismi, negozi e aziende.', corpo, 'etichetta')

# ---------- Azienda
def azienda():
    passi = [('Selezione', 'Si parte dalla materia prima: assaggiamo e scegliamo gli oli da comprare.'), ('Analisi', 'Ogni olio passa le analisi chimiche e quelle organolettiche, cioè l’assaggio.'), ('Stoccaggio', 'Gli oli scelti si conservano fino al momento della miscela.'), ('Miscela', 'Si compone il blend: tanti oli, un gusto solo, uguale a quello che il cliente conosce.'), ('Imbottigliamento', 'Bottiglie, dame, latte e PET, poi il cartone e la consegna.')]
    corpo = f'''<section class="apre bassa"><div class="cop fondo">{foto(S,"colline","Colline toscane con uliveti, vigne e casali",2200,1467,eager=True,up="{up}")}</div><div class="wrap"><h1>Un nome, un mestiere, dal 1971</h1></div></section>
<section class="storia lunga"><div class="wrap"><figure>{foto(S,"storia","Renato Cerrini cammina per strada con un bambino per mano, foto d’epoca",590,826,sizes="(max-width:800px) 90vw, 40vw",up="{up}")}</figure><div class="tx"><h2>Comincia a Firenze</h2><p class="lead">Nel 1971 Renato, capostipite della famiglia Cerrini, inizia a vendere olio extravergine di oliva a Firenze. Il primo marchio si chiama Donnina ed è ancora in catalogo.</p><h2>Dal 1980 a Tavarnelle</h2><p>L’azienda si sposta a Tavarnelle Val di Pesa, un paese nel cuore del Chianti. Il lavoro resta quello: scegliere gli oli migliori e portarli in bottiglia. Oggi il catalogo comprende anche oli di semi, aromatizzati e aceti, con formati grandi per la ristorazione.</p></div></div></section>
<section class="passi"><div class="wrap"><h2>Dalla scelta alla bottiglia</h2><ol>{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a,b in passi)}</ol></div></section>
<section class="doppio"><div>{video("olive","Olive appena raccolte in un secchio",up="{up}")}</div><div>{video("linea","Una linea che riempie i vasetti di vetro",up="{up}")}</div></section>
<section class="marchi"><div class="wrap"><h2>Le etichette di casa</h2><ul class="griglia">{"".join(scheda(x,"{up}") for x in PRODOTTI if x["slug"] in ("donnina","giglio-oro","orcioro","toscano-igp"))}</ul></div></section>{CHIAMA}'''
    fai('azienda/', 'L’azienda: olio dal 1971, a Tavarnelle dal 1980 | Cerrini', 'La storia della famiglia Cerrini, da Firenze al Chianti, e come lavora oggi: selezione, analisi, stoccaggio, miscela e imbottigliamento.', corpo, 'azienda')

# ---------- Guida
def guida():
    righe = [('A crudo', ['giglio-oro', 'toscano-igp', 'evo-bio']), ('Cucinare e soffriggere', ['donnina', 'oleum-naturale', 'olio-di-oliva']), ('Friggere', ['girasole-martini', 'semi-di-arachide', 'fritop']), ('Pane e pizza', ['orcioro', 'selezione-oro', 'olio-di-sansa']), ('Maionese e salse', ['semi-di-girasole', 'semi-di-soia']), ('Condire', ['balsamico-cerrini', 'aceto-di-vino-classico', 'condimento-mela'])]
    P = {x['slug']: x for x in PRODOTTI}
    corpo = f'''{testa_pagina("Guida all’olio","Come leggere un’etichetta, come assaggiare e come conservare. Senza parole difficili.")}
<section class="largo">{video("versa","Olio versato da un’ampolla di vetro",up="{up}",subito=True)}</section>
<div class="guida wrap"><nav aria-label="In questa pagina"><a href="#categorie">Che cosa c’è scritto</a><a href="#filtrato">Filtrato o grezzo</a><a href="#assaggio">Come si assaggia</a><a href="#conservare">Come si conserva</a><a href="#quale">Quale scegliere</a></nav><div class="testo">
<section id="categorie"><h2>Che cosa c’è scritto sull’etichetta</h2><dl><div><dt>Olio extravergine di oliva</dt><dd>Si ottiene dalle olive solo con mezzi meccanici, senza raffinazione. All’assaggio non deve avere difetti e l’acidità libera non può superare lo 0,8%.</dd></div><div><dt>Olio di oliva</dt><dd>È una miscela di olio raffinato e olio vergine. Ha un gusto più neutro e si usa soprattutto in cottura.</dd></div><div><dt>Olio di sansa di oliva</dt><dd>Viene da ciò che resta dopo la spremitura, raffinato e unito a oli vergini. È un olio da cucina.</dd></div><div><dt>Toscano IGP</dt><dd>L’Indicazione Geografica Protetta lega l’olio alla Toscana e a un disciplinare, con controlli su tutta la filiera.</dd></div><div><dt>100% italiano o Unione Europea</dt><dd>L’origine delle olive è obbligatoria in etichetta sugli extravergini. Una miscela europea non è un olio di serie B: serve ad avere un gusto costante e un prezzo più accessibile.</dd></div></dl></section>
<section id="filtrato"><h2>Filtrato o grezzo</h2><p>L’olio appena fatto è velato, perché contiene minuscole particelle di oliva. Se lo si filtra diventa limpido e si conserva più a lungo. Se lo si lascia grezzo è più corposo, può formare un deposito sul fondo e va consumato prima. Donnina è filtrato, Giglio Oro e Orcioro sono grezzi.</p></section>
<section id="assaggio"><h2>Come si assaggia</h2><div class="conimg"><div><ol class="num"><li>Versa un cucchiaio d’olio in un bicchierino e scaldalo fra le mani.</li><li>Annusalo: il profumo di oliva, erba o carciofo si chiama fruttato.</li><li>Prendine un sorso aspirando un po’ d’aria, così arriva dappertutto.</li><li>Senti l’amaro sulla lingua e il piccante in gola. Non sono difetti, sono pregi di un olio fresco.</li></ol></div>{foto(S,"pane-olio","Pane tostato in un piatto con l’olio",2200,1468,sizes="(max-width:900px) 100vw, 40vw",up="{up}")}</div></section>
<section id="conservare"><h2>Come si conserva</h2><p>I nemici dell’olio sono la luce, il calore e l’aria. Tieni la bottiglia chiusa, al buio e lontano dai fornelli. La latta protegge del tutto dalla luce: una volta aperta, travasa quello che ti serve e richiudila. L’olio non migliora con il tempo, quindi compra la misura che finisci in qualche settimana.</p></section>
<section id="quale"><h2>Quale scegliere</h2><table class="quale"><tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{"".join(f"""<a href="{{up}}prodotti/{s}/" style="--t:{P[s]["tinta"]}">{P[s]["nome"]}</a>""" for s in l)}</td></tr>' for a,l in righe)}</tbody></table></section></div></div>
<section class="film alta">{video("aceto","Olio e aceto balsamico versati insieme in un piatto",up="{up}")}<div class="wrap"><h2>Olio e aceto, lo stesso fornitore.</h2><div><p>Balsamico di Modena IGP, aceti di vino, creme e condimenti per completare la dispensa.</p><p><a class="btn chiaro" href="{{up}}prodotti/#aceti">Vedi aceti e balsamici</a></p></div></div></section>{CHIAMA}'''
    fai('guida/', 'Guida all’olio: etichette, assaggio, conservazione | Cerrini', 'Differenza fra extravergine, olio di oliva e sansa, filtrato e grezzo, come si assaggia e come si conserva l’olio, quale scegliere per ogni uso.', corpo, 'guida')

# ---------- Contatti e richiesta
def contatti():
    corpo = f'''{testa_pagina("Contatti","Siamo a Tavarnelle Val di Pesa, fra Firenze e Siena.")}
<section class="cont"><div class="wrap"><div class="rec"><h2>Telefono</h2><p class="gr"><a href="tel:{TELN}">{TEL}</a></p><h2>Email</h2><dl><div><dt>Ordini e offerte</dt><dd><a href="mailto:{COMM}">{COMM}</a></dd></div><div><dt>Informazioni</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Amministrazione</dt><dd><a href="mailto:amministrazione@oliocerrini.it">amministrazione@oliocerrini.it</a></dd></div><div><dt>PEC</dt><dd><a href="mailto:cerriniolio@pec.it">cerriniolio@pec.it</a></dd></div></dl><h2>Indirizzo</h2><address>Cerrini Renato Srl<br>Via dell’Artigianato, 43<br>50028 Tavarnelle Val di Pesa (FI)</address><p><a class="btn vuoto" href="{MAPPA}" rel="noopener">Apri in Google Maps</a></p></div>
<form data-mail="{COMM}" data-oggetto="Richiesta dal sito"><h2>Scrivici</h2>{campo("nome","Nome e azienda",req=True,extra='autocomplete="name"')}<div class="coppia">{campo("email","Email","email",True,'autocomplete="email"')}{campo("telefono","Telefono (facoltativo)","tel",extra='autocomplete="tel"')}</div>{campo("attivita","Che attività hai",["Ristorante o friggitoria","Negozio","Distributore o grossista","Azienda alimentare","Estero","Privato","Altro"])}{campo("messaggio","Che cosa ti serve","area",True)}<button class="btn">Invia il messaggio</button><p class="stato" role="status"></p></form></div></section>
<section class="largo cop">{foto(S,"uliveto","Un uliveto toscano con un vecchio motocarro azzurro",2200,1467,up="{up}")}</section>'''
    fai('contatti/', 'Contatti | Olio Cerrini, Tavarnelle Val di Pesa', 'Telefono 055 8077780, email commerciale@oliocerrini.it. Cerrini Renato Srl, via dell’Artigianato 43, Tavarnelle Val di Pesa (Firenze).', corpo, 'contatti')

def richiesta():
    corpo = f'''{testa_pagina("La tua richiesta","I prezzi dipendono dalle quantità e dalla consegna. Controlla l’elenco, lascia i tuoi dati e ti mandiamo l’offerta.")}
<section class="ric"><div class="wrap"><div><div data-lista></div><div data-lista-vuota><h2>Non hai ancora aggiunto prodotti</h2><p>Apri un prodotto, scegli il formato e premi Aggiungi. L’elenco resta qui anche se chiudi la pagina.</p><p><a class="btn" href="{{up}}prodotti/">Vai ai prodotti</a></p></div></div>
<form data-mail="{COMM}" data-oggetto="Richiesta di offerta dal sito" data-allegato="testoRichiesta"><h2>I tuoi dati</h2>{campo("nome","Nome e azienda",req=True,extra='autocomplete="name"')}{campo("email","Email","email",True,'autocomplete="email"')}{campo("telefono","Telefono (facoltativo)","tel",extra='autocomplete="tel"')}{campo("luogo","Comune di consegna",req=True)}{campo("messaggio","Altro da sapere (facoltativo)","area")}<button class="btn">Chiedi l’offerta</button><p class="stato" role="status"></p></form></div></section>'''
    fai('richiesta/', 'La tua richiesta di offerta | Olio Cerrini', 'L’elenco dei prodotti che hai scelto e i dati per ricevere l’offerta.', corpo)

# ---------- Inglese
def inglese():
    nomi = {'extravergine': 'Extra virgin olive oil', 'oliva-e-sansa': 'Olive oil and pomace oil', 'semi': 'Seed and frying oils', 'aromatizzati': 'Flavoured oils', 'aceti': 'Vinegars and balsamics'}
    tipi = {'toscano-igp': 'PGI Toscano', 'evo-bio': 'Organic, 100% Italian', 'giglio-oro': '100% Italian, unfiltered', 'donnina': '100% Italian, filtered', 'orcioro': '100% Italian, unfiltered', 'selezione-oro': 'Blend of EU oils', 'donnina-comunitario': 'Blend of EU oils', 'oleum-naturale': 'Blend of EU oils',
            'olio-di-oliva': 'Olive oil', 'olio-di-sansa': 'Olive pomace oil', 'semi-di-arachide': 'Peanut oil', 'semi-di-girasole': 'Sunflower oil', 'girasole-alto-oleico': 'High oleic sunflower oil', 'girasole-martini': 'High oleic sunflower oil for fryers, smoke point 230 °C or higher', 'palma-bifrazionato': 'Double-fractionated palm oil', 'fritop': 'Frying blend: peanut, palm and sunflower', 'semi-di-mais': 'Corn oil', 'semi-di-soia': 'Soybean oil',
            'tartufo': 'Extra virgin olive oil with truffle flavour', 'peperoncino': 'Extra virgin olive oil with chilli', 'balsamico-cerrini': 'Balsamic Vinegar of Modena PGI', 'balsamico-villa-lanfranca': 'Balsamic Vinegar of Modena PGI', 'balsamico-spray': 'Balsamic Vinegar of Modena PGI, spray', 'balsamico-san-michele': 'Balsamic Vinegar of Modena PGI', 'balsamico-quercia-argento': 'Balsamic Vinegar of Modena PGI, density 1.27', 'crema-di-balsamico': 'Balsamic glaze', 'condimento-bianco-nicol': 'White condiment', 'condimento-mela': 'Apple balsamic condiment',
            'aceto-di-vino-classico': 'Red and white wine vinegar', 'aceto-madre': 'Unfiltered red wine vinegar with mother', 'aceto-rosso-castelli': 'Red wine vinegar, aged in oak', 'aceto-bianco-castelli': 'White wine vinegar, aged in oak'}
    tab = ''
    for c in CATEGORIE:
        tab += f'<section class="en-l" style="--t:{c[3]}"><h2>{nomi[c[0]]}</h2><table><thead><tr><th scope="col">Product</th><th scope="col">What it is</th><th scope="col">Sizes</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{x["nome"]}</th><td>{tipi[x["slug"]]}</td><td>{misure_txt(x).replace(" e ", " and ").replace(",", ".").replace(". ", ", ")}</td></tr>' for x in PRODOTTI if x['cat'] == c[0]) + '</tbody></table></section>'
    corpo = f'''<section class="apre">{video("uliveti","Olive groves on the Tuscan hills at dawn",up="{up}",subito=True,etichette=("Pause the video","Play the video"))}<div class="wrap"><h1>Tuscan olive oil people since 1971</h1><div class="sotto-h"><p>We select, blend and bottle extra virgin olive oil, seed oils and vinegars in Tavarnelle, in the heart of Chianti, for restaurants, shops and distributors.</p><p class="az"><a class="btn chiaro" href="#range">See the range</a><a class="btn vetro" href="#write">Write to us</a></p></div></div></section>
<section class="en-t"><div class="wrap"><h2>Our job starts where the mill’s job ends.</h2><p class="lead">We choose the oils, run chemical analysis, taste them and compose the blend. Then we bottle, from 0.25 litre bottles to 25 litre tins. We can also bottle under your own label.</p></div></section>
<div class="wrap en-g" id="range">{tab}</div>
<section class="tua" id="label"><div class="wrap"><div class="scaffale" aria-hidden="true">{"".join(f'<span style="--t:{x["tinta"]}">{ph(x["slug"],"","30vw","{up}")}</span>' for x in PRODOTTI if x["slug"] in ("giglio-oro","donnina","selezione-oro"))}</div><div class="tx"><h2>Our oil, your name on the label</h2><p>Restaurants, shops and importers can order bottles and tins under their own brand. Tell us the oil, the container and the quantity, and we will come back to you with a quote.</p><p><a class="btn" href="#write">Ask for a quote</a></p></div></div></section>
<section class="cont" id="write"><div class="wrap"><div class="rec"><h2>Phone</h2><p class="gr"><a href="tel:{TELN}">+39 {TEL}</a></p><h2>Email</h2><p><a href="mailto:{COMM}">{COMM}</a></p><h2>Address</h2><address>Cerrini Renato Srl<br>Via dell’Artigianato, 43<br>50028 Tavarnelle Val di Pesa (FI), Italy</address></div><form data-mail="{COMM}" data-oggetto="Enquiry from the website"><h2>Tell us what you need</h2>{campo("nome","Name and company",req=True,extra='autocomplete="name"')}<div class="coppia">{campo("email","Email","email",True,'autocomplete="email"')}{campo("paese","Country",req=True,extra='autocomplete="country-name"')}</div>{campo("messaggio","Products, sizes and quantities","area",True)}<button class="btn">Send the message</button><p class="stato" role="status"></p></form></div></section>'''
    fai('en/', 'Olio Cerrini, Tuscan olive oil since 1971', 'Extra virgin olive oil, seed oils and vinegars selected and bottled in Chianti, Tuscany. Sizes from 0.25 to 25 litres, private label available.', corpo, lang='en', cls='en')

if __name__ == '__main__':
    from PIL import Image
    LOGO_H = round(500 * Image.open(f'{ROOT}/{S}/img/logo.webp').height / Image.open(f'{ROOT}/{S}/img/logo.webp').width)
    for f in (home, catalogo, schede, ristorazione, etichetta, azienda, guida, contatti, richiesta, inglese): f()
    dati = {f[0]: [x['nome'], f[1], f[3], f[2], f[4], x['slug'], x['tinta']] for x in PRODOTTI for f in x['formati']}
    scrivi(f'{S}/sito.css', BASE + CSS)
    scrivi(f'{S}/sito.js', JS.replace('/*SITO*/', JS_SITO.replace('/*DATI*/{}', json.dumps(dati, ensure_ascii=False))))
    print(len(PAG), 'pagine')
