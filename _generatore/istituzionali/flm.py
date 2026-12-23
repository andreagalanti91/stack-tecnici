"""F.L.M Tech: genera flm-tech/ (italiano) e flm-tech/en/ (inglese). Vedi orsi-flm.md per le fonti e i dati da confermare."""
import json
import random
import re
from math import cos, pi, sin
from urllib.parse import quote

from base import FRECCIA, QUI, RADICE, Sito
from macchine import FAMIGLIE, GRUPPI, MACCHINE, SETTORI

DIR = RADICE / 'flm-tech'
PAGINE = {'home': ('', ''), 'macchine': ('macchine', 'machines')}
PAGINE.update({f'macchine:{k}': (f'macchine/{k}', f'machines/{k}') for k in MACCHINE})
PAGINE.update({'settori': ('settori', 'industries'), 'tecnologia': ('tecnologia', 'technology'), 'assistenza': ('assistenza', 'service'),
               'azienda': ('azienda', 'company'), 'news': ('news', 'news'), 'contatti': ('contatti', 'contacts'), 'privacy': ('privacy', 'privacy')})
ETICHETTE = {'home': ('Home', 'Home'), 'macchine': ('Macchine', 'Machines'), 'settori': ('Settori', 'Industries'), 'tecnologia': ('Tecnologia', 'Technology'),
             'assistenza': ('Assistenza', 'Service'), 'azienda': ('Azienda', 'Company'), 'news': ('News e fiere', 'News and fairs'), 'contatti': ('Contatti', 'Contacts'), 'privacy': ('Privacy', 'Privacy')}
ETICHETTE.update({f'macchine:{k}': (m['nome'],) * 2 for k, m in MACCHINE.items()})
MENU = ['macchine', 'settori', 'tecnologia', 'assistenza', 'azienda', 'news']
TEL, TEL_L, MOB, MOB_L = '+39 055 807 1681', '+390558071681', '+39 348 650 0501', '+393486500501'
MAPPA = 'https://www.google.com/maps/search/?api=1&query=Via+Alberto+Burri+16+Barberino+Tavarnelle'
SEGNO = '<path fill="#ca171e" d="M4.8,82.6s8.6-34.4,49.5-45.7l2-14.5s-31.8,10.6-43.9,33.2c0,0-8.5,11.8-7.5,27.1M3.7,68.1S11.9,33.1,56.5,19.9l2.4-16.3S24.1,16,10.7,38.9c0,0-8.7,13.5-7,29.1M18.9,20.9c4.5,0,8.2-3.5,8.2-7.9s-3.7-7.9-8.2-7.9-8.2,3.5-8.2,7.9,3.7,7.9,8.2,7.9"/>'
ICONA = quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 0 88 88">{SEGNO}</svg>')

s = Sito('flm-tech', 'F.L.M Tech', ETICHETTE, PAGINE, MENU, 'https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..700&amp;display=swap', ICONA, '#ffffff', 'flm')
t = s.t


def i(): return 0 if s.lang == 'it' else 1


def num(v):
    """Numero con il separatore delle migliaia della lingua, da 1000 in su."""
    return f'{v:,}'.replace(',', '.') if s.lang == 'it' else f'{v:,}'


def v(testo):
    """Valore tecnico: i dati sono scritti all'italiana, in inglese si scambiano punto e virgola."""
    testo = testo if isinstance(testo, str) else testo[i()]
    if s.lang == 'en':
        testo = re.sub(r'(\d)\.(\d{3})', r'\1§\2', testo)
        testo = re.sub(r'(\d),(\d)', r'\1.\2', testo).replace('§', ',')
    return testo


def corsa(m):
    x = m['x']
    return num(x[0]) if len(x) == 1 else ' / '.join(num(a) for a in x) if len(x) < 4 else t(f'da {num(x[0])} a {num(x[-1])}', f'{num(x[0])} to {num(x[-1])}')


def assi(m): return f'{m["assi"]} {t("assi", "axes")}' if m['assi'] else t('Universale, da lastra', 'Universal, from plate')


def pagina(titolo, descrizione, corpo, og='m-derby.webp', script='', dati=None):
    azienda = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'F.L.M-Tech S.r.l.', 'telephone': TEL, 'email': 'info@flmtech.it', 'vatID': 'IT03980770543',
               'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Alberto Burri 16', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}}
    lista = lambda c: ''.join(f'<li><a href="{s.link(k)}">{s.etichetta(k)}</a></li>' for k in c)
    mm = [f'macchine:{k}' for k in MACCHINE]
    return s.testa(titolo, descrizione, og, dati or (azienda if s.pagina in ('home', 'contatti') else None)) + f'''
<body>
<a class="salta" href="#contenuto">{t('Vai al contenuto', 'Skip to content')}</a>
<header class="nav"><a class="logo" href="{s.link('home')}"><img src="{s.file('img/logo.png')}" width="428" height="205" alt="F.L.M Tech, {t('pagina iniziale', 'home page')}"></a>
<nav aria-label="{t('Principale', 'Main')}">{s.voci(MENU)}</nav>
{s.cambio_lingua()}{s.bottone('contatti', t('Richiedi un’offerta', 'Request a quote'))}
<button class="apri" type="button" aria-expanded="false" aria-controls="pannello" aria-label="Menu"><i></i></button></header>
<div class="pannello" id="pannello" hidden>{s.voci(['home'] + MENU)}{s.bottone('contatti', t('Richiedi un’offerta', 'Request a quote'))}</div>
<main id="contenuto"><div class="w stampa"><img src="{s.file('img/logo.png')}" width="428" height="205" alt="" loading="lazy">F.L.M-Tech S.r.l., Via Alberto Burri 16, 50028 Barberino Tavarnelle (FI). {TEL}, commerciale@flmtech.it</div>{corpo}</main>
<footer class="piede"><div class="w"><div>
<div><img class="logo2" src="{s.file('img/logo-bianco.png')}" width="311" height="141" alt="F.L.M Tech" loading="lazy"><p>{t('Centri di lavoro a 3, 4 e 5 assi. Barberino Tavarnelle, Firenze.', '3, 4 and 5-axis machining centres. Barberino Tavarnelle, Florence, Italy.')}</p></div>
<div class="doppia"><h2>{t('Macchine', 'Machines')}</h2><ul>{lista(mm)}</ul></div>
<div><h2>{t('Azienda', 'Company')}</h2><ul>{lista(MENU[1:] + ['contatti'])}</ul></div>
<div><h2>{t('Sede operativa', 'Operating site')}</h2><ul><li><a href="{MAPPA}" rel="noopener">Via Alberto Burri 16<br>50028 Barberino Tavarnelle (FI)</a></li><li><a href="tel:{TEL_L}">{TEL}</a></li><li><a href="mailto:info@flmtech.it">info@flmtech.it</a></li></ul></div></div>
<div class="fondo"><p>F.L.M-Tech S.r.l. {t('Sede legale: Via dei Marchegiani, Deruta (PG). P.IVA', 'Registered office: Via dei Marchegiani, Deruta (PG), Italy. VAT no.')} 03980770543. {t('Foto e video di lavorazione sono immagini illustrative; le foto delle macchine sono di F.L.M Tech.', 'Machining photos and videos are illustrative; machine photos are by F.L.M Tech.')}</p><p><a href="{s.link('privacy')}">Privacy</a></p></div>
</div></footer>
{script}
</body>
</html>
'''


def apre(h1, intro):
    return f'<section class="apre"><div class="w"><h1>{h1}</h1><p class="guida">{intro}</p></div></section>'


def foto_mac(k, alt=None, sub=False):
    return s.img('m-' + MACCHINE[k]['foto'][0], alt if alt is not None else f'F.L.M Tech {MACCHINE[k]["nome"]}', subito=sub)


def scheda(k, classe=''):
    m = MACCHINE[k]
    return f'<a class="{classe}" href="{s.link("macchine:" + k)}">{foto_mac(k, "")}<h3>{m["nome"]}</h3><p>{m["breve"][i()]}</p><p class="misura">X {corsa(m)} mm</p></a>'


