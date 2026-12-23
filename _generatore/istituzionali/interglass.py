"""Sito Interglass. Uso: python3 _generatore/istituzionali/interglass.py"""
import json
from pezzi_interglass_cometa import *
from interglass_dati import COLORI, FORMATI, MODELLI, USI, cl

MAIL, TEL, TELH = 'info@itglass.it', '+39 0577 979240', '+390577979240'
IND = 'Via dei Gelsi 32, 53036 Poggibonsi (SI)'
MAPPA = 'https://www.google.com/maps/search/?api=1&query=Interglass+Via+dei+Gelsi+32+Poggibonsi'

LOGO = ('<svg viewBox="8 0 460 82" role="img" aria-label="Interglass"><g fill="none" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round">'
        '<path d="M11 4v49M34.500 53V4.500L70 53V4M88 5h36M106 5v48M174 5h-32v47.500h32M142 28.500h30M194 53V5h18.500c10 0 15.500 4.500 15.500 12.500S222 30 212.500 30H194M212 30c10 0 14 3 14.500 11 .3 6 .2 9 1.500 12"/>'
        '<g class="lg2"><path d="M282 20c-1.500-9.500-9-15.500-19.500-15.500-13.500 0-22.500 10-22.500 25s9 25 22.500 25c12.500 0 21-8.500 21-22.500h-20.500M283.500 32v22M297.500 5v48.500H327M333 54l20-48 19 48M341 37.500h24'
        'M416 19.500C416 10 409 4.500 399.500 4.500 389 4.500 382.500 10 382.500 17.500 382.500 36 417.500 22 417.500 42c0 8-7.500 12.500-17.500 12.500-12 0-18.500-6.500-18.500-16.500'
        'M464.500 19.500C464.500 10 457.500 4.500 448 4.500 437.500 4.500 431 10 431 17.500 431 36 466 22 466 42c0 8-7.500 12.500-17.500 12.500-12 0-18.500-6.500-18.500-16.500"/></g></g>'
        '<path class="lg3" d="M353 29c2.500 0 3 3 4.500 7 3 9 10 18.500 10 28a14.500 14.500 0 0 1-29 0c0-9.500 7-19 10-28 1.500-4 2-7 4.500-7z"/></svg>')

SETTORI = [
    ('vino', 'Vino', 'Bordolesi, borgognotte, renane e fiaschi impagliati, da 50 cl ai grandi formati da 5 litri.'),
    ('olio-aceto', 'Olio e aceto', 'Marasca, Dorica, Cesena e bottiglie per aceto da 25 cl a un litro.'),
    ('spumante', 'Spumante', 'Vetro da 550 a 800 grammi, per sei profili da 75 cl.'),
    ('birra', 'Birra', 'Formati da 33 e 66 cl, in rosso bruno e in verde.'),
    ('distillati', 'Distillati', 'Bottiglie slanciate in vetro bianco per grappe e liquori.'),
    ('acqua', 'Acqua e alimentare', 'La Var da 50 cl e la fornitura di altri contenitori per alimenti.'),
]
SERVIZI = [
    ('riscelta', 'Riscelta', 'Una linea automatica per ricontrollare le bottiglie una a una e riconfezionarle.'),
    ('confezionamento', 'Confezionamento e pallet', 'Packaging, riconfezionamento e nuovi pallet su misura della tua linea.'),
    ('personalizzazione', 'Personalizzazione', 'Bottiglie nuove o esistenti adattate al tuo marchio, e seconde lavorazioni.'),
    ('magazzino-e-consegne', 'Magazzino e consegne', 'Merce protetta e consegne puntuali, anche urgenti in giornata.'),
]
AZIENDA = [('azienda', 'Chi siamo'), ('sostenibilita', 'Sostenibilità'), ('guida', 'Guida alla scelta'), ('domande', 'Domande frequenti')]


class Interglass(Sito):
    def testata(self, attiva):
        def voce(k, nome, url):
            return f'<li><a href="@/{url}"{" aria-current=page" if attiva == k else ""}>{nome}</a></li>'

        def tendina(k, nome, voci):
            return (f'<li class="voce{" qui" if attiva == k else ""}"><button type="button" class="voce-b" aria-expanded="false" aria-controls="t-{k}">{nome}'
                    '<svg width="10" height="7" viewBox="0 0 10 7" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.500"/></svg></button>'
                    f'<div class="tendina" id="t-{k}"><ul>' + ''.join(f'<li><a href="@/{u}/">{n}</a></li>' for u, n in voci) + '</ul></div></li>')
        return f"""<header class="nav"><div class="nav-in">
<a class="logo" href="@/" aria-label="Interglass, pagina iniziale">{LOGO}</a>
<nav id="menu" aria-label="Menu principale"><ul>
{voce('catalogo', 'Catalogo', 'catalogo/')}
{tendina('settori', 'Settori', [('settori/' + s, n) for s, n, _ in SETTORI])}
{voce('impagliatura', 'Impagliatura', 'impagliatura/')}
{tendina('servizi', 'Servizi', [('servizi', 'Tutti i servizi')] + [('servizi/' + s, n) for s, n, _ in SERVIZI])}
{tendina('azienda', 'Azienda', AZIENDA)}
{voce('contatti', 'Contatti', 'contatti/')}
</ul></nav>
<a class="lista-l" href="@/lista-campioni/">Lista campioni <span class="lista-n" hidden>0</span></a>
<button type="button" class="nav-apri" aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><i></i><i></i></button>
</div></header>"""

    def piede(self):
        col = lambda t, v: f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="@/{u}/">{n}</a></li>' for u, n in v) + '</ul></div>'
        return f"""<footer class="piede"><div class="cont">
<div class="piede-t"><a href="@/" class="logo-p" aria-label="Interglass, pagina iniziale">{LOGO}</a>
<address>Interglass srl<br>{IND}<br><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address></div>
<div class="piede-c">
{col('Settori', [('settori/' + s, n) for s, n, _ in SETTORI])}
{col('Servizi', [('servizi/' + s, n) for s, n, _ in SERVIZI] + [('impagliatura', 'Impagliatura')])}
{col('Prodotti', [('catalogo', 'Catalogo'), ('colori', 'Colori del vetro'), ('guida', 'Guida alla scelta'), ('lista-campioni', 'Lista campioni')])}
{col('Azienda', [('azienda', 'Chi siamo'), ('sostenibilita', 'Sostenibilità'), ('domande', 'Domande frequenti'), ('contatti', 'Contatti')])}
</div>
<div class="piede-f"><p>Partita IVA 01372480523, R.E.A. Siena 142608</p><ul><li><a href="@/privacy/">Privacy</a></li><li><a href="@/cookie/">Cookie</a></li><li><a href="@/trasparenza/">Aiuti di Stato, L. 124/2017</a></li><li><a href="@/note/">Note sui materiali</a></li></ul></div>
</div></footer>"""