def scala():
    righe = ''
    for k, m in sorted(MACCHINE.items(), key=lambda a: a[1]['x'][-1]):
        mx = m['x'][-1]
        passi = ''.join(f'<i class="passo" style="width:{a / 90:.3f}%"></i>' for a in m['x'][:-1])
        testo = f'{corsa(m)} mm'
        largo = mx > 8000
        righe += f'<li><a href="{s.link("macchine:" + k)}"><b>{m["nome"]}</b><span class="corsa"><i style="width:{mx / 90:.3f}%;opacity:1"></i>{passi}<em{" class='dentro'" if largo else ""} style="left:{mx / 90:.3f}%">{num(mx) + " mm" if largo else f"<span class='lungo'>{testo}</span><span class='corto'>{num(mx)} mm</span>"}</em></span></a></li>'
    tacche = ''.join(f'<span>{num(a * 1000)}</span>' for a in range(1, 10))
    return f'<div class="scala"><div class="tacche" aria-hidden="true">{tacche}</div><ul>{righe}</ul></div>'


def chiusura(titolo, testo, m=''):
    coda = f'?m={m}#richiesta' if m else '#richiesta'
    return f'''<section class="scuro nostampa"><div class="w due"><div class="a7 sp"><h2>{titolo}</h2><p class="guida">{testo}</p><div class="gruppo">{s.bottone('contatti', t('Richiedi un’offerta', 'Request a quote'), coda=coda)}{s.bottone('assistenza', t('Assistenza', 'Service'), 'b2')}</div></div>
<div class="da8"><a class="tel" href="tel:{TEL_L}">{TEL}</a><p><a class="lk" href="mailto:commerciale@flmtech.it">commerciale@flmtech.it</a></p></div></div></section>'''


def cerca():
    c = lambda n, l, seg: f'<div><label for="c{n}">{l}</label><input id="c{n}" name="{n}" type="number" min="0" inputmode="numeric" placeholder="{t("es.", "e.g.")} {seg}"></div>'
    return f'''<form class="cerca" action="{s.link('macchine')}#trova"><div>{t('Il tuo pezzo ci sta?', 'Will your part fit?')}</div>{c('x', t('Lungo, mm', 'Length, mm'), '1200')}{c('y', t('Largo, mm', 'Width, mm'), '600')}{c('z', t('Alto, mm', 'Height, mm'), '400')}<button type="submit" class="bt">{t('Trova la macchina', 'Find the machine')}</button></form>'''


# ------------------------------------------------------------------ pagine
def home():
    vetrina = ''
    for k, g in (('jazz-r', 1), ('studio-800', 1), ('derby', 0), ('dominus-big', 0), ('vf81', 0)):
        vetrina += scheda(k, 'g' if g else '')
    sett = ''.join(f'<li><a href="{s.link("settori", "#" + k)}">{s.img(d[1], "", "(max-width:640px) 100vw, 33vw")}<h3>{d[0][i()]}</h3></a></li>' for k, d in SETTORI.items())
    return pagina(t('F.L.M Tech | Centri di lavoro a 3, 4 e 5 assi', 'F.L.M Tech | 3, 4 and 5-axis machining centres'),
        t('F.L.M Tech costruisce centri di lavoro a 3, 4 e 5 assi a Barberino Tavarnelle, Firenze. Corse X da 650 a 9000 mm: trova la macchina adatta al tuo pezzo.', 'F.L.M Tech builds 3, 4 and 5-axis machining centres near Florence, Italy. X travels from 650 to 9000 mm: find the machine for your part.'), f'''
<section class="eroe">{s.video('foratura', t('Punta che fora l’acciaio sotto il getto di refrigerante', 'Drill cutting steel under a jet of coolant'), subito=True, xl=True)}
<div class="testo"><div class="w"><h1>{t('Centri di lavoro da 650 a 9000 mm', 'Machining centres from 650 to 9000 mm')}</h1><p class="guida">{t('Undici macchine a 3, 4 e 5 assi, progettate e costruite in Toscana.', 'Eleven machines with 3, 4 and 5 axes, designed and built in Tuscany.')}</p>{cerca()}</div></div></section>

<section><div class="w"><div class="testata"><h2>{t('Tutta la gamma, nella sua misura', 'The whole range, to its true length')}</h2><p class="guida">{t('Ogni barra è lunga quanto la corsa X della macchina. I segni bianchi indicano le versioni intermedie.', 'Each bar is as long as the X travel of the machine. White marks show the shorter versions.')}</p></div>{scala()}</div></section>

<section class="stretta"><div class="w"><div class="testata"><h2>{t('Cinque famiglie', 'Five families')}</h2><div>{s.freccia('macchine', t('Confronta tutte le macchine', 'Compare all machines'), '#confronto')}</div></div><div class="fam">{vetrina}</div></div></section>

<section class="piena">{s.video('testa', t('Testa di fresatura al lavoro su una piastra di acciaio', 'Milling head at work on a steel plate'))}</section>

<section class="scuro"><div class="w due"><div class="a5 sp"><h2>{t('Un guscio d’acciaio, un cuore minerale', 'A steel shell, a mineral core')}</h2><p class="guida">{t('Le strutture DMP® riempiono l’acciaio con un composito minerale. La macchina vibra meno, scalda meno e resta uguale negli anni.', 'DMP® structures fill the steel with a mineral composite. The machine vibrates less, heats up less and stays the same over the years.')}</p>{s.freccia('tecnologia', t('Come sono costruite', 'How they are built'))}</div><div class="da7">{schema_dmp()}</div></div></section>

<section><div class="w"><div class="testata"><h2>{t('Dal reattore alla fibbia', 'From jet engines to buckles')}</h2><p class="guida">{t('Sei settori, esigenze opposte. Per ognuno abbiamo indicato le macchine da cui partire.', 'Six industries, opposite needs. For each one we suggest which machines to start from.')}</p></div><ul class="sett">{sett}</ul></div></section>

<section class="grigio"><div class="w due"><div class="vid-w a7">{s.video('magazzino', t('Magazzino utensili di un centro di lavoro', 'Tool magazine of a machining centre')).replace('class="vid"', 'class="vid r169"')}</div>
<div class="da8 sp"><h2>{t('Macchina ferma?', 'Machine down?')}</h2><p>{t('Prepara modello, matricola e codice di allarme: con questi tre dati l’assistenza capisce subito da dove cominciare.', 'Have model, serial number and alarm code ready: with these three details our service team knows straight away where to start.')}</p>{s.bottone('assistenza', t('Chiedi assistenza', 'Request service'))}</div></div></section>

<section><div class="w due"><figure class="a6">{s.img('sede', t('La sede F.L.M Tech a Barberino Tavarnelle vista dall’alto', 'The F.L.M Tech building in Barberino Tavarnelle from above'), '(max-width:900px) 100vw, 48vw')}</figure><div class="da8 sp"><h2>{t('A Barberino Tavarnelle, tra Firenze e Siena', 'In Barberino Tavarnelle, between Florence and Siena')}</h2><p>{t('Qui c’è la nostra sede operativa. Chiamaci per venire a vedere le macchine.', 'This is our operating site. Call us to come and see the machines.')}</p>{s.freccia('azienda', t('Conosci l’azienda', 'About the company'))}</div></div></section>
''' + chiusura(t('Parti dal pezzo, non dalla macchina', 'Start from the part, not the machine'), t('Mandaci un disegno o le misure del pezzo più grande che lavori: ti rispondiamo con la configurazione adatta.', 'Send us a drawing or the size of the largest part you machine: we will reply with a suitable configuration.')))


def schema_dmp():
    """Sezione illustrativa di una struttura riempita: disegno di principio, non un particolare costruttivo."""
    r = random.Random(7)
    grani = ''
    for _ in range(330):
        x, y, d = r.uniform(74, 546), r.uniform(74, 266), r.choice((2.2, 3, 4.4, 6.5, 9))
        if (x - 215) ** 2 + (y - 170) ** 2 < 58 ** 2 or (x - 405) ** 2 + (y - 170) ** 2 < 58 ** 2:
            continue
        lati = r.randint(5, 7)
        g = r.uniform(0, 6)
        p = ' '.join(f'{x + d * r.uniform(.75, 1.1) * cos(g + 2 * pi * a / lati):.1f},{y + d * r.uniform(.75, 1.1) * sin(g + 2 * pi * a / lati):.1f}' for a in range(lati))
        grani += f'<polygon points="{p}" fill="{r.choice(("#8f979e", "#a7aeb4", "#737c84", "#bcc2c7"))}"/>'
    return f'''<svg class="schema" viewBox="0 0 620 380" role="img" aria-label="{t('Sezione di principio: guscio in acciaio riempito di composito minerale', 'Schematic section: steel shell filled with mineral composite')}"><path fill="#4d555c" d="M60 60h500v220H60z"/>{grani}<path fill="none" stroke="#e9ecee" stroke-width="16" d="M58 58h504v224H58z"/><g fill="#1b1e22" stroke="#e9ecee" stroke-width="10"><circle cx="215" cy="170" r="50"/><circle cx="405" cy="170" r="50"/></g><path fill="#e9ecee" d="M120 26h70v28h-70zM430 26h70v28h-70z"/><g stroke="#ff5a55" stroke-width="2" fill="none"><path d="M88 282v46M310 200v128M155 40v0"/></g><circle cx="310" cy="200" r="5" fill="#ff5a55"/><circle cx="88" cy="282" r="5" fill="#ff5a55"/><text x="60" y="354">{t('Guscio in acciaio', 'Steel shell')}</text><text x="310" y="354">{t('Composito minerale', 'Mineral composite')}</text></svg>'''


def macchine():
    gruppi = ''
    for f, d in FAMIGLIE.items():
        ks = [k for k, m in MACCHINE.items() if m['fam'] == f]
        cl = {1: 'solo', 2: 'g'}.get(len(ks), '')
        gruppi += f'<section class="stretta" id="{f}"><div class="w"><div class="testata"><h2>{d[i()]}</h2><p class="guida">{d[2 + i()]}</p></div><div class="fam">{"".join(scheda(k, cl) for k in ks)}</div></div></section>'
    dati = [dict(id=k, x=m['x'], y=m['y'], appoggi=[{**{a: b for a, b in p.items() if a != 'n'}, 'n': p['n'][i()]} for p in m['appoggi']]) for k, m in MACCHINE.items()]
    esiti = ''.join(f'<li data-m="{k}">{foto_mac(k, "")}<div><h3>{m["nome"]}</h3><p class="perche"></p><p>X {corsa(m)} · Y {num(m["y"])} · Z {num(m["z"])} mm</p></div><a class="lk" href="{s.link("macchine:" + k)}" aria-label="{m["nome"]}, {t("scheda", "details")}">{t("Scheda", "Details")}{FRECCIA}</a></li>' for k, m in MACCHINE.items())
    col = [('X, mm', lambda m: (m['x'][-1], corsa(m))), ('Y, mm', lambda m: (m['y'], num(m['y']))), ('Z, mm', lambda m: (m['z'], num(m['z']) + (f' ({num(m["zopt"])})' if m.get('zopt') else ''))),
           (t('Rapidi, m/min', 'Rapids, m/min'), lambda m: (int(m['rapidi'].split()[0]), m['rapidi'])), (t('Carico tavola', 'Table load'), lambda m: (0, m['carico'].replace('1000', num(1000)).replace('1500', num(1500)).replace('2500', num(2500)).replace('4000', num(4000)) or '–')),
           (t('Attacco', 'Taper'), lambda m: (0, m['cono'])), (t('Giri/min', 'Rpm'), lambda m: (m['rpm'], num(m['rpm']))), (t('Potenza, kW', 'Power, kW'), lambda m: (m['kw'], v(str(m['kw']).replace('.', ',')))), (t('Coppia, Nm', 'Torque, Nm'), lambda m: (m['nm'], v(str(m['nm']).replace('.', ',')))),
           (t('Utensili', 'Tools'), lambda m: (m['utensili'] or 0, str(m['utensili'] or '–')))]
    ordinabili = {0, 1, 2, 3, 6, 7, 8, 9}
    testa = ''.join(f'<th scope="col">{f"<button type=\"button\">{n}</button>" if a in ordinabili else n}</th>' for a, (n, _) in enumerate(col))
    righe = ''
    for k, m in MACCHINE.items():
        celle = ''.join(f'<td data-v="{f(m)[0]}">{f(m)[1]}</td>' for _, f in col)
        righe += f'<tr><th scope="row"><label><input type="checkbox" aria-label="{t("Seleziona", "Select")} {m["nome"]}"><a href="{s.link("macchine:" + k)}">{m["nome"]}</a></label></th>{celle}</tr>'
    c = lambda n, l: f'<div class="campo"><label for="{n}">{l}</label><input id="{n}" name="{n}" type="number" min="0" inputmode="decimal"></div>'
    seg = ''.join(f'<label><input class="sr" type="radio" name="assi" value="{a}"{" checked" if a == 3 else ""}><span>{a}</span></label>' for a in (3, 4, 5))
    return pagina(t('Macchine: la gamma completa', 'Machines: the full range'), t('Undici centri di lavoro F.L.M Tech a 3, 4 e 5 assi. Trova la macchina dalle misure del pezzo, confronta corse, mandrini e carichi.', 'Eleven F.L.M Tech machining centres with 3, 4 and 5 axes. Find the machine from your part size, compare travels, spindles and loads.'),
        apre(t('Undici macchine, dal pezzo piccolo ai nove metri', 'Eleven machines, from small parts to nine metres'), t('Cerca per misura del pezzo, sfoglia le famiglie oppure metti le macchine una accanto all’altra.', 'Search by part size, browse the families or put the machines side by side.')) + f'''
<section class="grigio" id="trova"><div class="w trova"><form id="trova-form"><h2 class="tutto">{t('Il tuo pezzo ci sta?', 'Will your part fit?')}</h2>{c('x', t('Lungo, mm', 'Length, mm'))}{c('y', t('Largo, mm', 'Width, mm'))}{c('z', t('Alto, mm', 'Height, mm'))}<div class="campo tutto"><label for="kg">{t('Peso, kg (se lo conosci)', 'Weight, kg (if known)')}</label><input id="kg" name="kg" type="number" min="0" inputmode="decimal"></div>
<fieldset class="campo tutto"><legend class="et">{t('Assi che ti servono', 'Axes you need')}</legend><div class="segm" style="margin-top:7px">{seg}</div></fieldset>
<p class="tutto" style="color:var(--testo2)">{t('Il calcolo usa corse, piano tavola e portata. Attrezzature e lunghezza utensile riducono lo spazio: la verifica finale la facciamo insieme.', 'The check uses travels, table surface and load. Fixtures and tool length take up room: we do the final check together.')}</p><p class="tutto"><a class="bt" id="trova-chiedi" href="{s.link('contatti')}">{t('Invia queste misure', 'Send these sizes')}</a></p></form>
<div><p class="contati" role="status" aria-live="polite"></p><ul class="esiti">{esiti}</ul></div></div></section>
<div style="height:var(--sez)"></div>{gruppi}
<section class="stretta" id="confronto"><div class="w"><div class="testata"><h2>{t('Una accanto all’altra', 'Side by side')}</h2><p>{t('Premi il titolo di una colonna per ordinare. Spunta due o più macchine per vedere solo quelle. Dove ci sono più versioni è indicato il valore più alto.', 'Press a column title to sort. Tick two or more machines to see only those. Where there are several versions the highest value is shown.')}</p></div>
<div class="scorri" tabindex="0" role="region" aria-label="{t('Tabella di confronto', 'Comparison table')}"><table class="tab confronto"><thead><tr><th scope="col">{t('Macchina', 'Machine')}</th>{testa}</tr></thead><tbody>{righe}</tbody></table></div>
<div class="gruppo nostampa" style="margin-top:26px"><button type="button" class="bt" id="solo" disabled>{t('Mostra solo le selezionate', 'Show selected only')}</button><button type="button" class="bt" id="tutte" hidden>{t('Mostra tutte', 'Show all')}</button><button type="button" class="bt b2" data-stampa>{t('Stampa la tabella', 'Print the table')}</button></div></div></section>
''' + chiusura(t('Indeciso tra due macchine?', 'Torn between two machines?'), t('Spesso decide il pezzo più scomodo, non il più grande. Raccontacelo.', 'Often the most awkward part decides, not the largest. Tell us about it.')), 'm-dominus.webp', f'<script type="application/json" id="dati">{json.dumps(dati, ensure_ascii=False)}</script>')