S = Interglass('interglass', 'Interglass', '#2A1722', "<path d='M32 8c4 0 5 5 7 11 4 11 11 17 11 25a18 18 0 0 1-36 0c0-8 7-14 11-25 2-6 3-11 7-11z' fill='#fff'/>",
               'family=Kumbh+Sans:wght@200..700', {
                   '@type': 'Organization', 'name': 'Interglass srl', 'telephone': TEL, 'email': MAIL, 'vatID': 'IT01372480523',
                   'address': {'@type': 'PostalAddress', 'streetAddress': 'Via dei Gelsi 32', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'}})
P = S.pagina


def h_foto(f):
    """Altezza usata per la scala. Dove la scheda non la riporta si usa quella di un formato simile."""
    return f['h'] or {9: 225, 44: 285}[f['i']]


def alt(f):
    return f"{f['nome']} da {cl(f['cl'])}"


def bottiglia(f, pigra=True):
    return img(S, f"b{f['i']:02d}.webp", alt(f), pigra=pigra, stile=f'--mm:{h_foto(f)}')


def chips(cc):
    return '<span class="tinte">' + ''.join(f'<i style="--t:{COLORI[c][1]}" title="{COLORI[c][0]}"></i>' for c in cc) + '</span>'


def titolo(h1, intro='', giu=''):
    return f'<div class="testa cont"><div><h1>{h1}</h1></div>' + (f'<p class="intro">{intro}</p>' if intro else '') + giu + '</div>'


def scaffale(ff, classe='', didascalia=True, pigra=True):
    linee = ''.join(f'<i style="--mm:{n}"><b>{n}</b></i>' for n in range(100, max(h_foto(f) for f in ff) + 30, 100))
    b = ''.join(f'<li><a href="@/catalogo/{f["slug"]}/" data-t="{e(alt(f))}{", altezza " + str(f["h"]) + " mm" if f["h"] else ""}">{bottiglia(f, pigra)}</a></li>' for f in ff)
    d = '<p class="scaffale-d cont" aria-hidden="true"><span class="scaffale-t">Tutte le bottiglie sono nella stessa scala. Le linee segnano ogni 100 mm.</span></p>' if didascalia else ''
    return f'<div class="scaffale {classe}"><div class="righello" aria-hidden="true">{linee}</div><ul tabindex="0" aria-label="Bottiglie in scala reale">{b}</ul></div>{d}'


def chiusa(t, p, a='Scrivici', u='contatti/', b=None):
    bb = f'<a class="btn vuoto" href="@/{b[1]}">{b[0]}</a>' if b else f'<a class="btn vuoto" href="tel:{TELH}">{TEL}</a>'
    return f'<section class="chiusa"><div class="cont"><h2>{t}</h2><div><p>{p}</p><p class="azioni"><a class="btn" href="@/{u}">{a}</a>{bb}</p></div></div></section>'


def due(foto, testo, inverti=False, classe=''):
    return f'<section class="due{" inv" if inverti else ""} {classe}"><div class="due-f">{foto}</div><div class="due-t">{testo}</div></section>'


F = {f['i']: f for f in FORMATI}

# ------------------------------------------------------------------ home
fila = [F[i] for i in (43, 24, 8, 42, 5, 3, 12, 33, 11, 31, 41, 40)]
sett_l = ''.join(f'<li><a href="@/settori/{s}/" data-i="{i}"{" class=su" if i == 0 else ""}><span>{n}</span></a></li>' for i, (s, n, _) in enumerate(SETTORI))
MEDIA = {
    'vino': video('calice', 'Vino rosso versato in un calice'),
    'olio-aceto': video('olio', 'Olio versato da una bottiglia di vetro'),
    'spumante': video('bollicine', 'Spumante versato in un bicchiere'),
    'birra': video('linea', 'Bottiglie di birra su una linea di imbottigliamento'),
    'distillati': '<div class="vetrina">' + bottiglia(F[33]) + bottiglia(F[38]) + bottiglia(F[34]) + bottiglia(F[39]) + '</div>',
    'acqua': '<div class="vetrina">' + bottiglia(F[2]) + bottiglia(F[1]) + bottiglia(F[37]) + '</div>',
}
sett_m = ''.join(f'<div class="sett-m" data-i="{i}"{"" if i == 0 else " hidden"}>{MEDIA[s]}<p>{d}</p></div>' for i, (s, _, d) in enumerate(SETTORI))
barre = ''.join(f'<a href="@/catalogo/?colore={k}" style="--t:{t}"><span>{n}</span></a>' for k, (n, t, _) in COLORI.items())

P('', 'Interglass, bottiglie e contenitori in vetro a Poggibonsi', 'Distribuzione di bottiglie in vetro per vino, olio, spumante, birra e distillati. Impagliatura di fiaschi, riscelta e confezionamento tra Firenze e Siena.', f"""
<section class="apre"><div class="cont apre-t"><h1>Trasparenti<br>da sempre</h1>
<p>Bottiglie e contenitori delle maggiori vetrerie italiane ed estere, per vino, olio, spumante, birra e distillati. Da Poggibonsi, tra il Chianti fiorentino e quello senese.</p>
<p class="azioni"><a class="btn" href="@/catalogo/">Apri il catalogo</a><a class="btn vuoto" href="@/contatti/">Chiedi una fornitura</a></p></div>
{scaffale(fila, 'grande', pigra=False)}</section>

<section class="sett"><div class="cont"><h2>Un vetro per ogni prodotto</h2><div class="sett-g"><ul class="sett-l">{sett_l}</ul><div class="sett-v">{sett_m}</div></div></div></section>

<section class="pieno">{video('vigne', 'Vigneti e torri di San Gimignano')}<div class="cont"><h2>A due passi dalle cantine</h2><p>Lavoriamo tra il Chianti fiorentino e quello senese. La vicinanza conta quando la linea è ferma e serve vetro oggi: gestiamo anche richieste urgenti, in giornata.</p><p><a class="btn chiaro" href="@/servizi/magazzino-e-consegne/">Magazzino e consegne</a></p></div></section>

<section class="fiaschi"><div class="cont fiaschi-g"><div class="fiaschi-t"><h2>Il fiasco toscano, ancora impagliato qui</h2>
<p>La paglia intorno al vetro è una storia toscana lunga settecento anni. La portiamo avanti a mano e a macchina, su fiaschi da mezzo litro a tre litri.</p>
<p class="azioni"><a class="btn" href="@/impagliatura/#componi">Componi il tuo fiasco</a><a class="btn vuoto" href="@/impagliatura/">Come lavoriamo</a></p></div>
{img(S, 'fiaschi.webp', 'Fiaschi impagliati di varie misure')}</div></section>

<section class="colori-h"><div class="cont"><h2>Nove tinte di vetro</h2><p>Il colore protegge il contenuto e fa riconoscere l'etichetta. Tocca una tinta per vedere le bottiglie disponibili.</p></div><div class="barre">{barre}</div><p class="cont"><a class="link" href="@/colori/">Guida ai colori del vetro</a></p></section>

{due(img(S, 'magazzino.webp', 'Interno del magazzino con i pallet di bottiglie'), '<h2>Oltre la fornitura</h2><ul class="righe">' + ''.join(f'<li><a href="@/servizi/{s}/"><b>{n}</b><span>{d}</span></a></li>' for s, n, d in SERVIZI) + '</ul>', classe='largo-f')}

<section class="vetrerie"><div class="cont"><h2>Le vetrerie con cui lavoriamo</h2><ul><li>Zignago</li><li>Verallia</li><li>Vidrala</li><li>Vetri Speciali</li></ul></div></section>
{chiusa('Che cosa devi imbottigliare?', 'Dicci prodotto, capacità e quantità. Ti proponiamo le bottiglie adatte e prepariamo i campioni.', 'Scrivici', 'contatti/')}
""", classe='home')

# ------------------------------------------------------------------ catalogo
ord_uso = list(USI)
tutti = sorted(FORMATI, key=lambda f: (ord_uso.index(f['uso']), f['fam'], f['nome'], f['cl']))


def scheda(f):
    return (f'<li class="art" data-id="{f["i"]}" data-uso="{f["uso"]}" data-cl="{f["cl"]}" data-g="{f["g"]}" data-mm="{h_foto(f)}" data-col="{" ".join(f["col"])}" data-n="{e(f["nome"].lower())} {e(f["fam"].lower())}">'
            f'<a href="@/catalogo/{f["slug"]}/"><span class="art-f">{bottiglia(f)}</span><b>{e(f["nome"])}</b><span class="art-d">{cl(f["cl"])}, {f["g"]} g</span>{chips(f["col"])}</a>'
            f'<button type="button" class="confr" aria-pressed="false" data-confronta="{f["i"]}">Confronta</button></li>')


def fil(nome, chiave, voci):
    return f'<fieldset><legend>{nome}</legend>' + ''.join(f'<label class="chip"><input type="checkbox" name="{chiave}" value="{v}"><span>{x}{t}</span></label>' for v, t, x in voci) + '</fieldset>'


filtri = (fil('Uso', 'uso', [(k, n, '') for k, (n, _) in USI.items()])
          + fil('Capacità', 'cap', [('33', 'Fino a 33 cl', ''), ('50', '50 cl', ''), ('75', '66, 70 e 75 cl', ''), ('100', '1 litro', ''), ('150', '1,5 e 2 litri', ''), ('300', '3 e 5 litri', '')])
          + fil('Colore', 'colore', [(k, n, f'<i style="--t:{t}"></i>') for k, (n, t, _) in COLORI.items()])
          + fil('Peso del vetro', 'peso', [('a', 'Fino a 400 g', ''), ('b', 'Da 401 a 600 g', ''), ('c', 'Oltre 600 g', '')]))
dati = {f['i']: dict(n=f['nome'], s=f['slug'], cl=cl(f['cl']), h=f['h'], mm=h_foto(f), g=f['g'], c=[COLORI[c][0] for c in f['col']]) for f in FORMATI}
P('catalogo/', 'Catalogo bottiglie in vetro, Interglass', f'{len(FORMATI)} formati di bottiglie per vino, olio, aceto, spumante, birra, distillati e acqua. Filtra per uso, capacità, colore e peso, e confronta le bottiglie in scala.', f"""
{briciole(('Interglass', ''), ('Catalogo', None))}
{titolo('Catalogo', f"Un estratto di {len(FORMATI)} formati. La gamma che possiamo fornire è più ampia: se non trovi la bottiglia che cerchi, <a href='@/contatti/'>chiedicela</a>.")}
<section class="cat cont">
<form class="filtri" id="filtri" aria-label="Filtra il catalogo"><details open><summary>Filtri</summary><div><p class="campo cerca"><label for="cerca">Cerca per nome</label><input id="cerca" type="search" name="q" autocomplete="off"></p>{filtri}<button type="reset" class="link">Togli tutti i filtri</button></div></details></form>
<div class="cat-r"><div class="cat-b"><p id="conta" role="status">{len(FORMATI)} bottiglie</p>
<div class="vista" role="group" aria-label="Dimensione delle foto"><button type="button" aria-pressed="false" data-vista="uguale">Stessa altezza</button><button type="button" aria-pressed="true" data-vista="scala">In scala reale</button></div></div>
<ul class="arts scala" id="arts">{''.join(scheda(f) for f in tutti)}</ul>
<div class="vuoto-c" id="nessuna" hidden><h2>Nessuna bottiglia con questi filtri</h2><p>Togli un filtro, oppure <a href="@/contatti/">scrivici che cosa cerchi</a>: il catalogo online è solo una parte della gamma.</p></div></div></section>
<div class="confr-b" id="confr-b" hidden><p><b id="confr-n"></b></p><button type="button" class="btn" id="confr-a">Confronta</button><button type="button" class="link" id="confr-v">Svuota</button></div>
<dialog id="confr-d" aria-labelledby="confr-t"><div class="confr-h"><h2 id="confr-t">Confronto in scala</h2><button type="button" class="link" data-chiudi>Chiudi</button></div><div id="confr-c"></div></dialog>
<script type="application/json" id="dati">{json.dumps(dati, ensure_ascii=False)}</script>
""", 'catalogo', classe='p-cat')

# ------------------------------------------------------------------ schede modello
FAMT = {
    'Bordolesi': 'La bordolese ha corpo cilindrico e spalla alta: è la forma più diffusa per i rossi e lascia una superficie ampia e regolare per l\'etichetta.',
    'Borgognotte': 'La borgognotta ha spalle morbide che scendono dal collo al corpo senza spigoli.',
    'Renane': 'La renana è alta e sottile, senza una spalla marcata. In vetro bianco mette in primo piano il colore del vino.',
    'Fiaschi': 'Il fiasco ha il corpo tondo in vetro soffiato, rivestito di paglia. L\'impagliatura è fatta da noi, a mano o a macchina.',
    'Olio': 'Per l\'olio contano la protezione dalla luce e un collo pensato per il tappo versatore.',
    'Aceto': 'Collo lungo e corpo semplice, per aceto e condimenti.',
    'Spumanti': 'Vetro spesso e fondo rientrante per reggere la pressione del vino spumante.',
    'Birra': 'Vetro ambrato o verde per la birra, chiuso con tappo a corona.',
    'Distillati': 'Collo lungo e vetro bianco, per lasciare vedere il distillato.',
    'Acqua': 'Una bottiglia essenziale per acqua e bevande.',
}
FAMT['Birra'] = 'Vetro ambrato o verde: le tinte scure riducono la luce che raggiunge la birra.'
FAMT['Fiaschi'] = 'Il fiasco ha il corpo tondo rivestito di paglia. L\'impagliatura è fatta da noi, a mano o a macchina.'
USO_N = {s: n for s, n, _ in SETTORI}


def simili(m):
    f = m[0]
    c = [x for x in FORMATI if x['slug'] != f['slug'] and x['uso'] == f['uso']]
    if len(c) < 4:
        c += [x for x in FORMATI if x['slug'] != f['slug'] and x['uso'] != f['uso']]
    c.sort(key=lambda x: (x['uso'] != f['uso'], x['fam'] != f['fam'], abs(x['cl'] - f['cl']), abs(h_foto(x) - h_foto(f))))
    visti, r = set(), []
    for x in c:
        if x['slug'] not in visti:
            visti.add(x['slug']); r.append(x)
    return r[:5]


for sl, m in MODELLI.items():
    f0 = next((f for f in m if f['cl'] in (70, 75) and f['h']), m[-1])
    nome = m[0]['nome']
    media_g = sorted(x['g'] / x['cl'] for x in FORMATI if x['uso'] == f0['uso'])
    righe = ''.join(f'<tr><th scope="row">{cl(f["cl"])}</th><td>{str(f["h"]) + " mm" if f["h"] else "da confermare"}</td><td>{f["g"]:,} g</td><td>{", ".join(COLORI[c][0].lower() for c in f["col"])}</td></tr>'.replace(',0', '.0').replace('1,750', '1.750').replace('2,950', '2.950') for f in m)
    fmt = ''.join(f'<button type="button" data-f="{f["i"]}" aria-pressed="{"true" if f is f0 else "false"}">{cl(f["cl"])}</button>' for f in m)
    figure = ''.join(f'<figure data-f="{f["i"]}"{"" if f is f0 else " hidden"}>{bottiglia(f, pigra=f is not f0)}<figcaption>{("<b>" + str(f["h"]) + "</b> mm") if f["h"] else "Altezza da confermare"}</figcaption></figure>' for f in m)
    tint = list(dict.fromkeys(c for f in m for c in f['col']))
    gcl = f0['g'] / f0['cl']
    pos = 'una delle più leggere' if len(media_g) > 9 and gcl <= media_g[len(media_g) // 4] else ('una delle più pesanti' if len(media_g) > 9 and gcl >= media_g[-1 - len(media_g) // 4] else '')
    peso = f"<p>Nel formato da {cl(f0['cl'])} pesa {f0['g']:,} g".replace(',', '.') + f", cioè {gcl:.1f} g di vetro per centilitro".replace('.', ',') + (f": è {pos} del catalogo fra quelle per {USO_N[f0['uso']].lower()}." if pos else '.') + '</p>'
    extra = '<p><a class="link" href="@/impagliatura/#componi">Scegli paglia, corda e marchio con il configuratore</a></p>' if f0['fam'] == 'Fiaschi' else ''
    P(f'catalogo/{sl}/', f'{nome}, bottiglia in vetro, Interglass', f'{nome}: formati {", ".join(cl(f["cl"]) for f in m)}, colori {", ".join(COLORI[c][0].lower() for c in tint)}. Misure, peso e richiesta di campioni.', f"""
{briciole(('Interglass', ''), ('Catalogo', 'catalogo/'), (USO_N[f0['uso']], 'settori/' + f0['uso'] + '/'), (nome, None))}
<section class="mod cont"><div class="mod-f">{figure}</div>
<div class="mod-t"><h1>{nome}</h1><p class="intro">{FAMT[f0['fam']]}</p>
<div class="mod-s"><h2>Capacità</h2><div class="formati" role="group" aria-label="Capacità">{fmt}</div></div>
<div class="mod-s"><h2>Colore</h2><div class="formati tinta" role="group" aria-label="Colore del vetro">{''.join(f'<button type="button" data-c="{COLORI[c][0]}" data-k="{c}" aria-pressed="{"true" if i == 0 else "false"}"><i style="--t:{COLORI[c][1]}"></i>{COLORI[c][0]}</button>' for i, c in enumerate(tint))}</div></div>
<p class="mod-n">La foto mostra una delle tinte disponibili.</p><p class="azioni"><button type="button" class="btn" data-aggiungi>Aggiungi alla lista campioni</button><a class="btn vuoto" href="@/contatti/?modello={sl}">Chiedi un preventivo</a></p><p class="esito" role="status" id="agg"></p>
<table><caption>Misure</caption><thead><tr><th scope="col">Capacità</th><th scope="col">Altezza</th><th scope="col">Peso</th><th scope="col">Colori</th></tr></thead><tbody>{righe}</tbody></table>
{peso}{extra}</div></section>
<section class="accanto"><div class="cont"><h2>Accanto a modelli simili</h2></div>{scaffale([f0] + simili(m), 'medio')}</section>
<script type="application/json" id="dati">{json.dumps({f['i']: dict(n=nome, cl=cl(f['cl']), c=f['col']) for f in m}, ensure_ascii=False)}</script>
{chiusa('Non è la forma che cerchi?', 'Il catalogo online è un estratto. Descrivici la bottiglia che hai in mente o mandaci una foto.', 'Scrivici', 'contatti/', ('Torna al catalogo', 'catalogo/'))}
""", 'catalogo', classe='p-mod', ld=[{'@type': 'Product', 'name': nome, 'brand': {'@type': 'Brand', 'name': 'Interglass'}, 'category': 'Bottiglie in vetro', 'material': 'Vetro', 'weight': f"{f0['g']} g"}])

# ------------------------------------------------------------------ settori
ST = {
    'vino': ('Bottiglie per il vino', 'Dalla bordolese da 360 grammi al formato da 5 litri: vetro pronto e vetro su richiesta, a due passi dalle cantine.', 'vigne2', 'Vigneti e casale in collina', [
        ('Bordolese o borgognotta?', 'La bordolese ha la spalla alta, utile a trattenere il deposito quando si versa un vino invecchiato. La borgognotta ha una linea più morbida. La renana, alta e sottile, è legata ai bianchi.'),
        ('Quanto deve pesare il vetro', 'Fra le nostre bordolesi da 75 cl si va dai 360 g della Ecovà ai 750 g della Golia. Meno vetro significa meno peso da trasportare; più vetro dà una presenza più importante sullo scaffale.'),
        ('I grandi formati', 'Golia, Classica, Francese e Italiana arrivano a 1,5, 3 e 5 litri, per le riserve e le occasioni speciali.')]),
    'olio-aceto': ('Bottiglie per olio e aceto', 'Marasca, Dorica e Cesena per l\'olio, Balsamico e GV per l\'aceto. Formati da 25 cl a un litro.', 'olio', 'Olio versato da una bottiglia di vetro', [
        ('Proteggere l\'olio dalla luce', 'La luce accelera l\'ossidazione dell\'olio extravergine. Per questo la Marasca è disponibile in verde, verde antico e foglia morta oltre che in vetro chiaro.'),
        ('Una famiglia, quattro capacità', 'La Marasca ha sezione quadrata e quattro formati: 25, 50, 75 cl e un litro. Le facce piane tengono bene l\'etichetta e le bottiglie si affiancano senza sprecare spazio.'),
        ('Dame e bottiglie rivestite', 'Oltre ai fiaschi rivestiamo in corda bottiglie e dame per l\'olio. Lo facciamo nel reparto di impagliatura.')]),
    'spumante': ('Bottiglie per lo spumante', 'Sei profili da 75 cl in verde e verde uvag, dal più leggero al più importante.', 'bollicine', 'Spumante versato in un bicchiere', [
        ('Perché pesano di più', 'Il vino spumante è in pressione. Il vetro è più spesso e il fondo rientrante distribuisce lo sforzo: per questo si parte da 550 g contro i 360 g della bordolese più leggera.'),
        ('Due versioni della Mirage', 'La Mirage pesa 725 g, la Mirage Light 625 g. La forma è la stessa, con 100 g di vetro in meno a bottiglia.'),
        ('Collio, Asti, Flute', 'Collio e Asti hanno il corpo pieno e misurano 293 e 294 mm. La Flute è più slanciata: 310 mm.')]),
    'birra': ('Bottiglie per la birra', 'Formati da 33 e 66 cl in rosso bruno e in verde, per birrifici grandi e artigianali.', 'linea', 'Bottiglie di birra su una linea di imbottigliamento', [
        ('Perché il vetro è ambrato', 'La luce altera il luppolo e dà alla birra un odore sgradevole. Il rosso bruno è la tinta che la scherma meglio.'),
        ('Due Standard, due mondi', 'La Standard da 33 cl è bassa e compatta: 159 mm e 135 g. Quella da 66 cl sale a 222 mm.'),
        ('Vicky e Med', 'La Vicky ha il collo lungo, nel formato da 33 cl. La Med da 66 cl ha una linea slanciata e si trova in verde.')]),
    'distillati': ('Bottiglie per i distillati', 'Futura Barbara e Iris, in vetro bianco: collo lungo, fondo spesso e il distillato in primo piano.', None, '', [
        ('Il vetro bianco', 'Grappe e liquori si scelgono anche guardandoli. Il vetro incolore non altera la tinta del distillato.'),
        ('50 o 70 cl', 'Entrambi i modelli esistono in 50 e 70 cl, con la stessa linea: due capacità, una sola immagine sullo scaffale.'),
        ('Per distinguersi', 'La Futura Barbara da 70 cl è disponibile anche in verde antico, la Iris in foglia morta.')]),
    'acqua': ('Acqua e alimentare', 'La Var da mezzo litro per l\'acqua, e la fornitura di contenitori in vetro per alimenti su richiesta.', None, '', [
        ('Una bottiglia per la tavola', 'La Var pesa 285 g ed è alta 256 mm. Si trova in verde e in mezzo bianco.'),
        ('Altri contenitori', 'Lavoriamo con le maggiori vetrerie italiane ed estere: se ti servono altri contenitori per alimenti, dicci prodotto, capacità e tipo di chiusura.')]),
}
STM = {'distillati': (33, 38, 34, 39), 'acqua': (2, 1, 37)}
for s, n, d in SETTORI:
    t, intro, v, va, punti = ST[s]
    ff = sorted((f for f in FORMATI if f['uso'] == s), key=lambda f: h_foto(f))
    vetro = video(v, va) if v else '<div class="vetrina">' + ''.join(bottiglia(F[i], False) for i in STM[s]) + '</div>'
    altri = ''.join(f'<li><a href="@/settori/{a}/">{b}</a></li>' for a, b, _ in SETTORI if a != s)
    prima = f'{len(ff)} formati a catalogo, in scala' if len(ff) > 1 else 'Il modello a catalogo'
    P(f'settori/{s}/', f'{t}, Interglass', f'{intro}', f"""
{briciole(('Interglass', ''), ('Settori', 'settori/'), (n, None))}
{titolo(t, intro, f'<p class="azioni"><a class="btn" href="@/catalogo/?uso={s}">Vedi nel catalogo</a><a class="btn vuoto" href="@/contatti/?uso={s}">Chiedi un consiglio</a></p>')}
<div class="fascia">{vetro}</div>
<section class="accanto"><div class="cont"><h2>{prima}</h2></div>{scaffale(ff, 'medio')}</section>
<section class="punti cont">{''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a, b in punti)}</section>
<section class="altri cont"><h2>Altri settori</h2><ul>{altri}</ul></section>
{chiusa('Prova la bottiglia prima di ordinarla', 'Metti i modelli che ti interessano nella lista campioni e mandacela con un solo messaggio.', 'Vai al catalogo', 'catalogo/?uso=' + s)}
""", 'settori')
P('settori/', 'Bottiglie in vetro per settore, Interglass', 'Bottiglie in vetro per vino, olio e aceto, spumante, birra, distillati, acqua e alimentare.', f"""
{briciole(('Interglass', ''), ('Settori', None))}
{titolo('Settori', 'Ogni prodotto chiede al vetro qualcosa di diverso: protezione dalla luce, resistenza alla pressione, trasparenza. Parti da quello che imbottigli.')}
<section class="mosaico cont">{''.join(f'<div class="mos"><div class="mos-m">{MEDIA[s]}</div><h2><a href="@/settori/{s}/">{n}</a></h2><p>{d}</p></div>' for s, n, d in SETTORI)}</section>
{chiusa('Più prodotti, un solo fornitore', 'Se imbottigli vino e olio, o birra e distillati, possiamo raccogliere tutto in una sola consegna.')}
""", 'settori')

# ------------------------------------------------------------------ impagliatura
fia = [F[i] for i in (24, 25, 26, 27, 28)]
PAGLIE = [('Naturale', 'none'), ('Rosso', '#C24A3C'), ('Bordeaux', '#8E3A4A'), ('Verde', '#6E9A58'), ('Blu', '#5C82B8'), ('Nero', '#5A5350')]
conf_f = ''.join(f'<div class="cf" data-f="{f["i"]}" style="--r:{misura(S, "b%02d.webp" % f["i"])[0]}/{misura(S, "b%02d.webp" % f["i"])[1]};--mm:{f["h"]}"{"" if f["cl"] == 100 else " hidden"}>{bottiglia(f)}<span class="cf-p" style="-webkit-mask-image:url(@/img/paglia{f["i"]}.webp);mask-image:url(@/img/paglia{f["i"]}.webp)"></span><span class="cf-m"></span></div>' for f in fia)
rad = lambda nome, voci, k=0: ''.join(f'<label class="chip"><input type="radio" name="{nome}" value="{v}"{" checked" if i == k else ""}><span>{x}{v}</span></label>' for i, (v, x) in enumerate(voci))
P('impagliatura/', 'Impagliatura di fiaschi e bottiglie, Interglass', 'Fiaschi toscani impagliati a mano e a macchina da 50 cl a 3 litri, con corda, paglia colorata e marchio a fuoco. Componi il tuo fiasco online.', f"""
{briciole(('Interglass', ''), ('Impagliatura', None))}
{titolo('Impagliatura', 'Il fiasco vestito di paglia è nato in Toscana settecento anni fa. Nel nostro reparto si fa ancora: a mano, a macchina e con le personalizzazioni che servono oggi.', '<p class="azioni"><a class="btn" href="#componi">Componi il tuo fiasco</a></p>')}
<div class="cont figura">{img(S, 'fiaschi.webp', 'Fiaschi, una dama e bottiglie rivestiti di paglia e corda', pigra=False)}</div>
{due(img(S, 'impagliatura-mano.webp', 'Una lavoratrice riveste di paglia un fiasco'), '<h2>Paglia, corda, mani</h2><p>La paglia protegge il vetro dagli urti e lo tiene in piedi: il fondo del fiasco è tondo e senza la sua base non starebbe dritto.</p><p>Rivestiamo i fiaschi a mano o a macchina, secondo la quantità e il risultato che vuoi. I formati sono sei: 50, 75, 100, 150, 200 e 300 cl.</p>')}
{due(img(S, 'impagliatura-linea.webp', 'Due persone al lavoro sulla linea di impagliatura'), '<h2>Corda semplice o corda lunga</h2><p>La corda chiude la paglia sotto il collo. Puoi averla semplice oppure lunga, secondo l’aspetto che vuoi dare al fiasco.</p><p>Con la corda rivestiamo anche bottiglie e dame per l’olio.</p>', True)}
<section class="comp" id="componi"><div class="cont"><h2>Componi il tuo fiasco</h2><p class="intro">Scegli misura, paglia e corda, prova il marchio a fuoco e mandaci la richiesta. L'anteprima è indicativa: colori e marchio si definiscono su un campione.</p>
<form class="comp-g" id="comp"><div class="comp-v"><div class="comp-s">{conf_f}</div></div>
<div class="comp-c">
<fieldset><legend>Capacità</legend>{''.join(f'<label class="chip"><input type="radio" name="Capacità" value="{cl(f["cl"])}" data-f="{f["i"]}"{" checked" if f["cl"] == 100 else ""}><span>{cl(f["cl"])}</span></label>' for f in fia)}<label class="chip"><input type="radio" name="Capacità" value="3 litri" data-f="28"><span>3 litri</span></label></fieldset>
<fieldset><legend>Lavorazione</legend>{rad('Lavorazione', [('A mano', ''), ('A macchina', '')])}</fieldset>
<fieldset><legend>Corda</legend>{rad('Corda', [('Semplice', ''), ('Lunga', '')])}</fieldset>
<fieldset><legend>Colore della paglia</legend>{''.join(f'<label class="chip"><input type="radio" name="Paglia" value="{n}" data-t="{t}"{" checked" if i == 0 else ""}><span><i style="--t:{"#DDBE85" if t == "none" else t}"></i>{n}</span></label>' for i, (n, t) in enumerate(PAGLIE))}</fieldset>
<p class="campo"><label for="marchio">Marchio a fuoco <span class="fac">fino a 12 lettere</span></label><input id="marchio" name="Marchio a fuoco" maxlength="12" autocomplete="off" placeholder="BOTTEGA"></p>
<p class="campo"><label for="quanti">Quantità indicativa <span class="fac">facoltativo</span></label><input id="quanti" name="Quantità" type="number" min="1" inputmode="numeric"></p>
<p class="azioni"><button class="btn" type="submit">Manda la richiesta</button><button type="button" class="btn vuoto" id="comp-l">Aggiungi alla lista campioni</button></p><p class="esito" role="status"></p></div></form></div></section>
<section class="trio cont"><figure>{img(S, 'marchio-fuoco.webp', 'Macchina che stampa a fuoco il marchio sulla paglia')}<figcaption><b>Marchio a fuoco</b> Nome o logo impressi direttamente sulla paglia.</figcaption></figure><figure>{img(S, 'rivestimento.webp', 'Mani con i guanti che rivestono un vaso con la corda')}<figcaption><b>Rivestimento in corda</b> Per bottiglie, vasi e dame, anche fuori misura.</figcaption></figure></section>
<section class="accanto"><div class="cont"><h2>I fiaschi a catalogo, in scala</h2></div>{scaffale(fia, 'medio')}</section>
{chiusa('Hai un’idea diversa?', 'Paglia di due colori, una corda particolare, un formato fuori catalogo: raccontacela e vediamo insieme come realizzarla.')}
""", 'impagliatura', classe='p-imp')

# ------------------------------------------------------------------ servizi
SV = {
    'riscelta': ('Riscelta', 'Ricontrolliamo le bottiglie una a una su una linea automatica con selezione visiva, e le riconfezioniamo pronte per l\'imbottigliamento.', video('linea', 'Bottiglie che scorrono su una linea'), [
        ('Quando serve', 'Dopo un lungo stoccaggio, quando un lotto ha mostrato difetti o quando vuoi una sicurezza in più prima di imbottigliare.'),
        ('Come funziona', 'Le bottiglie passano sulla linea, vengono controllate a vista e quelle con difetti sono scartate. Le altre tornano in un imballo nuovo.'),
        ('Lo standard', 'La riscelta rispetta gli standard di qualità richiesti dai maggiori produttori.')]),
    'confezionamento': ('Confezionamento e pallet', 'Prepariamo il vetro come serve alla tua linea: confezioni, pallet e imballi rifatti quando quelli di partenza non vanno bene.', img(S, 'magazzino.webp', 'Pallet di bottiglie nel magazzino', pigra=False), [
        ('Packaging', 'Confezioniamo bottiglie e contenitori secondo le tue indicazioni.'),
        ('Re-packaging', 'Togliamo il vetro dall\'imballo originale e lo rimettiamo in quello che ti serve.'),
        ('Ripallettizzazione', 'Rifacciamo i pallet quando altezza, base o numero di strati non sono adatti al tuo depallettizzatore o al tuo magazzino.')]),
    'personalizzazione': ('Personalizzazione', 'Il nostro personale tecnico e commerciale propone e sviluppa bottiglie nuove, oppure personalizza quelle che esistono già.', img(S, 'colli.webp', 'Colli di bottiglie di forme e colori diversi', pigra=False), [
        ('Un modello esistente', 'Si parte da una bottiglia a catalogo e si lavora su colore, finitura e seconde lavorazioni. È la strada più rapida.'),
        ('Una bottiglia nuova', 'Sviluppiamo insieme un contenitore pensato per il tuo prodotto, con le vetrerie con cui lavoriamo.'),
        ('Paglia e corda', 'Con l\'impagliatura il vetro si veste: paglia naturale o colorata, corda e marchio a fuoco.')]),
    'magazzino-e-consegne': ('Magazzino e consegne', 'Una distribuzione precisa e puntuale, che sa rispondere anche alle richieste urgenti in giornata.', img(S, 'piazzale.webp', 'Il piazzale di Interglass con i pallet di bottiglie', pigra=False), [
        ('La posizione', 'Siamo a Poggibonsi, tra il Chianti fiorentino e quello senese, vicino alle cantine e ai frantoi che serviamo.'),
        ('Igiene', 'Il vetro per alimenti va protetto anche da fermo. I magazzini hanno il monitoraggio degli insetti e la protezione perimetrale contro i roditori.'),
        ('Urgenze', 'Se la linea è ferma, chiamaci: quando il modello è disponibile organizziamo la consegna in giornata.')]),
}
for s, n, d in SERVIZI:
    t, intro, m, punti = SV[s]
    altri = ''.join(f'<li><a href="@/servizi/{a}/">{b}</a></li>' for a, b, _ in SERVIZI if a != s) + '<li><a href="@/impagliatura/">Impagliatura</a></li>'
    P(f'servizi/{s}/', f'{t}, Interglass', intro, f"""
{briciole(('Interglass', ''), ('Servizi', 'servizi/'), (n, None))}
{titolo(t, intro, f'<p class="azioni"><a class="btn" href="@/contatti/">Chiedi informazioni</a></p>')}
<div class="fascia">{m}</div>
<section class="punti cont">{''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a, b in punti)}</section>
<section class="altri cont"><h2>Altri servizi</h2><ul>{altri}</ul></section>
{chiusa('Parliamo del tuo lotto', 'Dicci modello, quantità e tempi. Ti rispondiamo con una proposta concreta.')}
""", 'servizi')
P('servizi/', 'Servizi per chi imbottiglia, Interglass', 'Riscelta automatica, confezionamento, ripallettizzazione, personalizzazione, magazzino e consegne anche urgenti.', f"""
{briciole(('Interglass', ''), ('Servizi', None))}
{titolo('Servizi', 'Vendere una bottiglia è la parte facile. Quello che fa la differenza è averla controllata, confezionata come serve e consegnata quando serve.')}
{''.join(due({'riscelta': img(S, 'linea-verdi.webp', 'Bottiglie verdi sulla linea'), 'confezionamento': img(S, 'magazzino.webp', 'Pallet nel magazzino'), 'personalizzazione': img(S, 'colli.webp', 'Colli di bottiglie di forme diverse'), 'magazzino-e-consegne': img(S, 'piazzale.webp', 'Il piazzale con i pallet')}[s], f'<h2>{n}</h2><p>{SV[s][1]}</p><p><a class="link" href="@/servizi/{s}/">Scopri il servizio</a></p>', i % 2 == 1) for i, (s, n, d) in enumerate(SERVIZI))}
{chiusa('Serve una lavorazione che non vedi qui?', 'Seconde lavorazioni e richieste particolari si valutano caso per caso.')}
""", 'servizi')

# ------------------------------------------------------------------ colori
conta = {k: sum(k in f['col'] for f in FORMATI) for k in COLORI}
P('colori/', 'I colori del vetro per bottiglie, Interglass', 'Bianco, mezzo bianco, foglia oro, olive, verde, verde uvag, verde antico, foglia morta e rosso bruno: come scegliere la tinta del vetro.', f"""
{briciole(('Interglass', ''), ('Colori del vetro', None))}
{titolo('Colori del vetro', 'La tinta decide quanta luce arriva al prodotto e come si presenta sullo scaffale. Lo schermo non basta per scegliere: chiedici un campione.')}
<section class="tinte-l">{''.join(f'<a href="@/catalogo/?colore={k}" style="--t:{t}" class="{"chiaro" if k in ("bianco", "mezzobianco") else ""}"><div class="cont"><h2>{n}</h2><p>{d}</p><span>{conta[k]} {"formati" if conta[k] != 1 else "formato"} a catalogo</span></div></a>' for k, (n, t, d) in COLORI.items())}</section>
<section class="punti cont"><div><h2>Se il prodotto teme la luce</h2><p>Olio, birra e vini da invecchiamento stanno meglio in tinte scure: verde uvag, verde antico, foglia morta, rosso bruno.</p></div><div><h2>Se il prodotto va visto</h2><p>Distillati, rosati, bianchi giovani e acqua si scelgono con gli occhi: bianco e mezzo bianco.</p></div><div><h2>Se conta il riciclo</h2><p>Il vetro si ricicla sempre, in ogni colore. Quello colorato può contenere più vetro recuperato di quello incolore.</p></div></section>
{chiusa('Vuoi vederli dal vivo?', 'Ti prepariamo i campioni dello stesso modello in tinte diverse.', 'Vai al catalogo', 'catalogo/')}
""", 'azienda')

# ------------------------------------------------------------------ guida
parti = [('Imboccatura', 'Il bordo superiore. Dal suo tipo dipende la chiusura: sughero, vite, corona o tappo versatore.', 3), ('Collo', 'Lungo o corto, cambia il modo in cui il liquido si versa e lo spazio per capsula e collarino.', 14), ('Spalla', 'Il raccordo tra collo e corpo. Alta e netta nella bordolese, morbida nella borgognotta.', 28), ('Corpo', 'La superficie per l\'etichetta. Più è dritto e regolare, più è facile etichettare.', 58), ('Fondo', 'Può essere piatto o rientrante. Il rientro irrobustisce la bottiglia ed è marcato negli spumanti.', 96)]
P('guida/', 'Guida alla scelta della bottiglia in vetro, Interglass', 'Le parti della bottiglia, le capacità, il peso del vetro e le domande da farsi prima di ordinare.', f"""
{briciole(('Interglass', ''), ('Guida alla scelta', None))}
{titolo('Guida alla scelta', 'Cinque parole per parlare la stessa lingua di chi il vetro lo fa, e cinque domande per arrivare alla bottiglia giusta.')}
<section class="anat cont"><div class="anat-f">{bottiglia(F[17], False)}{''.join(f'<i style="top:{y}%"><b>{n}</b></i>' for n, _, y in parti)}</div><dl>{''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d, _ in parti)}</dl></section>
<section class="punti cinque cont"><h2 class="tit">Prima di ordinare</h2>
<div><h3>Che cosa ci va dentro?</h3><p>Un liquido in pressione chiede vetro da spumante. Un olio chiede una tinta scura. Un distillato vuole trasparenza.</p></div>
<div><h3>Con che cosa la chiudi?</h3><p>Il tappo e l'imboccatura vanno scelti insieme. Se hai già una tappatrice, dicci quale.</p></div>
<div><h3>Come scorre sulla tua linea?</h3><p>Altezza e diametro devono passare sulla riempitrice e sull'etichettatrice. Le altezze sono in ogni scheda.</p></div>
<div><h3>Quanto deve pesare?</h3><p>Una bottiglia da 75 cl può pesare 360 o 750 grammi. Su mille bottiglie sono 390 chili di differenza da trasportare.</p></div>
<div><h3>Quante te ne servono, e quando?</h3><p>Quantità e tempi decidono se prendere un modello pronto, ordinarlo in vetreria o personalizzarlo.</p></div></section>
<section class="accanto"><div class="cont"><h2>Stessa capacità, forme diverse</h2><p>Otto bottiglie da 75 cl, da 293 a 326 mm.</p></div>{scaffale([F[i] for i in (10, 15, 23, 17, 3, 36, 21, 19)], 'medio')}</section>
{chiusa('Hai già le risposte?', 'Mandacele: ti proponiamo due o tre modelli e ti prepariamo i campioni.')}
""", 'azienda')

# ------------------------------------------------------------------ azienda
P('azienda/', 'Chi siamo, Interglass', 'Interglass distribuisce contenitori in vetro da Poggibonsi, tra il Chianti fiorentino e quello senese, con le maggiori vetrerie italiane ed estere.', f"""
{briciole(('Interglass', ''), ('Chi siamo', None))}
{titolo('Il vetro, da vicino', 'Distribuiamo contenitori in vetro delle maggiori vetrerie italiane ed estere, e gli accessori per l’imbottigliamento. Stiamo a Poggibonsi, dove vino e olio si fanno davvero.')}
<div class="fascia">{video('vigne', 'Vigneti e torri di San Gimignano')}</div>
{due(img(S, 'piazzale.webp', 'Il piazzale di Interglass'), '<h2>Precisi e puntuali</h2><p>Il nostro lavoro è far trovare il vetro giusto, nella quantità giusta, il giorno in cui serve. Per questo teniamo un magazzino ampio e gestiamo anche le urgenze in giornata.</p><p>Chi compra da noi trova una distribuzione comoda e una persona che conosce il suo prodotto.</p>')}
{due(img(S, 'bottiglie-verdi.webp', 'Bottiglie di vetro verde su un piano di legno'), '<h2>Tecnici e commerciali, insieme</h2><p>Proponiamo e sviluppiamo contenitori nuovi, o personalizziamo quelli che esistono. Il progetto passa dalla forma del vetro alla lavorazione finale, compresa l’impagliatura.</p><p><a class="link" href="@/servizi/personalizzazione/">Personalizzazione</a></p>', True)}
<section class="vetrerie"><div class="cont"><h2>Le vetrerie con cui lavoriamo</h2><ul><li>Zignago</li><li>Verallia</li><li>Vidrala</li><li>Vetri Speciali</li></ul></div></section>
{due(img(S, 'impagliatura-linea.webp', 'Il reparto di impagliatura'), '<h2>Un mestiere toscano</h2><p>Accanto alla distribuzione c’è un reparto che riveste di paglia fiaschi e bottiglie. È una lavorazione rara, e la facciamo con mani esperte e macchine dedicate.</p><p><a class="link" href="@/impagliatura/">Impagliatura</a></p>')}
{chiusa('Passa a trovarci', IND + '. Prima di venire chiamaci, così ti prepariamo i campioni.', 'Contatti e indicazioni', 'contatti/')}
""", 'azienda')

P('sostenibilita/', 'Sostenibilità, Interglass', 'Impianti alimentati con il fotovoltaico, vetro riciclabile, magazzini protetti senza sprechi.', f"""
{briciole(('Interglass', ''), ('Sostenibilità', None))}
{titolo('Sostenibilità', 'Il vetro è già un buon punto di partenza: si ricicla sempre e non perde qualità. Noi lavoriamo su quello che gli sta intorno.')}
<div class="fascia">{img(S, 'linea-verdi.webp', 'Bottiglie verdi sulla linea', pigra=False)}</div>
<section class="punti cont"><div><h2>Energia dal sole</h2><p>Gli impianti di movimentazione, lavorazione e riscelta sono alimentati dal nostro impianto fotovoltaico.</p></div>
<div><h2>Bottiglie recuperate</h2><p>Con la riscelta un lotto fermo o dubbio torna utilizzabile: si scartano solo i pezzi difettosi, non tutto il pallet.</p></div>
<div><h2>Meno vetro, stesso vino</h2><p>A catalogo ci sono modelli alleggeriti. La bordolese Ecovà da 75 cl pesa 360 g, la Mirage Light 100 g meno della Mirage.</p></div></section>
<section class="calc"><div class="cont"><div><h2>Quanto pesa la tua scelta?</h2><p>Confronta due bottiglie da 75 cl e guarda quanto vetro in meno viaggia ogni anno.</p></div>
<form id="calc"><p class="campo"><label for="ca">Bottiglia di oggi</label><select id="ca">{''.join(f'<option value="{f["g"]}"{" selected" if f["i"] == 4 else ""}>{f["nome"]}, {f["g"]} g</option>' for f in sorted((f for f in FORMATI if f["cl"] == 75 and f["fam"] in ("Bordolesi", "Borgognotte", "Spumanti")), key=lambda f: -f["g"]))}</select></p>
<p class="campo"><label for="cb">Alternativa</label><select id="cb">{''.join(f'<option value="{f["g"]}"{" selected" if f["i"] == 10 else ""}>{f["nome"]}, {f["g"]} g</option>' for f in sorted((f for f in FORMATI if f["cl"] == 75 and f["fam"] in ("Bordolesi", "Borgognotte", "Spumanti")), key=lambda f: f["g"]))}</select></p>
<p class="campo"><label for="cq">Bottiglie all'anno</label><input id="cq" type="number" min="100" step="100" value="20000" inputmode="numeric"></p>
<output id="cr" for="ca cb cq"></output></form></div></section>
{chiusa('Vuoi alleggerire la tua bottiglia?', 'Ti prepariamo un confronto fra il modello che usi e quelli più leggeri che possiamo fornire.')}
""", 'azienda')

DOM = [
    ('Vendete anche piccole quantità?', 'Dipende dal modello e dalla disponibilità in magazzino. Scrivici il prodotto e la quantità, ti diciamo subito che cosa è possibile.'),
    ('Posso avere dei campioni?', 'Sì. Metti i modelli nella <a href="@/lista-campioni/">lista campioni</a> dal catalogo e mandacela: ti ricontattiamo per la preparazione.'),
    ('Consegnate in giornata?', 'Gestiamo richieste urgenti anche in giornata, quando il modello è disponibile e la destinazione lo permette. Per le urgenze è meglio telefonare.'),
    ('Il catalogo online è completo?', 'No, è un estratto. Lavoriamo con le maggiori vetrerie italiane ed estere, quindi possiamo fornire anche modelli che qui non vedi.'),
    ('Fornite tappi e accessori?', 'Sì, forniamo accessori per l\'imbottigliamento insieme al vetro.'),
    ('Che cos\'è la riscelta?', 'È un nuovo controllo delle bottiglie già prodotte. Passano su una linea automatica, si scartano quelle con difetti e si riconfezionano le altre. <a href="@/servizi/riscelta/">Leggi come funziona</a>.'),
    ('Potete impagliare bottiglie nostre?', 'Rivestiamo fiaschi, bottiglie e dame, a mano o a macchina. Mandaci una foto e le misure del contenitore.'),
    ('Potete rifare i pallet?', 'Sì, ripallettizziamo e riconfezioniamo il vetro secondo le misure della tua linea.'),
]
P('domande/', 'Domande frequenti, Interglass', 'Campioni, quantità, consegne urgenti, riscelta, impagliatura: le risposte alle domande più comuni.', f"""
{briciole(('Interglass', ''), ('Domande frequenti', None))}
{titolo('Domande frequenti')}
<section class="cont stretto">{domande(DOM)}</section>
{chiusa('Non c’è la tua domanda?', 'Scrivici o chiama in orario di ufficio.')}
""", 'azienda', ld=[ld_domande(DOM)])

# ------------------------------------------------------------------ contatti e lista
P('contatti/', 'Contatti, Interglass a Poggibonsi', f'Interglass srl, {IND}. Telefono {TEL}, email {MAIL}.', f"""
{briciole(('Interglass', ''), ('Contatti', None))}
{titolo('Contatti')}
<section class="cont contatti"><div class="cont-d">
<p class="grande"><a href="tel:{TELH}">{TEL}</a></p><p class="grande"><a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Dove siamo</h2><p>Interglass srl<br>Via dei Gelsi 32<br>53036 Poggibonsi (SI)</p><p><a class="link" href="{MAPPA}" target="_blank" rel="noopener">Apri in Google Maps</a></p>
<h2>Prima di scrivere</h2><p>Se sai già quali modelli ti interessano, usa la <a href="@/lista-campioni/">lista campioni</a>. Per le urgenze telefona.</p></div>
{modulo(MAIL, 'Richiesta dal sito', [campo('Nome e cognome', 'Nome e cognome', obbl=True, autoc='name'), campo('Azienda', 'Azienda', autoc='organization'), campo('Email', 'Email', 'email', True, 'email'), campo('Telefono', 'Telefono', 'tel', autoc='tel'), campo('Prodotto', 'Che cosa imbottigli', opzioni=[n for _, n, _ in SETTORI] + ['Altro'], obbl=True), campo('Quantità', 'Quantità indicativa'), campo('Messaggio', 'Messaggio', righe=6, obbl=True)], 'Manda il messaggio')}</section>
<div class="fascia">{img(S, 'piazzale.webp', 'Il piazzale di Interglass con i pallet di bottiglie')}</div>
""", 'contatti')
P('lista-campioni/', 'Lista campioni, Interglass', 'Raccogli i modelli che ti interessano e chiedi i campioni con un solo messaggio.', f"""
{briciole(('Interglass', ''), ('Lista campioni', None))}
{titolo('Lista campioni', 'Raccogli qui i modelli che vuoi toccare con mano e mandaci una sola richiesta. La lista resta su questo dispositivo finché non la svuoti.')}
<section class="cont lista"><div><ul id="lista"></ul><div id="lista-0" class="vuoto-c"><h2>La lista è vuota</h2><p>Apri una bottiglia dal catalogo, scegli capacità e colore e premi “Aggiungi alla lista campioni”.</p><p><a class="btn" href="@/catalogo/">Vai al catalogo</a></p></div></div>
{modulo(MAIL, 'Richiesta campioni dal sito', [campo('Nome e cognome', 'Nome e cognome', obbl=True, autoc='name'), campo('Azienda', 'Azienda', obbl=True, autoc='organization'), campo('Email', 'Email', 'email', True, 'email'), campo('Telefono', 'Telefono', 'tel', autoc='tel'), campo('Indirizzo per la spedizione', 'Indirizzo per la spedizione', autoc='street-address', largo=True), campo('Note', 'Note', righe=4)], 'Chiedi i campioni')}</section>
""", 'lista')

# ------------------------------------------------------------------ pagine legali
P('privacy/', 'Informativa privacy, Interglass', 'Come Interglass tratta i dati di chi scrive dal sito.', f"""
{briciole(('Interglass', ''), ('Privacy', None))}{titolo('Informativa privacy')}
<section class="cont testo"><p>Informativa ai sensi dell'articolo 13 del Regolamento (UE) 2016/679.</p>
<h2>Titolare del trattamento</h2><p>Interglass srl, {IND}. Email <a href="mailto:{MAIL}">{MAIL}</a>, telefono {TEL}.</p>
<h2>Quali dati</h2><p>I moduli del sito preparano un messaggio nel tuo programma di posta. I dati che scrivi arrivano a Interglass solo quando invii l'email: nome, azienda, recapiti e contenuto della richiesta. Il sito non li registra.</p>
<h2>Perché e su quale base</h2><p>Per rispondere alla richiesta e preparare campioni o preventivi. La base è l'esecuzione di misure precontrattuali chieste da te.</p>
<h2>Per quanto tempo</h2><p>Per il tempo necessario a gestire la richiesta e, se nasce un rapporto commerciale, per i termini previsti dalla legge.</p>
<h2>Dati sul tuo dispositivo</h2><p>La lista campioni e la scelta sulle animazioni restano nella memoria del browser e non vengono trasmesse. Puoi cancellarle svuotando la lista o i dati del sito.</p>
<h2>I tuoi diritti</h2><p>Puoi chiedere accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento scrivendo al titolare. Puoi presentare reclamo al Garante per la protezione dei dati personali.</p>
<p class="nota">Testo da verificare con il consulente privacy dell'azienda prima della pubblicazione definitiva.</p></section>""")
P('cookie/', 'Cookie, Interglass', 'Quali cookie usa il sito Interglass e che cosa resta salvato nel browser.', f"""
{briciole(('Interglass', ''), ('Cookie', None))}{titolo('Cookie')}
<section class="cont testo"><p>Questo sito non usa cookie di profilazione né strumenti di statistica, quindi non mostra un banner.</p>
<h2>Memoria del browser</h2><p>Salviamo sul tuo dispositivo soltanto la lista campioni e la preferenza sulle animazioni.</p>
<h2>Caratteri tipografici</h2><p>I caratteri arrivano dai server di Google Fonts, che ricevono l'indirizzo IP del dispositivo per consegnare i file.</p></section>""")
P('trasparenza/', 'Informazioni ex L. 124/2017, Interglass', 'Obblighi di trasparenza sugli aiuti di Stato ricevuti da Interglass srl.', f"""
{briciole(('Interglass', ''), ('Aiuti di Stato', None))}{titolo('Aiuti di Stato')}
<section class="cont testo"><p>Informazioni ai sensi dell'articolo 1, comma 125, della legge 4 agosto 2017, n. 124.</p><p>Gli aiuti di Stato ricevuti dall'impresa sono pubblicati nel Registro nazionale degli aiuti di Stato, nella sezione trasparenza.</p><p><a class="link" href="https://www.rna.gov.it/trasparenza/aiuti" target="_blank" rel="noopener">Apri il Registro nazionale degli aiuti</a></p></section>""")
P('note/', 'Note sui materiali, Interglass', 'Da dove vengono testi, foto e video di questa proposta di sito.', f"""
{briciole(('Interglass', ''), ('Note sui materiali', None))}{titolo('Note sui materiali')}
<section class="cont testo"><p>Questa è una proposta di nuovo sito, non il sito ufficiale di Interglass srl.</p>
<h2>Foto e dati</h2><p>Foto delle bottiglie, misure e pesi provengono dal sito attuale dell'azienda, con i testi riscritti. Le altezze sono riportate in scala. Le anteprime dei fiaschi sono indicative.</p>
<h2>Video</h2><p>I video mostrano ambienti e lavorazioni del settore, non i reparti di Interglass. Provengono da Pexels (26925477, 27110508, 38806067, 14527415) e Mixkit (52407, 51562), con licenza che ne permette l'uso.</p></section>""")

S.pulisci()
print(len(S.pagine), 'pagine in interglass/')