def volume(m):
    """Area di lavoro in assonometria, in scala, con una persona alta 1,75 m (o un righello per le macchine da lastra)."""
    X, Y, Z = m['x'][-1], m['y'], m.get('zopt') or m['z']
    cx, cy = .866, .5   # assi a 30 gradi
    larg = X * cx + Y * cx
    k = min(700 / larg, 420 / (Z + (X + Y) * cy))
    P = lambda x, y, z: (x * cx * k + (Y - y) * -cx * k + Y * cx * k, x * cy * k + (Y - y) * cy * k - z * k)
    pt = lambda *a: '{:.1f} {:.1f}'.format(*P(*a))
    passo = 500 if X > 1200 else 100
    linee = ''
    for x in range(0, X + 1, passo): linee += f'M{pt(x, 0, 0)}L{pt(x, Y, 0)}M{pt(x, Y, 0)}L{pt(x, Y, Z)}'
    for y in range(0, Y + 1, passo): linee += f'M{pt(0, y, 0)}L{pt(X, y, 0)}M{pt(0, y, 0)}L{pt(0, y, Z)}'
    for z in range(0, Z + 1, passo): linee += f'M{pt(0, 0, z)}L{pt(0, Y, z)}L{pt(X, Y, z)}'
    fronte = f'M{pt(0, 0, 0)}L{pt(X, 0, 0)}L{pt(X, Y, 0)}L{pt(X, Y, Z)}L{pt(0, Y, Z)}L{pt(0, 0, Z)}ZM{pt(0, 0, Z)}L{pt(X, 0, Z)}L{pt(X, Y, Z)}M{pt(X, 0, Z)}L{pt(X, 0, 0)}'
    tutti = [P(a, b, c) for a in (0, X) for b in (0, Y) for c in (0, Z)]
    x0, x1, y0, y1 = min(a for a, _ in tutti), max(a for a, _ in tutti), min(b for _, b in tutti), max(b for _, b in tutti)
    xa, ya = P(X / 2, 0, 0); xb, yb = P(X, Y / 2, 0); xc, yc = P(0, 0, Z / 2)
    persona = ''
    if X >= 1500:
        h = 1750 * k
        px, py = x0 + h * .1, y1
        u = h / 175
        persona = f'<g transform="translate({px:.1f} {py:.1f}) scale({u:.4f})" fill="#5c656d"><circle cx="0" cy="-163" r="11.5"/><path d="M-13-148h26c8 0 12 5 13 12l5 48c1 7-8 9-9 2l-6-38-1 124H2V-74h-4V0h-13l-1-124-6 38c-1 7-10 5-9-2l5-48c1-7 5-12 13-12z"/></g>'
        x0 = min(x0, px - 30 * u); y1 = max(y1, py)
    mg = 74
    return f'''<svg class="volume" viewBox="{x0 - mg:.0f} {y0 - 14:.0f} {x1 - x0 + 2 * mg:.0f} {y1 - y0 + 50:.0f}" role="img" aria-label="{t('Area di lavoro', 'Work envelope')}: X {num(X)}, Y {num(Y)}, Z {num(Z)} mm"><path d="{linee}" fill="none" stroke="#c3c9ce" stroke-width="1"/><path d="{fronte}" fill="rgb(192 21 28/.07)" stroke="#c0151c" stroke-width="2.4" stroke-linejoin="round"/>
<text x="{xa - 12:.0f}" y="{ya + 32:.0f}" text-anchor="end">X {num(X)}</text><text x="{xb + 14:.0f}" y="{yb + 22:.0f}">Y {num(Y)}</text><text x="{xc - 12:.0f}" y="{yc + 6:.0f}" text-anchor="end">Z {num(Z)}</text>{persona}</svg>'''


def macchina(k):
    m = MACCHINE[k]
    nome = m.get('titolo', m['nome'])
    gr = [(('Corse e avanzamenti', 'Travels and feeds'),
           [(('Asse X', 'X axis'), corsa(m) + ' mm'), (('Asse Y', 'Y axis'), num(m['y']) + ' mm'), (('Asse Z', 'Z axis'), num(m['z']) + ' mm' + (t(f' (opzione {num(m["zopt"])})', f' ({num(m["zopt"])} optional)') if m.get('zopt') else ''))]
           + ([(('Naso mandrino, tavola', 'Spindle nose to table'), m['naso'] + ' mm')] if m['naso'] else [])
           + [(('Rapidi', 'Rapids'), m['rapidi'] + ' m/min'), (('Avanzamento in lavoro', 'Cutting feed'), ('30' if m['fam'] == 'vf' else '20') + ' m/min')])]
    if k == 'dominus':
        gr[0][1][2] = (('Asse Z, testa verticale / orizzontale', 'Z axis, vertical / horizontal head'), f'{num(1000)} / {num(1100)} mm')
    gr += [GRUPPI[g] for g in m['gruppi'] if g != 'corse']
    if m['peso']:
        gr.append((('Macchina', 'Machine'), [(('Peso totale', 'Total weight'), num(m['peso']) + ' kg')]))
    prime = {id(gr[0])}
    schede = ''
    for g in gr:
        righe = ''.join(f'<tr><th scope="row">{a if isinstance(a, str) else a[i()]}</th><td>{b if id(g) in prime else v(b)}</td></tr>' for a, b in g[1])
        schede += f'<section><h3>{g[0][i()]}</h3><table class="tab"><tbody>{righe}</tbody></table></section>'
    chiave = [(t('Corsa X', 'X travel'), corsa(m) + ' mm'), (t('Assi', 'Axes'), m['assi'] or t('Da lastra', 'From plate')), (t('Mandrino', 'Spindle'), f'{num(m["rpm"])} rpm'),
              (t('Carico tavola', 'Table load'), m['carico'].replace('1000', num(1000)).replace('1500', num(1500)).replace('2500', num(2500)).replace('4000', num(4000))) if m['carico'] else (t('Potenza', 'Power'), v(str(m['kw']).replace('.', ',')) + ' kW')]
    seconda = f'<figure class="foto">{s.img("m-" + m["foto"][1], t(f"{nome} con le porte aperte", f"{nome} with the doors open"))}</figure>' if len(m['foto']) > 1 else ''
    nota = f'<p style="color:var(--testo2);margin-top:12px">{t("In foto una Derby: la EX9 riprende lo stesso progetto con l’asse X più lungo.", "Photo shows a Derby: the EX9 follows the same design with a longer X axis.")}</p>' if k == 'derby-ex9' else ''
    dmp = f'<section class="scuro"><div class="w due"><div class="a5 sp"><h2>{t("Struttura DMP®", "DMP® structure")}</h2><p class="guida">{t("Un guscio in acciaio riempito di composito minerale al posto del solo elettrosaldato, della ghisa o del granito. Meno vibrazioni sull’utensile e meno calore sul pezzo.", "A steel shell filled with mineral composite, in place of plain welded steel, cast iron or granite. Less vibration at the tool and less heat in the part.")}</p>{s.freccia("tecnologia", t("Come funziona", "How it works"))}</div><div class="da7">{schema_dmp()}</div></div></section>' if m.get('dmp') else ''
    vicine = [x for x in MACCHINE if x != k and MACCHINE[x]['fam'] == m['fam']]
    vicine += [x for x in sorted(MACCHINE, key=lambda a: abs(MACCHINE[a]['x'][-1] - m['x'][-1])) if x != k and x not in vicine and MACCHINE[x]['fam'] != 'vf']
    prod = {'@context': 'https://schema.org', '@type': 'Product', 'name': f'F.L.M Tech {nome}', 'category': 'CNC machining centre', 'description': m['breve'][i()], 'brand': {'@type': 'Brand', 'name': 'F.L.M Tech'}}
    chips = ''.join(f'<a href="{s.link("settori", "#" + a)}">{SETTORI[a][0][i()]}</a>' for a in m['sett'])
    return pagina(f'{nome}: {t("centro di lavoro", "machining centre")} {assi(m).lower() if m["assi"] else t("da lastra", "for plates")}', f'{nome}. {m["breve"][i()]} X {corsa(m)}, Y {num(m["y"])}, Z {num(m["z"])} mm.', f'''
<section class="mac"><div class="w"><nav class="su" aria-label="{t('Percorso', 'Breadcrumb')}"><a href="{s.link('macchine')}">{t('Macchine', 'Machines')}</a><a href="{s.link('macchine', '#' + m['fam'])}">{FAMIGLIE[m['fam']][i()]}</a></nav>
<div class="due"><div class="a5 sp"><h1>{nome}</h1><p class="guida">{m['breve'][i()]}</p><div class="gruppo nostampa">{s.bottone('contatti', t('Richiedi un’offerta', 'Request a quote'), coda=f'?m={k}#richiesta')}<button type="button" class="bt b2" data-stampa>{t('Stampa la scheda', 'Print the data sheet')}</button></div></div>
<div class="da6"><figure class="foto">{foto_mac(k, sub=True)}</figure>{nota}</div></div></div></section>
<section class="stretta" style="padding-bottom:0"><div class="w"><dl class="chiave">{''.join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in chiave)}</dl></div></section>
<section><div class="w due"><div class="a6 sp"><p class="guida">{m['testo'][0][i()]}</p><p>{m['testo'][1][i()]}</p><div class="chip" style="margin-top:28px">{chips}</div></div><div class="da7">{volume(m)}<p style="color:var(--testo2);margin-top:14px">{t('Area di lavoro in scala.', 'Work envelope to scale.')} {t('La persona è alta 1,75 m.', 'The person is 1.75 m tall.') if m['x'][-1] >= 1500 else t('La griglia ha il passo di 100 mm.', 'The grid pitch is 100 mm.')}</p></div></div></section>
{f'<section class="stretta nostampa"><div class="w">{seconda}</div></section>' if seconda else ''}
<section class="stretta"><div class="w"><div class="testata"><h2>{t('Dati tecnici', 'Technical data')}</h2><p>{t('Valori di riferimento della configurazione standard e delle opzioni indicate. Fa fede l’offerta.', 'Reference values for the standard configuration and the options shown. The quotation prevails.')}</p></div><div class="schede">{schede}</div></div></section>
{dmp}
<section class="nostampa"><div class="w"><div class="testata"><h2>{t('Le più vicine', 'Closest alternatives')}</h2><div>{s.freccia('macchine', t('Confronta tutta la gamma', 'Compare the whole range'), '#confronto')}</div></div><div class="fam vicine">{''.join(scheda(a) for a in vicine[:3])}</div></div></section>
''' + chiusura(t(f'Vuoi vedere {nome} sul tuo pezzo?', f'Want to see {nome} on your part?'), t('Inviaci disegno, materiale e quantità. Da lì si capisce in fretta se è la macchina giusta.', 'Send us drawing, material and quantity. That quickly tells us whether it is the right machine.'), k), f'm-{m["foto"][0]}.webp', dati=prod)


def settori():
    corpo = ''
    for n, (k, (nome, foto, testo)) in enumerate(SETTORI.items()):
        ks = [a for a, m in MACCHINE.items() if k in m['sett']]
        chips = ''.join(f'<a href="{s.link("macchine:" + a)}">{MACCHINE[a]["nome"]}</a>' for a in ks)
        f = f'<figure class="{"a7" if n % 2 == 0 else "da6"} prima">{s.img(foto, "", "(max-width:900px) 100vw, 56vw", "r43")}</figure>'
        x = f'<div class="{"da8" if n % 2 == 0 else "a5"} sp"><h2>{nome[i()]}</h2><p class="guida">{testo[i()]}</p><h3>{t("Da dove partire", "Where to start")}</h3><div class="chip">{chips}</div></div>'
        corpo += f'<section{" class='stretta'" if n else ""} id="{k}"><div class="w due">{f + x if n % 2 == 0 else x + f}</div></section>'
        if n == 2:
            corpo += f'<section class="piena">{s.video("spianatura", t("Spianatura di un particolare in acciaio", "Face milling of a steel part"))}</section><div style="height:var(--sez)"></div>'
    return pagina(t('Settori', 'Industries'), t('Aerospazio, energia, navale, stampi, meccanica generale, moda: quali centri di lavoro F.L.M Tech scegliere per ogni settore.', 'Aerospace, energy, marine, moulds, general engineering, fashion: which F.L.M Tech machining centres to choose for each industry.'),
        apre(t('Ogni settore chiede una macchina diversa', 'Every industry asks for a different machine'), t('Corsa, coppia, velocità, numero di facce: cambia l’ordine delle priorità. Ecco il nostro.', 'Travel, torque, speed, number of faces: the order of priorities changes. Here is ours.')) + corpo
        + chiusura(t('Il tuo settore non è in elenco?', 'Your industry is not listed?'), t('Contano il pezzo e il materiale. Descrivili in due righe.', 'What matters is the part and the material. Describe them in two lines.')), 'turbina.webp')


def tecnologia():
    van = [(t('Stabilità dinamica', 'Dynamic stability'), t('La massa del composito tiene ferma la struttura quando gli assi accelerano.', 'The mass of the composite keeps the structure still when the axes accelerate.')),
           (t('Forma costante nel tempo', 'Constant shape over time'), t('Il riempimento non si deforma: la geometria resta quella del collaudo.', 'The filling does not deform: the geometry stays as it was at acceptance.')),
           (t('Meno vibrazioni', 'Less vibration'), t('Meno tremolio nella zona di contatto dell’utensile, quindi superfici migliori.', 'Less chatter where the tool meets the part, so better surfaces.')),
           (t('Meno calore', 'Less heat'), t('Si genera meno calore tra utensile e pezzo, e la misura ne guadagna.', 'Less heat is generated between tool and part, which helps accuracy.'))]
    ass = [('3', t('Tre assi', 'Three axes'), t('X, Y e Z. Il pezzo resta fermo sulla tavola: è la soluzione più diretta per piani, cave e forature.', 'X, Y and Z. The part stays still on the table: the most direct solution for faces, slots and drilling.')),
           ('4', t('Quattro assi', 'Four axes'), t('Si aggiunge la testa che si inclina fino a ±120 gradi. Si lavorano fianchi e piani obliqui senza riprendere il pezzo.', 'A head that tilts up to ±120 degrees is added. You machine sides and inclined planes without re-clamping.')),
           ('5', t('Cinque assi', 'Five axes'), t('Con la tavola che ruota l’utensile raggiunge cinque facce in un solo piazzamento, anche in continuo.', 'With a rotating table the tool reaches five faces in a single set-up, also in continuous motion.'))]
    opz = [t('Encoder assoluti', 'Absolute encoders'), t('Righe ottiche', 'Optical scales'), t('Refrigerante ad alta pressione, 20, 40 o 60 bar', 'High-pressure coolant, 20, 40 or 60 bar'), t('Elettromandrini da 16.000 giri ISO40 o 24.000 giri HSK63', 'Electrospindles, 16,000 rpm ISO40 or 24,000 rpm HSK63'), t('Magazzini utensili da 60 a 120 posti', 'Tool magazines from 60 to 120 positions'), t('Tastatori per pezzo e utensile', 'Probing for part and tool'), t('Contropunta', 'Tailstock'), t('Sistemi pallet e asservimento robot', 'Pallet systems and robot loading')]
    mont = f'''<svg class="schema" viewBox="0 0 640 360" role="img" aria-label="{t('Montante mobile: il pezzo resta fermo e la colonna si sposta', 'Travelling column: the part stays still and the column moves')}"><path fill="#8b949b" d="M30 290h580v34H30z"/><path fill="#c9ced2" d="M30 262h580v28H30z"/><path fill="#5c656d" d="M250 210h210v52H250z"/><g fill="#15181b"><path d="M96 34h84v228H96z"/><path d="M180 92h92v54h-92z"/><path d="M236 146h28v40h-28z"/></g><path fill="#c0151c" d="M245 186h10v24h-10z"/><g fill="none" stroke="#c0151c" stroke-width="3"><path d="M196 60h230M412 50l16 10-16 10M212 50l-16 10 16 10"/></g><text x="438" y="66">X</text><text x="30" y="352">{t('Basamento e tavola fissi', 'Fixed base and table')}</text><text x="470" y="240">{t('Pezzo', 'Part')}</text></svg>'''
    return pagina(t('Tecnologia', 'Technology'), t('Strutture DMP® riempite di composito minerale, montante mobile, guide a rulli, testa basculante e tavola rotante: come sono costruite le macchine F.L.M Tech.', 'DMP® structures filled with mineral composite, travelling column, roller guides, tilting head and rotary table: how F.L.M Tech machines are built.'),
        apre(t('Come è fatta una macchina che non si muove dove non deve', 'How to build a machine that moves only where it should'), t('Struttura, guide, assi e controllo. Quattro scelte che si vedono sul pezzo finito.', 'Structure, guides, axes and control. Four choices you can see on the finished part.')) + f'''
<section class="piena">{s.video('fresatura', t('Fresa che lavora un blocco di acciaio', 'End mill machining a steel block'), m=False)}</section>
<section><div class="w due"><div class="a6 sp"><h2>{t('Struttura DMP®', 'DMP® structure')}</h2><p class="guida">{t('Un guscio esterno in acciaio, riempito in tutto o in parte con un agglomerato minerale.', 'An outer steel shell, fully or partly filled with a mineral aggregate.')}</p><p>{t('È un’alternativa all’elettrosaldato, alla ghisa e al granito. La miscela è studiata per le caratteristiche meccaniche che servono a una macchina utensile. La trovi sulle Jazz e sulla Kreos; anche la Derby ha un basamento monolitico in minerale legato.', 'It is an alternative to welded steel, cast iron and granite. The mix is designed for the mechanical properties a machine tool needs. You find it on the Jazz models and the Kreos; the Derby also has a monolithic mineral-composite base.')}</p></div><div class="da7" style="background:var(--scuro);color:#fff;padding:clamp(16px,2.4vw,40px);border-radius:var(--raggio)">{schema_dmp()}</div></div>
<div class="w" style="margin-top:clamp(36px,4vw,64px)"><ul class="righe">{''.join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in van)}</ul></div></section>
<section class="grigio"><div class="w due"><div class="a6">{mont}</div><div class="da8 sp"><h2>{t('Il montante si sposta, il pezzo no', 'The column moves, the part does not')}</h2><p>{t('Su Kreos e Derby il carro porta il montante, il magazzino utensili e il braccio di scambio. Il pezzo resta appoggiato su un basamento monolitico che non chiede fondazioni complesse. Così anche un pezzo lungo e pesante non viene mai accelerato.', 'On Kreos and Derby the carriage moves the column, the tool magazine and the exchange arm. The part rests on a monolithic base that needs no complex foundations. Even a long, heavy part is never accelerated.')}</p><p>{t('I tre assi scorrono su guide a ricircolo di rulli.', 'All three axes run on recirculating roller guides.')}</p><div class="chip"><a href="{s.link('macchine:kreos')}">Kreos</a><a href="{s.link('macchine:derby')}">Derby</a><a href="{s.link('macchine:derby-ex9')}">Derby EX9</a></div></div></div></section>
<section><div class="w"><div class="testata"><h2>{t('Tre, quattro o cinque assi', 'Three, four or five axes')}</h2><p>{t('Molte macchine della gamma nascono a tre assi e si completano secondo il lavoro.', 'Many machines in the range start with three axes and are completed to suit the work.')}</p></div><ul class="righe">{''.join(f"<li><h3>{b}</h3><p>{c}</p></li>" for _, b, c in ass)}</ul></div></section>
<section class="stretta"><div class="w due"><figure class="a6">{s.img('utensili', t('Frese e punte montate sui portautensili', 'Mills and drills mounted on tool holders'), '(max-width:900px) 100vw, 48vw', 'r43')}</figure><div class="da7 sp"><h2>{t('Opzioni per la gamma Jazz', 'Options for the Jazz range')}</h2><ul class="spunte">{''.join(f'<li class="spunta" style="cursor:auto">{o}</li>' for o in opz)}</ul></div></div></section>
<section class="stretta"><div class="w due"><div class="a5 sp"><h2>{t('Controllo numerico a scelta', 'Your choice of CNC')}</h2><p>{t('Heidenhain, Siemens e Fanuc: gli operatori continuano a lavorare con il linguaggio che conoscono. La disponibilità per modello è indicata nella scheda di ogni macchina.', 'Heidenhain, Siemens and Fanuc: your operators keep working in the language they know. Availability for each model is shown in its data sheet.')}</p>{s.freccia('macchine', t('Vai alle macchine', 'Go to the machines'))}</div><figure class="da7">{s.img('refrigerante', t('Punta che lavora sotto il refrigerante', 'Drill working under coolant'), '(max-width:900px) 100vw, 48vw', 'r43')}</figure></div></section>
''' + chiusura(t('Hai una lavorazione difficile?', 'Have a difficult job?'), t('Le soluzioni speciali nascono dal confronto tra i nostri tecnici e i tuoi.', 'Special solutions come from our engineers talking with yours.')), 'refrigerante.webp')


def campo(ident, etichetta, controllo, nota='', errore=False, classe=''):
    n = f'<small>{nota}</small>' if nota else ''
    e = f'<span class="errore" id="{ident}-e" role="alert"></span>' if errore else ''
    return f'<div class="campo {classe}"><label for="{ident}">{etichetta}</label>{n}{controllo}{e}</div>'


def scelta_macchina(prima):
    return f'<select id="macchina" name="macchina"><option value="">{prima}</option>' + ''.join(f'<option value="{k}">{m["nome"]}</option>' for k, m in MACCHINE.items()) + '</select>'


def assistenza():
    prima = [t('Modello e numero di matricola, dalla targhetta della macchina', 'Model and serial number, from the machine plate'), t('Codice e testo dell’allarme, meglio con una foto dello schermo', 'Alarm code and text, ideally with a photo of the screen'), t('Cosa stava facendo la macchina quando si è fermata', 'What the machine was doing when it stopped'), t('Ultimi interventi o cambi di programma', 'Recent repairs or program changes'), t('Pressione dell’aria, livello di olio e refrigerante', 'Air pressure, oil and coolant levels'), t('Nome e telefono di chi è davanti alla macchina', 'Name and phone number of the person at the machine')]
    form = f'''<form class="modulo" data-mail="assistenza@flmtech.it" data-oggetto="{t('Richiesta di assistenza', 'Service request')}">
{campo('macchina', t('Macchina', 'Machine'), scelta_macchina(t('Scegli il modello', 'Choose the model')))}{campo('matricola', t('Matricola', 'Serial number'), '<input type="text" id="matricola" name="matricola">')}
{campo('stato', t('Situazione', 'Status'), f'<select id="stato" name="stato"><option>{t("Macchina ferma", "Machine stopped")}</option><option>{t("Lavora con problemi", "Running with problems")}</option><option>{t("Manutenzione programmata", "Planned maintenance")}</option><option>{t("Ricambi", "Spare parts")}</option></select>')}{campo('allarme', t('Codice di allarme', 'Alarm code'), '<input type="text" id="allarme" name="allarme">')}
{campo('messaggio', t('Cosa succede', 'What is happening'), '<textarea id="messaggio" name="messaggio" required></textarea>', '', True, 'tutto')}
{campo('nome', t('Nome e azienda', 'Name and company'), '<input type="text" id="nome" name="nome" autocomplete="name" required>', '', True)}{campo('tel', t('Telefono', 'Phone'), '<input id="tel" name="tel" type="tel" autocomplete="tel" required>', '', True)}
<div class="tutto"><button type="submit" class="bt">{t('Prepara l’email all’assistenza', 'Prepare the email to service')}</button></div><div class="esito"></div></form>'''
    return pagina(t('Assistenza e ricambi', 'Service and spare parts'), t('Assistenza tecnica F.L.M Tech: telefono, email e cosa preparare prima di chiamare per far ripartire la macchina.', 'F.L.M Tech technical service: phone, email and what to prepare before you call to get the machine running again.'),
        f'''<section class="apre"><div class="w"><h1>{t('Facciamo ripartire la macchina', 'Let’s get the machine running')}</h1><div><a class="tel" href="tel:{TEL_L}">{TEL}</a><p><a class="lk" href="mailto:assistenza@flmtech.it">assistenza@flmtech.it</a></p></div></div></section>
<section class="piena">{s.video('magazzino', t('Magazzino utensili di un centro di lavoro', 'Tool magazine of a machining centre'))}</section>
<section><div class="w due"><div class="a5 sp alto"><h2>{t('Prima di chiamare', 'Before you call')}</h2><p class="guida">{t('Spunta quello che hai già pronto. Bastano cinque minuti e la telefonata diventa molto più corta.', 'Tick what you already have. It takes five minutes and makes the call much shorter.')}</p><button type="button" class="bt b2 nostampa" data-stampa>{t('Stampa la lista', 'Print the list')}</button></div><ul class="da7 spunte">{''.join(f'<li><label class="spunta"><input type="checkbox">{p}</label></li>' for p in prima)}</ul></div></section>
<section class="grigio" id="richiesta"><div class="w due"><div class="a5 sp alto"><h2>{t('Scrivi all’assistenza', 'Write to service')}</h2><p>{t('Il modulo prepara l’email con i dati in ordine. Puoi aggiungere foto e video prima di inviarla.', 'The form prepares an email with the details in order. You can add photos and videos before sending.')}</p></div><div class="da7">{form}</div></div></section>
<section class="nostampa"><div class="w"><div class="testata"><h2>{t('Non solo guasti', 'Not only breakdowns')}</h2></div><ul class="righe"><li><h3>{t('Prima dell’acquisto', 'Before you buy')}</h3><p>{t('Valutiamo insieme pezzo, attrezzatura e configurazione della macchina.', 'We look together at part, fixture and machine configuration.')}</p></li><li><h3>{t('Ricambi', 'Spare parts')}</h3><p>{t('Indica matricola e particolare, anche con una foto: la richiesta arriva al reparto giusto.', 'Give the serial number and the part, even with a photo: the request reaches the right department.')}</p></li><li><h3>{t('Manutenzione', 'Maintenance')}</h3><p>{t('Programma l’intervento nei giorni in cui la macchina può fermarsi.', 'Schedule the work on days when the machine can stop.')}</p></li></ul></div></section>''', 'refrigerante.webp')


def azienda():
    rep = [(t('Informazioni generali', 'General information'), 'info'), (t('Commerciale', 'Sales'), 'commerciale'), (t('Assistenza', 'Service'), 'assistenza'), (t('Ufficio tecnico', 'Technical department'), 'produzione'), (t('Ufficio acquisti', 'Purchasing'), 'ufficio.acquisti'), (t('Amministrazione', 'Administration'), 'amministrazione')]
    return pagina(t('Azienda', 'Company'), t('F.L.M-Tech S.r.l. progetta e costruisce centri di lavoro a Barberino Tavarnelle, tra Firenze e Siena.', 'F.L.M-Tech S.r.l. designs and builds machining centres in Barberino Tavarnelle, between Florence and Siena.'),
        apre(t('Costruiamo macchine utensili in Toscana', 'We build machine tools in Tuscany'), t('Progettazione, montaggio e collaudo di centri di lavoro a 3, 4 e 5 assi, con componenti in gran parte italiani.', 'Design, assembly and testing of 3, 4 and 5-axis machining centres, with mostly Italian components.')) + f'''
<section class="piena">{s.img('capannone', t('Capannone industriale luminoso', 'Bright industrial hall'), subito=True)}</section>
<section><div class="w due"><div class="a6 sp"><h2>{t('Una squadra giovane, una macchina alla volta', 'A young team, one machine at a time')}</h2></div><div class="da7 sp"><p class="guida">{t('Seguiamo ogni macchina dal progetto al collaudo. Le nostre persone controllano ogni fase dell’assemblaggio e restano a disposizione prima e dopo la vendita.', 'We follow every machine from design to testing. Our people check each stage of assembly and stay available before and after the sale.')}</p><p>{t('L’obiettivo è dare prestazioni alte a un prezzo corretto. Per questo la configurazione si adatta al cliente: corsa, testa, tavola, mandrino, controllo numerico e automazione.', 'The aim is high performance at a fair price. That is why the configuration adapts to the customer: travel, head, table, spindle, CNC and automation.')}</p></div></div></section>
<section class="stretta"><div class="w due"><figure class="a7">{s.img('sede', t('La sede F.L.M Tech a Barberino Tavarnelle vista dall’alto', 'The F.L.M Tech building in Barberino Tavarnelle from above'), '(max-width:900px) 100vw, 56vw')}</figure><div class="da8 sp"><h2>{t('Dove lavoriamo', 'Where we work')}</h2><p>{t('La sede operativa è in Via Alberto Burri 16, nella zona industriale di Barberino Tavarnelle, tra Firenze e Siena.', 'Our operating site is at Via Alberto Burri 16, in the industrial area of Barberino Tavarnelle, between Florence and Siena.')}</p><a class="lk" href="{MAPPA}" rel="noopener">{t('Apri la mappa', 'Open the map')}{FRECCIA}</a></div></div></section>
<section class="grigio"><div class="w due"><div class="a5 sp alto"><h2>{t('A chi scrivere', 'Who to write to')}</h2><p>{t('Ogni reparto ha il suo indirizzo. Così la richiesta arriva subito a chi può rispondere.', 'Each department has its own address, so your request reaches the right people at once.')}</p></div><ul class="righe da7">{''.join(f'<li><h3>{a}</h3><p><a href="mailto:{b}@flmtech.it">{b}@flmtech.it</a></p></li>' for a, b in rep)}</ul></div></section>
<section id="lavora"><div class="w due"><div class="a5 sp"><h2>{t('Lavora con noi', 'Work with us')}</h2><p class="guida">{t('Se le macchine utensili sono il tuo mestiere, mandaci la tua candidatura spontanea.', 'If machine tools are your trade, send us your application.')}</p><a class="bt" href="mailto:info@flmtech.it?subject={quote(t('Candidatura spontanea', 'Job application'))}">{t('Invia la candidatura', 'Send your application')}</a></div><figure class="da7">{s.img('albero', t('Albero meccanico lavorato', 'Machined shaft'), '(max-width:900px) 100vw, 48vw', 'r43')}</figure></div></section>
<section class="stretta"><div class="w"><div class="testata"><h2>{t('Dati della società', 'Company details')}</h2></div><table class="tab"><tbody><tr><th scope="row">{t('Ragione sociale', 'Company name')}</th><td>F.L.M-Tech S.r.l.</td></tr><tr><th scope="row">{t('Sede operativa', 'Operating site')}</th><td>Via Alberto Burri 16, 50028 Barberino Tavarnelle (FI)</td></tr><tr><th scope="row">{t('Sede legale', 'Registered office')}</th><td>Via dei Marchegiani, Deruta (PG)</td></tr><tr><th scope="row">{t('Partita IVA', 'VAT number')}</th><td>IT 03980770543</td></tr></tbody></table></div></section>
''' + chiusura(t('Vieni a vedere le macchine', 'Come and see the machines'), t('Chiamaci per fissare una visita in sede.', 'Call us to arrange a visit.')), 'sede.webp')


def news():
    return pagina(t('News e fiere', 'News and fairs'), t('Le fiere e le novità di F.L.M Tech: MECSPE Bologna e gli strumenti del nuovo sito.', 'F.L.M Tech fairs and news: MECSPE Bologna and the tools on the new website.'),
        apre(t('News e fiere', 'News and fairs'), t('Dove ci hai incontrato e cosa c’è di nuovo.', 'Where you met us and what is new.')) + f'''
<section class="stretta"><div class="w due"><figure class="a7">{s.img('mecspe', 'MECSPE, BolognaFiere, 4-6 March 2026', '(max-width:900px) 100vw, 56vw')}</figure><article class="da8 sp"><h2>MECSPE 2026</h2><p class="guida">{t('BolognaFiere, dal 4 al 6 marzo 2026. Padiglione 19, stand E-46.', 'BolognaFiere, 4 to 6 March 2026. Pavilion 19, stand E-46.')}</p><p>{t('Alla fiera internazionale dell’industria manifatturiera abbiamo presentato i nostri centri di lavoro. Se ci siamo parlati lì e vuoi riprendere il discorso, scrivi al commerciale.', 'At the international fair for the manufacturing industry we presented our machining centres. If we met there and you want to pick up the conversation, write to our sales team.')}</p><a class="lk" href="mailto:commerciale@flmtech.it">commerciale@flmtech.it</a></article></div></section>
<section class="grigio"><div class="w"><div class="testata"><h2>{t('Nuovo sul sito', 'New on the website')}</h2></div><div class="fam"><a href="{s.link('macchine', '#trova')}" style="background:#fff"><h3>{t('Il tuo pezzo ci sta?', 'Will your part fit?')}</h3><p>{t('Inserisci misure, peso e assi: vedi quali macchine sono adatte.', 'Enter size, weight and axes: see which machines are suitable.')}</p></a><a href="{s.link('macchine', '#confronto')}" style="background:#fff"><h3>{t('Confronto della gamma', 'Range comparison')}</h3><p>{t('Tutte le macchine in una tabella da ordinare e stampare.', 'All machines in one table you can sort and print.')}</p></a><a href="{s.link('assistenza')}" style="background:#fff"><h3>{t('Lista per l’assistenza', 'Service checklist')}</h3><p>{t('Cosa preparare prima di chiamare, da stampare e tenere a bordo macchina.', 'What to prepare before calling, to print and keep by the machine.')}</p></a></div></div></section>
''' + chiusura(t('Vuoi vedere una macchina dal vivo?', 'Want to see a machine in person?'), t('Non serve aspettare la prossima fiera: chiamaci e fissiamo una visita.', 'No need to wait for the next fair: call us and we will arrange a visit.')), 'mecspe.webp')


def contatti():
    rep = [('commerciale', t('Offerta per una macchina', 'Quote for a machine')), ('assistenza', t('Assistenza e ricambi', 'Service and spare parts')), ('produzione', t('Domanda tecnica', 'Technical question')), ('ufficio.acquisti', t('Proposta di fornitura', 'Supplier proposal')), ('amministrazione', t('Amministrazione', 'Administration')), ('info', t('Altro', 'Something else'))]
    sel = '<select id="reparto" name="reparto" data-destinatario>' + ''.join(f'<option value="{a}" data-mail="{a}@flmtech.it">{b}</option>' for a, b in rep) + '</select>'
    form = f'''<form class="modulo" data-mail="commerciale@flmtech.it" data-oggetto="{t('Richiesta dal sito', 'Enquiry from the website')}">
{campo('reparto', t('Motivo', 'Reason'), sel)}{campo('macchina', t('Macchina', 'Machine'), scelta_macchina(t('Non so ancora', 'Not sure yet')))}
{campo('nome', t('Nome e cognome', 'Full name'), '<input type="text" id="nome" name="nome" autocomplete="name" required>', '', True)}{campo('ditta', t('Azienda', 'Company'), '<input type="text" id="ditta" name="ditta" autocomplete="organization">')}
{campo('email', 'Email', '<input id="email" name="email" type="email" autocomplete="email" required>', '', True)}{campo('tel', t('Telefono', 'Phone'), '<input id="tel" name="tel" type="tel" autocomplete="tel">')}
{campo('messaggio', t('Richiesta', 'Enquiry'), '<textarea id="messaggio" name="messaggio" required></textarea>', t('Pezzo più grande, materiale, quantità, assi, controllo numerico che usi oggi.', 'Largest part, material, quantity, axes, the CNC you use today.'), True, 'tutto')}
<div class="tutto"><button type="submit" class="bt">{t('Prepara l’email', 'Prepare the email')}</button></div><div class="esito"></div></form>'''
    return pagina(t('Contatti', 'Contacts'), t('F.L.M Tech, Via Alberto Burri 16, Barberino Tavarnelle (FI). Telefono +39 055 807 1681. Richiedi un’offerta o scrivi al reparto giusto.', 'F.L.M Tech, Via Alberto Burri 16, Barberino Tavarnelle, Italy. Phone +39 055 807 1681. Request a quote or write to the right department.'),
        f'''<section class="apre"><div class="w"><h1>{t('Parla con chi costruisce le macchine', 'Talk to the people who build the machines')}</h1><div><a class="tel" href="tel:{TEL_L}">{TEL}</a><p>{t('Cellulare', 'Mobile')} <a class="lk" href="tel:{MOB_L}">{MOB}</a></p></div></div></section>
<section class="grigio" id="richiesta"><div class="w due"><div class="a5 sp alto"><h2>{t('Richiedi un’offerta', 'Request a quote')}</h2><p>{t('Scegli il motivo: l’email si prepara già indirizzata al reparto giusto. Puoi allegare i disegni prima di inviarla.', 'Choose the reason: the email is prepared for the right department. You can attach drawings before sending.')}</p></div><div class="da7">{form}</div></div></section>
<section><div class="w due"><div class="a5 sp"><h2>{t('Dove siamo', 'Where we are')}</h2><p class="guida">F.L.M-Tech S.r.l.<br>Via Alberto Burri 16<br>50028 Barberino Tavarnelle (FI){t('', ', Italy')}</p><p><a class="lk" href="mailto:info@flmtech.it">info@flmtech.it</a></p><a class="bt b2" href="{MAPPA}" rel="noopener">{t('Apri in Google Maps', 'Open in Google Maps')}</a></div><figure class="da7">{s.img('sede', t('La sede F.L.M Tech vista dall’alto', 'The F.L.M Tech building from above'), '(max-width:900px) 100vw, 48vw')}</figure></div></section>''', 'sede.webp')


def privacy():
    return pagina('Privacy', t('Informazioni sul trattamento dei dati nel sito F.L.M Tech.', 'How data is handled on the F.L.M Tech website.'), apre('Privacy', t('Questo sito raccoglie il minimo indispensabile.', 'This site collects as little as possible.')) + f'''<section class="stretta"><div class="w"><div class="prosa">
<p>{t('Il sito non usa cookie di profilazione né strumenti di statistica. I moduli preparano un’email nel tuo programma di posta: decidi tu se inviarla, e a quel punto i dati arrivano al reparto indicato.', 'The site uses no profiling cookies and no analytics tools. The forms prepare an email in your own mail program: you decide whether to send it, and only then does the data reach the department shown.')}</p>
<h2>{t('Memoria del browser', 'Browser storage')}</h2><p>{t('Se fermi le animazioni, la scelta viene ricordata nel tuo browser e in nessun altro posto.', 'If you stop the animations, your choice is remembered in your browser and nowhere else.')}</p>
<h2>{t('Servizi esterni', 'External services')}</h2><p>{t('I caratteri tipografici arrivano da Google Fonts, che riceve l’indirizzo IP di chi visita la pagina. La mappa si apre su Google Maps solo se premi il collegamento.', 'Typefaces are loaded from Google Fonts, which receives the visitor’s IP address. The map opens on Google Maps only if you follow the link.')}</p>
<h2>{t('Titolare', 'Data controller')}</h2><p>F.L.M-Tech S.r.l., Via dei Marchegiani, Deruta (PG){t('', ', Italy')}. <a href="mailto:info@flmtech.it">info@flmtech.it</a></p>
<p>{t('Il testo completo dell’informativa sarà pubblicato dalla società prima della messa in linea definitiva.', 'The company will publish the full privacy notice before the final launch.')}</p></div></div></section>''')


if __name__ == '__main__':
    (DIR / 'stile.css').write_text((QUI / 'comune.css').read_text() + '\n' + (QUI / 'flm.css').read_text())
    (DIR / 'sito.js').write_text((QUI / 'comune.js').read_text() + (QUI / 'flm.js').read_text())
    s.genera({**globals(), 'macchine': lambda k=None: macchina(k) if k else macchine()})
