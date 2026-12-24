"""Crocetti Edilcostruzioni, Certaldo: sito completo. Lancia: python3 _generatore/completi/crocetti.py
Fonti, codici dei filmati e dati da confermare: atis-crocetti.md. Registro dei lavori: crocetti_dati.py"""
import json, os
from collections import Counter
from urllib.parse import quote
from telaio import Sito, QUI, ico, campo, h
from crocetti_dati import LAVORI, COMUNI, CAT

IMP = [('Chi siamo', 'impresa/', 'La famiglia, il metodo, lo studio tecnico'), ('Mezzi e deposito', 'impresa/mezzi/', 'Macchine nostre, pronte in deposito'), ('Qualità e certificazioni', 'impresa/qualita/', 'ISO 9001, SOA e modello 231')]
ATT = [('Edifici civili', 'attivita/edifici-civili/', 'Case, edifici pubblici, impianti sportivi'), ('Edifici industriali', 'attivita/edifici-industriali/', 'Capannoni, sedi, spazi commerciali'),
       ('Ristrutturazioni e restauri', 'attivita/ristrutturazioni-restauri/', 'Chiese, torri, case coloniche'), ('Urbanizzazioni e movimento terra', 'attivita/urbanizzazioni-movimento-terra/', 'Strade, reti, scavi')]
MENU = [("L'impresa", None, IMP), ('Attività', None, ATT), ('Lavori', 'lavori/'), ('Immobili in vendita', 'immobili/'), ('Contatti', 'contatti/')]
MENU_EN = [('Company', 'en/#company'), ('What we build', 'en/#work'), ('Projects', 'en/#projects'), ('Contact', 'en/#contact')]
TEL, MAIL = '0571 668710', 'info@crocettiedilcostruzioni.it'
TELH = 'tel:+390571668710'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Crocetti+Edilcostruzioni+Via+De+Amicis+2+Certaldo'

def marchio(s=None, chiaro=False):
    """Marchio ridisegnato in vettoriale da quello del sito attuale: va sostituito con il file originale."""
    c, b = ('#fff', '#8fc3ea') if chiaro else ('#10181f', '#2f79b3')
    return (f'<svg viewBox="0 0 330 66" role="img" aria-label="Crocetti Edilcostruzioni"><path fill="{b}" d="M34 3H87L71 26H26Q17 27 17 33Q17 40 26 40H84V63H8Q-2 62 2 52L24 10Q28 3 34 3ZM97 22V42L84 63V44Z"/>'
            f'<g font-family="Archivo,Arial,sans-serif" fill="{c}"><text x="112" y="38" font-weight="800" font-size="40" textLength="216" lengthAdjust="spacingAndGlyphs" style="font-stretch:125%">CROCETTI</text><text x="113" y="61" font-weight="500" font-size="20" textLength="214" lengthAdjust="spacingAndGlyphs" style="font-stretch:118%">edilcostruzioni</text></g></svg>')

def piede(s):
    l = lambda v: ''.join(f'<li><a href="{s.u(p)}">{t}</a></li>' for t, p, *_ in v)
    m = marchio(chiaro=True).replace('<svg', '<svg width="210"')
    if s.lang == 'en':
        return f'<footer><div class="largo"><div class="griglia"><div>{m}<address>Via De Amicis 2/3<br>50052 Certaldo (FI), Italy</address></div><div><ul><li><a href="{TELH}">+39 {TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul></div><div><ul><li><a lang="it" href="{s.u()}">Sito in italiano</a></li></ul></div></div><div class="fine"><span>Crocetti Edilcostruzioni, VAT IT03259400483</span><span>Videos are for illustration only.</span></div></div></footer>'
    return f"""<footer><div class="largo"><div class="griglia">
<div>{m}<address>Via De Amicis 2/3<br>50052 Certaldo (FI)</address></div>
<div><h2>Attività</h2><ul>{l(ATT)}</ul></div>
<div><h2>L'impresa</h2><ul>{l(IMP)}<li><a href="{s.u('lavori/')}">Lavori</a></li><li><a href="{s.u('immobili/')}">Immobili in vendita</a></li></ul></div>
<div><h2>Contatti</h2><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{MAPPA}" target="_blank" rel="noopener">Apri la mappa</a></li></ul></div>
</div><div class="fine"><span>Crocetti Edilcostruzioni, P. IVA 03259400483, REA FI 348575</span><span>I filmati sono illustrativi. <a href="{s.u('privacy/')}">Privacy e cookie</a></span></div></div></footer>"""

def azione(s):
    if s.lang == 'en': return f'<a class="ling" lang="it" hreflang="it" href="{s.u()}" aria-label="Italiano">IT</a><a class="btn" href="{s.u("en/#contact")}">Talk to us</a>'
    return f'<a class="ling" lang="en" hreflang="en" href="{s.u("en/")}" aria-label="English">EN</a><a class="btn" href="{s.u("contatti/")}">Parlaci del lavoro</a>'

LD = {'@type': 'GeneralContractor', 'name': 'Crocetti Edilcostruzioni', 'telephone': '+39 0571 668710', 'faxNumber': '+39 0571 663161', 'email': MAIL, 'vatID': 'IT03259400483', 'openingHours': 'Mo-Fr 08:00-16:00',
      'address': {'@type': 'PostalAddress', 'streetAddress': 'Via De Amicis 2/3', 'postalCode': '50052', 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'addressCountry': 'IT'}}
leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
s = Sito('crocetti', 'Crocetti Edilcostruzioni', '#1f5f92', 'C', leggi('crocetti.css'), leggi('crocetti.js'), MENU, piede, lambda s: marchio(), azione, 'archivo-exp.woff2', LD)
u, img, video = s.u, s.img, s.video

def fig(n, alt, did='', sizes='(max-width:1000px) 100vw, 50vw'): return f'<figure>{img(n, alt, sizes)}{f"<figcaption>{did}</figcaption>" if did else ""}</figure>'
def titolo(t, intro, br): return f'<section class="titolo largo">{s.briciole(br)}<div class="due"><h1>{t}</h1><p class="intro">{intro}</p></div></section>'
def panor(x): return f'<div class="panoramica">{x}</div>'
def va(p, t): return f'<a class="va" href="{u(p)}">{t}{ico("freccia")}</a>'
def btn(p, t, c=''): return f'<a class="btn {c}" href="{u(p)}">{t}</a>'
def lista(v): return '<ul class="lista">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
def capo(t, x='', a=''): return f'<div class="capo"><h2>{t}</h2>{f"<p>{x}</p>" if x else ""}{a}</div>'
def righe(v): return '<ul class="righe">' + ''.join(f'<li><div class="r"><h3 class="h">{t}</h3><p>{d}</p></div></li>' for t, d in v) + '</ul>'
def chiusa(t='Hai un lavoro in mente?', x='Raccontaci che cosa vuoi costruire o sistemare e dove. Ti richiamiamo per capire insieme tempi, permessi e costi.', lav=''):
    return f'<section class="sez buio"><div class="largo chiusa"><div><h2>{t}</h2><p class="intro">{x}</p><div class="fila">{btn("contatti/" + (f"?lavoro={quote(lav)}" if lav else ""), "Parlaci del lavoro")}</div></div><div><a class="grande" href="{TELH}">{TEL}</a><a class="grande" href="mailto:{MAIL}">{MAIL}</a></div></div></section>'

PER = {x['slug']: x for x in LAVORI}
SCHEDE = [x for x in LAVORI if x['foto']]
dove = lambda x: ', '.join(y for y in (x['luogo'], x['comune']) if y)
def scheda(x, sizes='(max-width:620px) 100vw, 33vw', liv=3, dati=''):
    f, alt = x['foto'][0]
    return f'<li{dati}><a class="lav" href="{u(x["scheda"])}"><span class="foto">{img(f, alt, sizes)}</span><h{liv}>{x["titolo"]}</h{liv}><p>{dove(x) or CAT[x["cat"]][0]}</p></a></li>'

# ---------------------------------------------------------------- schema della Valdelsa
LON, LAT = (10.88, 11.34), (43.395, 43.80)
def xy(lat, lon): return (lon - LON[0]) / (LON[1] - LON[0]) * 100, (LAT[1] - lat) / (LAT[1] - LAT[0]) * 100
LATO = {'Firenze': 'sx', 'San Gimignano': 'sx', 'Poggibonsi': 'giu', 'Castellina in Chianti': 'so', 'Gambassi Terme': 'giu'}
ELSA = [(43.395, 11.165), (43.4222, 11.133), (43.4703, 11.137), (43.505, 11.075), (43.5478, 11.033), (43.6053, 10.963), (43.66, 10.925), (43.71, 10.895), (43.725, 10.885)]
ARNO = [(43.765, 11.34), (43.7690, 11.2500), (43.79, 11.16), (43.765, 11.05), (43.73, 10.98), (43.7230, 10.945), (43.727, 10.88)]
def curva(p):
    q = [xy(*a) for a in p]; o = f'M{q[0][0]:.1f} {q[0][1]:.1f}'
    for i in range(len(q) - 1):
        a, b, c, d = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
        o += f'C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (d[0] - b[0]) / 6:.1f} {c[1] - (d[1] - b[1]) / 6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return o
def mappa(link=False):
    n = Counter(x['comune'] for x in LAVORI if x['comune']); o = ''
    for c, k in sorted(n.items(), key=lambda t: -t[1]):
        x, y = xy(*COMUNI[c]); st = f'style="left:{x:.1f}%;top:{y:.1f}%;--d:{min(24 + k * 1.5, 44):.0f}px"'; cl = LATO.get(c, 'dx')
        dentro = f'<i>{k}</i><span>{c.split(" in ")[0].replace(" Terme", "")}</span>'; et = f'{c}: {k} lavor{"o" if k == 1 else "i"}'
        o += f'<a class="{cl}" {st} href="{u("lavori/")}?comune={quote(c)}" aria-label="{h(et)}">{dentro}</a>' if link else f'<button type="button" class="{cl}" {st} value="{h(c)}" aria-pressed="false" aria-label="{h(et)}">{dentro}</button>'
    return f'<div class="mappa" role="group" aria-label="Lavori per comune"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><g fill="none" stroke="#b4cfe3" vector-effect="non-scaling-stroke"><path d="{curva(ARNO)}" stroke-width="5" vector-effect="non-scaling-stroke"/><path d="{curva(ELSA)}" stroke-width="3" vector-effect="non-scaling-stroke"/></g></svg>{o}</div>'
NC = len({x['comune'] for x in LAVORI if x['comune']})

# ---------------------------------------------------------------- Home
PASSI = [('abitazione-bioarchitettura-01', 'Si prepara il solaio', 'I laterizi vengono posati a mano, uno accanto all’altro.', 'Operai che posano i laterizi del solaio'),
         ('abitazione-bioarchitettura-02', 'Si lega l’armatura', 'La rete d’acciaio è pronta e può arrivare il calcestruzzo.', 'Armatura in acciaio di un solaio prima del getto'),
         ('abitazione-bioarchitettura-13', 'Sale la struttura', 'Il telaio in cemento armato è chiuso con pareti in laterizio.', 'Telaio in cemento armato con pareti in laterizio'),
         ('abitazione-bioarchitettura-12', 'Si lavora sulla facciata', 'Con i ponteggi montati si isola e si prepara il rivestimento.', 'Facciata con i ponteggi montati'),
         ('abitazione-bioarchitettura-07', 'La casa è finita', 'Pietra chiara, infissi grandi e parapetti in vetro.', 'La casa finita con terrazzi e parapetti in vetro')]
def casa():
    q = ''.join(img(n, a, '(max-width:1000px) 100vw, 770px', 'on' if i == 0 else '').replace('<img', f'<img aria-hidden="{"false" if i == 0 else "true"}"') for i, (n, _, _, a) in enumerate(PASSI))
    b = ''.join(f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}"><span>{i + 1}</span><span>{t}</span><small>{d}</small></button></li>' for i, (_, t, d, _) in enumerate(PASSI))
    return f'<div class="casa"><div class="quadro">{q}</div><ol class="passi">{b}</ol></div>'
def home():
    return f"""<section class="apre"><div class="largo su"><h1>Abbiamo costruito un pezzo di Valdelsa</h1><div><p class="intro">C'è il nostro lavoro nella funicolare di Certaldo, nello stadio di Poggibonsi e in tante case, chiese e capannoni. Siamo un'impresa di famiglia, dagli anni Sessanta.</p><div class="fila">{btn('contatti/','Parlaci del lavoro')}{btn('lavori/','Guarda i lavori','b')}</div></div></div>
{video('gru','Gru a torre in un cantiere al tramonto',True)}<nav aria-label="Attività"><ul class="quattro">{''.join(f'<li><a href="{u(p)}">{t}{ico("freccia")}</a></li>' for t,p,_ in ATT)}</ul></nav></section>
<section class="sez"><div class="largo">{capo('La stessa casa, in cinque momenti','Un cantiere a Certaldo, fotografato dal primo solaio alla facciata finita.')}{casa()}<p style="margin-top:22px">{va('lavori/casa-in-bioarchitettura/','La scheda della casa')}</p></div></section>
<section class="pieno buio">{video('restauro','Muratore che ripara una vecchia parete in mattoni')}<div class="t"><h2>Mettiamo le mani su muri di secoli fa</h2><p class="intro">Chiese, torri, canoniche, case coloniche. Prima di intervenire capiamo come sono fatte.</p><p>A Certaldo abbiamo rifatto il tetto della chiesa di San Tommaso e consolidato le sue volte, con due gru a torre e la facciata interamente ponteggiata.</p>{va('lavori/chiesa-san-tommaso/','Il cantiere di San Tommaso')}</div></section>
<section class="sez"><div class="largo">{capo('Alcuni lavori','',va('lavori/','Tutto il registro'))}<ul class="vetrina">{''.join(scheda(PER[k], '(max-width:620px) 100vw, 58vw') for k in ('canonica-castellina','torre-rivellino','ex-consorzio','locali-parrocchiali-agrestone'))}</ul></div></section>
<section class="sez tenue"><div class="largo duo"><div class="t"><h2>{len(LAVORI)} lavori in {NC} località</h2><p class="intro">Da Certaldo a Firenze, quasi sempre a meno di un'ora dal nostro deposito.</p><p>Essere vicini conta: i mezzi arrivano presto, i tecnici passano spesso in cantiere e dopo la consegna sai dove trovarci. Scegli un paese per vedere che cosa abbiamo costruito lì.</p>{va('lavori/','Cerca nel registro')}</div><div style="display:grid;justify-items:center">{mappa(True).replace('class="mappa"','class="mappa" style="background:#fff;width:min(100%,520px)"')}</div></div></section>
{panor(video('scavo','Escavatore al lavoro su un terreno'))}
<section class="sez"><div class="largo duo alto"><div class="t"><h2>Le carte in regola, per privati e per enti pubblici</h2><p>Lavoriamo per famiglie, aziende, parrocchie e Comuni. Qualità e responsabilità sono scritte nelle nostre procedure.</p>{va('impresa/qualita/','Qualità e certificazioni')}</div>{lista(['<b>ISO 9001</b>, sistema di gestione della qualità, dal 2002','<b>Attestazione SOA</b> per edifici, restauri, strade e reti','<b>Modello 231</b> di organizzazione e controllo'])}</div></section>
{chiusa()}"""
s.pagina('', 'Crocetti Edilcostruzioni, impresa edile a Certaldo', 'Impresa edile di famiglia a Certaldo dagli anni Sessanta: edifici civili e industriali, restauri, urbanizzazioni e movimento terra in Valdelsa.', home)

# ---------------------------------------------------------------- L'impresa
I = lambda t: [("L'impresa", 'impresa/'), (t, '')]
s.pagina('impresa/', "L'impresa", 'Crocetti Edilcostruzioni: impresa di famiglia fondata a Certaldo negli anni Sessanta, con studio di ingegneria civile interno e consulenza immobiliare.', lambda: f"""{titolo('Un’impresa di famiglia, da due generazioni','Aniceto Cesare Crocetti ha fondato l’impresa a metà degli anni Sessanta. Oggi la famiglia continua a guidarla da Certaldo.',[("L'impresa",'')])}
{panor(video('paese','Veduta dall’alto di un paese toscano in collina',True))}
<section class="sez"><div class="largo duo alto"><div class="t"><h2>Seguiamo il lavoro dal progetto alle chiavi</h2></div><div class="t"><p class="intro">Chi costruisce ha bisogno di una persona a cui fare domande, non di dieci numeri di telefono.</p><p>Per questo abbiamo tenuto dentro l'impresa quello che altri affidano fuori: la parte tecnica, i mezzi, le squadre. Il committente parla con noi dall'inizio alla fine e i professionisti che ha già scelto trovano un interlocutore preparato.</p></div></div></section>
<section class="pieno tenue" style="background:var(--chiaro)"><div class="t"><h2>Uno studio di ingegneria civile interno</h2><p>Verifica i progetti, prepara i computi, segue le pratiche e sta accanto alla direzione lavori. Se il progetto non c'è ancora, partiamo da un sopralluogo.</p>{lista(['Studio di fattibilità','Progettazione e computi','Coordinamento con architetti, ingegneri e geometri','Consulenza immobiliare per chi compra o vende'])}</div>{video('disegno','Compasso su una planimetria')}</section>
<section class="sez"><div class="largo">{capo('Per chi lavoriamo')}{righe([('Famiglie','Case nuove, ampliamenti e ristrutturazioni, in paese e in campagna.'),('Aziende','Capannoni, sedi e pavimenti industriali. Tra i committenti Termoplast, Italcol, Fiorentini Firenze ed Eurospin Tirrenica.'),('Comuni','Stadi, strade, la funicolare di Certaldo. Lavori pubblici a Certaldo e a Poggibonsi.'),('Parrocchie e diocesi','Restauri di chiese e canoniche, e nuovi locali parrocchiali.')])}</div></section>
<section class="pieno buio"><figure>{img('deposito','Terne, escavatori e segnaletica di cantiere nel deposito Crocetti','(max-width:1000px) 100vw, 50vw')}</figure><div class="t"><h2>I mezzi sono nostri</h2><p>Terne, escavatori e attrezzature aspettano in deposito e non dipendono dal calendario di un noleggiatore.</p>{va('impresa/mezzi/','Mezzi e deposito')}</div></section>
{chiusa()}""", briciole=[("L'impresa", 'impresa/')])

s.pagina('impresa/mezzi/', 'Mezzi e deposito', 'Il parco macchine Crocetti: terne, escavatori, gru e attrezzature di cantiere nel deposito di Certaldo.', lambda: f"""{titolo('Macchine pronte, a pochi chilometri dal cantiere','Un parco mezzi completo ci permette di iniziare quando abbiamo promesso e di risolvere gli imprevisti in giornata.',I('Mezzi e deposito'))}
{panor(img('deposito','Terne, escavatori e segnaletica di cantiere nel deposito Crocetti',subito=True))}
<section class="sez"><div class="largo">{capo('A che cosa servono')}{righe([('Scavare e muovere terra','Escavatori e terne per fondazioni, sbancamenti, reti interrate e sistemazioni esterne.'),('Sollevare','Gru a torre montate in cantiere per portare in quota ferro, laterizi e calcestruzzo.'),('Lavorare in alto','Ponteggi per facciate e coperture, anche su edifici storici.'),('Lavorare in strada','Segnaletica, transenne e attrezzature per cantieri stradali aperti al traffico.')])}</div></section>
<section class="pieno buio">{video('scavo','Benna di un escavatore che scava')}<div class="t"><h2>Solo movimento terra? Va bene lo stesso</h2><p>Uno scavo, una strada privata, un piazzale: puoi chiamarci anche per la sola parte di terra.</p>{va('attivita/urbanizzazioni-movimento-terra/','Urbanizzazioni e movimento terra')}</div></section>{chiusa(lav='Scavi e movimento terra')}""", briciole=I('Mezzi e deposito'))

SOA = [('OG 1', 'Edifici civili e industriali', 'VI', '10.329.000 euro'), ('OG 2', 'Restauro e manutenzione di immobili tutelati', 'III-bis', '1.500.000 euro'), ('OG 3', 'Strade, ponti e opere collegate', 'II', '516.000 euro'), ('OG 6', 'Acquedotti, gasdotti, fognature', 'II', '516.000 euro')]
s.pagina('impresa/qualita/', 'Qualità e certificazioni', 'Crocetti Edilcostruzioni: sistema qualità ISO 9001 dal 2002, attestazione SOA nelle categorie OG1, OG2, OG3 e OG6, modello 231.', lambda: f"""{titolo('Regole chiare, anche quando nessuno guarda','Certificazioni e modelli organizzativi servono a questo: lavorare nello stesso modo in ogni cantiere.',I('Qualità e certificazioni'))}
{panor(video('getto','Operaio che distende il calcestruzzo su una rete d’acciaio',True))}
<section class="sez"><div class="largo">{capo('Attestazione SOA','È il documento che permette di partecipare ai lavori pubblici. Indica in quali categorie e fino a quale importo.')}<table class="tab impila"><thead><tr><th scope="col">Categoria</th><th scope="col">Lavori</th><th scope="col">Classifica</th><th scope="col">Importo fino a</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>Classifica {c}</td><td>{d}</td></tr>' for a,b,c,d in SOA)}</tbody></table><p class="nota" style="margin-top:24px">Categorie e classifiche dell'attestazione pubblicata dall'impresa. La copia in corso di validità si chiede in ufficio.</p></div></section>
<section class="sez tenue"><div class="largo">{righe([('ISO 9001','Il sistema di gestione della qualità è certificato dal 2002. Definisce come pianifichiamo un cantiere, come controlliamo i materiali e come correggiamo gli errori.'),('Modello 231','Il modello previsto dal decreto legislativo 231 del 2001 fissa regole di comportamento e controlli interni, per prevenire illeciti e tutelare chi lavora con noi.'),('Documenti per gare e subappalti','DURC, visura, certificati e polizze: scrivici quali ti servono e li prepariamo.')])}<p style="margin-top:32px"><a class="btn" href="mailto:{MAIL}?subject=Richiesta%20documenti%20impresa">Chiedi i documenti</a></p></div></section>{chiusa()}""", briciole=I('Qualità e certificazioni'))

# ---------------------------------------------------------------- Attivita
AT = {
 'civili': ('Case ed edifici fatti per essere abitati a lungo', 'Costruiamo abitazioni singole, complessi residenziali ed edifici pubblici, in paese e in campagna.', 'mattoni', 'Parete in mattoni in costruzione',
   'Dalla fondazione al tetto, con le stesse persone', 'La struttura, le murature, le coperture e le finiture sono seguite da un’unica impresa. Così chi abita la casa sa a chi rivolgersi anche dopo anni.',
   ['Abitazioni singole e bifamiliari', 'Complessi residenziali e case a schiera', 'Edifici pubblici e parrocchiali', 'Impianti sportivi e tribune', 'Bioarchitettura e risparmio energetico'], 'Casa nuova'),
 'industriali': ('Capannoni e sedi pronti per lavorare', 'Un edificio produttivo si giudica dal primo giorno di attività: spazi liberi, pavimenti resistenti, luce e accessi per i mezzi.', 'acciaio', 'Struttura in acciaio di un capannone in costruzione',
   'Prima chiediamo come lavori', 'La posizione dei macchinari, il giro dei camion, i carichi a terra: sono queste informazioni a decidere pilastri, pavimenti e piazzali.',
   ['Capannoni prefabbricati e in opera', 'Pavimenti industriali', 'Sedi con uffici e spazi per il pubblico', 'Supermercati e spazi commerciali', 'Piazzali, accessi e sistemazioni esterne'], 'Capannone o sede aziendale'),
 'restauri': ('Rispettare quello che c’è, rinforzare dove serve', 'Case coloniche, chiese, torri e palazzi della Valdelsa sono fatti di pietra, mattoni e legno. Li recuperiamo con materiali compatibili.', 'restauro', 'Muratore che ripara una vecchia parete in mattoni',
   'Il vecchio muro dà le indicazioni', 'Cominciamo da un rilievo e da qualche saggio. Solo dopo decidiamo che cosa conservare, che cosa consolidare e che cosa rifare.',
   ['Rifacimento di tetti e solai in legno', 'Consolidamento di volte e murature', 'Pietra a vista, intonaci e cotto', 'Impianti nuovi in edifici storici', 'Restauro di edifici religiosi e tutelati'], 'Ristrutturazione o restauro'),
 'urbanizzazioni': ('Quello che sta sotto e intorno agli edifici', 'Strade, marciapiedi, reti, scavi e sistemazioni esterne, per i Comuni e per i privati.', 'asfalto', 'Finitrice che stende l’asfalto su una strada',
   'Un cantiere aperto al paese', 'Quando si lavora su una strada la vita intorno continua. Organizziamo le fasi per lasciare passare chi abita e chi lavora lì.',
   ['Opere di urbanizzazione per nuovi quartieri', 'Strade, marciapiedi e parcheggi', 'Fognature, acquedotti e reti interrate', 'Scavi, sbancamenti e fondazioni', 'Manutenzione di strade'], 'Scavi e movimento terra'),
}
def attivita(k):
    t, intro, v, va_, h2, tx, li, lav = AT[k]; m = [x for x in SCHEDE if x['cat'] == k]; tot = sum(x['cat'] == k for x in LAVORI)
    vet = ''.join(scheda(x) for x in m[:6])
    return f"""{titolo(t, intro, [('Attività', ''), (CAT[k][0], '')][1:])}{panor(video(v, va_, True))}
<section class="sez"><div class="largo duo alto"><div class="t"><h2>{h2}</h2><p>{tx}</p></div>{lista(li)}</div></section>
<section class="sez tenue"><div class="largo">{capo('Lavori di questo tipo', '', f'<a class="va" href="{u("lavori/")}?tipo={k}">Tutti e {tot} nel registro{ico("freccia")}</a>')}<ul class="griglia3">{vet}</ul></div></section>{chiusa(lav=lav)}"""
DESCR = {'civili': 'Costruzione di abitazioni, complessi residenziali, edifici pubblici e impianti sportivi in Valdelsa.', 'industriali': 'Costruzione di capannoni, sedi aziendali, pavimenti industriali e spazi commerciali tra Certaldo, Colle e Castelfiorentino.', 'restauri': 'Ristrutturazione di case coloniche e restauro di chiese, torri e palazzi storici in Valdelsa.', 'urbanizzazioni': 'Strade, marciapiedi, reti interrate, scavi e movimento terra per Comuni e privati in Valdelsa.'}
for k in AT: s.pagina(CAT[k][1], CAT[k][0], DESCR[k], lambda k=k: attivita(k), briciole=[(CAT[k][0], CAT[k][1])])

# ---------------------------------------------------------------- Lavori
def registro():
    cerca = lambda x: h(' '.join([x['titolo'], x['luogo'], x['comune'], x['committente'], x['progetto'], CAT[x['cat']][0], x['testo']]))
    dati = lambda x: f' data-cat="{x["cat"]}" data-comune="{h(x["comune"])}" data-testo="{cerca(x)}"'
    altri = ''.join(f'<li{dati(x)}><b>{x["titolo"]}</b><span>{dove(x) or CAT[x["cat"]][0]}</span><span>{"; ".join(y for y in (x["committente"], x["progetto"], x["data"]) if y)}</span></li>' for x in LAVORI if not x['foto'])
    comuni = ''.join(f'<option value="{h(c)}">{c}</option>' for c in sorted({x['comune'] for x in LAVORI if x['comune']}))
    return f"""{titolo('Il registro dei nostri lavori','Cerca per tipo, per paese o per nome. Trovi committenti e progettisti, così puoi chiedere a chi ha già lavorato con noi.',[('Lavori','')])}
<section class="largo fondo registro"><div class="lato"><h2 class="sr">Filtri</h2>{mappa()}
<div class="campo"><label for="cerca">Cerca</label><input id="cerca" type="search" autocomplete="off" placeholder="Per esempio: chiesa, stadio, Termoplast"></div>
<div class="campo paese"><label for="comune">Paese</label><select id="comune"><option value="">Tutti</option>{comuni}</select></div>
<ul class="cat"><li><button type="button" value="" aria-pressed="true">Tutti i tipi<span>{len(LAVORI)}</span></button></li>{''.join(f'<li><button type="button" value="{k}" aria-pressed="false">{v[0]}<span></span></button></li>' for k,v in CAT.items())}</ul></div>
<div><div class="stato"><p id="quanti" role="status">{len(LAVORI)} lavori</p><button type="button" id="azzera" hidden>Togli i filtri</button></div><h2 class="sr">Lavori con fotografie</h2><ul class="schede">{''.join(scheda(x, '(max-width:620px) 100vw, 36vw', 3, dati(x)) for x in SCHEDE)}</ul><div class="altri"><h2 class="h">Altri lavori</h2><ul>{altri}</ul></div></div></section>{chiusa()}"""
s.pagina('lavori/', 'Lavori', f'Il registro dei lavori Crocetti: {len(LAVORI)} tra case, capannoni, restauri e strade, con mappa, committenti e progettisti.', registro, briciole=[('Lavori', 'lavori/')])

def dati(x):
    v = [('Tipo', f'<a href="{u(CAT[x["cat"]][1])}">{CAT[x["cat"]][0]}</a>'), ('Luogo', dove(x)), ('Committente', x['committente']), ('Progetto', x['progetto']), ('Data', x['data'])]
    return '<dl class="dati">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in v if b) + '</dl>'
def scorre(x):
    i = SCHEDE.index(x); a, b = SCHEDE[i - 1], SCHEDE[(i + 1) % len(SCHEDE)]
    return f'<nav class="largo" aria-label="Altri lavori"><div class="scorre"><a href="{u(a["scheda"])}">{ico("freccia")}<span><span class="sr">Lavoro precedente: </span>{a["titolo"]}</span></a><a href="{u(b["scheda"])}"><span><span class="sr">Lavoro successivo: </span>{b["titolo"]}</span>{ico("freccia")}</a></div></nav>'
from PIL import Image
largh = lambda n: Image.open(os.path.join(s.dir, 'img', n + '.webp')).size[0]
def zoom(n, alt, sizes, subito=False): return f'<button type="button" class="foto" aria-label="Ingrandisci: {h(alt)}">{img(n, alt, sizes, subito=subito)}</button>'
def lavoro(x):
    f = x['foto']; picc = ' piccola' if largh(f[0][0]) < 500 else ''
    gal = ''.join(zoom(n, a, '(max-width:1000px) 100vw, 62vw' if i == 0 else '(max-width:620px) 100vw, 31vw', i == 0) for i, (n, a) in enumerate(f))
    return f"""{titolo(x['titolo'], x['testo'], [('Lavori','lavori/'),(x['titolo'],'')])}
<section class="largo fondo scheda"><div class="fotol{picc}">{gal}</div><aside>{dati(x)}<p style="margin-top:24px">{btn('contatti/','Chiedi di un lavoro simile')}</p></aside></section>{scorre(x)}"""
TAPPE = [('chiesa-san-tommaso-certaldo-05', 'Due gru in mezzo al paese', 'La chiesa sta tra case abitate e una strada di passaggio. Il primo lavoro è stato organizzare lo spazio: gru a torre, ponteggi, accessi per i mezzi.'),
         ('chiesa-san-tommaso-certaldo-15', 'Portare tutto in quota', 'I materiali della copertura salgono dall’alto. Quando le gru fisse non bastano, un’autogru raggiunge i punti più lontani.'),
         ('chiesa-san-tommaso-certaldo-03', 'Dentro il sottotetto', 'Tolta la vecchia copertura si vedono le volte da sopra. È il momento giusto per controllarle una per una.'),
         ('chiesa-san-tommaso-certaldo-08', 'Le volte si rinforzano da sopra', 'Le squadre stendono fasce di rinforzo sull’estradosso, cioè sulla faccia superiore della volta. Chi entra in chiesa non vede niente, ma la struttura lavora meglio.'),
         ('chiesa-san-tommaso-certaldo-06', 'La facciata sotto i teli', 'I ponteggi proteggono chi passa e permettono di lavorare in sicurezza fino al colmo del tetto.')]
def tommaso(x):
    alt = dict(x['foto'])
    return f"""{titolo('Chiesa di San Tommaso, un tetto nuovo e volte più forti', x['testo'], [('Lavori','lavori/'),(x['titolo'],'')])}
{panor(video('restauro','Muratore che ripara una vecchia parete in mattoni',True))}
<section class="sez"><div class="largo"><h2 class="sr">Il cantiere</h2><ol class="tappe">{''.join(f'<li><div>{zoom(n, alt[n], "(max-width:1000px) 100vw, 50vw")}</div><div class="t"><h3 class="h" style="font-size:clamp(26px,2.4vw,40px)">{t}</h3><p>{p}</p></div></li>' for n,t,p in TAPPE)}</ol></div></section>
<section class="sez tenue stretta"><div class="largo duo alto"><div class="t"><h2>Chi ci ha lavorato</h2><p>Un restauro riesce quando progettisti, committente e impresa si parlano ogni settimana.</p></div>{dati(x)}</div></section>{scorre(x)}{chiusa(lav='Ristrutturazione o restauro')}"""
for x in SCHEDE:
    s.pagina(x['scheda'], f"{x['titolo']}{', ' + x['comune'] if x['comune'] else ''}", (x['testo'][:150].rsplit(' ', 1)[0].rstrip(',.;:') + '.') if len(x['testo']) > 155 else x['testo'], lambda x=x: (tommaso if x['slug'] == 'chiesa-san-tommaso' else lavoro)(x), briciole=[('Lavori', 'lavori/'), (x['titolo'], x['scheda'])])

# ---------------------------------------------------------------- Immobili
UN = [('1D', 'Piano terra', 106, [('Garage', 26), ('Cantina', 24), ('Resede', 193)], 'Appartamento da terra a tetto con il giardino più grande.'),
      ('2D', 'Primo piano', 117, [('Garage', 32), ('Cantina', 15), ('Resede', 70)], 'Una camera matrimoniale, due doppie, due bagni e due terrazzi.'),
      ('3D', 'Piano terra', 111, [('Garage', 50), ('Cantina', 27), ('Resede', 187)], 'Tutto su un piano: una camera matrimoniale, due doppie, due bagni e il garage più ampio.')]
UN[0] = ('1D', 'Da terra a tetto', 106, UN[0][3], 'Su due piani, con due camere matrimoniali e il giardino più grande dei tre.')
s.pagina('immobili/', 'Immobili in vendita', 'Appartamenti in vendita a Montemaggiori, Castelfiorentino, costruiti da Crocetti: metrature, garage, cantina e giardino a confronto.', lambda: f"""{titolo('Appartamenti a Montemaggiori, Castelfiorentino','Costruiti e venduti direttamente dall’impresa, in collina sopra il paese. Li confronti qui, poi vieni a vederli.',[('Immobili in vendita','')])}
{panor(video('colline','Colline toscane viste dall’alto, con un campanile in primo piano',True))}
<section class="sez"><div class="largo">{capo('Tre soluzioni a confronto','Le barre sono nella stessa scala, così vedi subito dove c’è più spazio.')}<ul class="unita">{''.join(f'<li><h3 class="h">Appartamento {a}</h3><p>{p}</p><p class="num">{m} <small>m²</small></p><dl class="mq">{"".join(f"<div style={chr(34)}--w:{q/193*100:.0f}%{chr(34)}><dt>{n}</dt><dd>{q} m²</dd></div>" for n,q in z)}</dl><p>{t}</p><p style="margin-top:20px"><a class="va" href="{u("contatti/")}?lavoro={quote("Appartamento in vendita")}&amp;immobile={a}">Chiedi del {a}{ico("freccia")}</a></p></li>' for a,p,m,z,t in UN)}</ul><p class="nota" style="margin-top:40px">Disponibilità e prezzi si chiedono in ufficio. Resede è il terreno di proprietà esclusiva intorno alla casa.</p></div></section>
<section class="sez tenue"><div class="largo"><div class="duo">{fig('appartamenti-in-vendita-castelfiorentino-01','Rendering dell’edificio visto di lato, con giardino e olivi','Rendering di progetto')}{fig('appartamenti-in-vendita-castelfiorentino-03','Rendering della facciata con tre garage','Rendering di progetto, lato garage')}</div></div></section>
<section class="sez"><div class="largo duo alto"><div class="t"><h2>Compri da chi costruisce</h2></div><div class="t"><p class="intro">Puoi fare domande tecniche a chi conosce ogni muro della casa.</p><p>La nostra consulenza immobiliare ti segue nella scelta, nelle verifiche e nei passaggi fino al rogito.</p></div></div></section>
{chiusa('Vuoi vederli dal vivo?','Dicci quando sei comodo e quale appartamento ti interessa. Ti accompagniamo noi.','Appartamento in vendita')}""", briciole=[('Immobili in vendita', 'immobili/')])

# ---------------------------------------------------------------- Contatti
PREP = {
 'Casa nuova': ['La posizione del terreno', 'Il progetto, se un tecnico lo ha già preparato', 'Il titolo edilizio, se è già stato rilasciato', 'Quando vorresti entrare in casa'],
 'Ristrutturazione o restauro': ['Qualche foto degli ambienti e del tetto', 'La planimetria, anche catastale', 'L’anno di costruzione, se lo conosci', 'Se l’edificio è tutelato o in centro storico'],
 'Capannone o sede aziendale': ['La posizione del lotto', 'I metri quadrati che ti servono', 'I carichi a terra e l’altezza utile', 'La data in cui devi iniziare a lavorare'],
 'Scavi e movimento terra': ['La posizione e gli accessi per i mezzi', 'Le misure indicative dello scavo', 'Se ci sono tubi o cavi interrati', 'Dove portare la terra, se avanza'],
 'Appartamento in vendita': ['Quale appartamento ti interessa', 'I giorni in cui puoi venire a vederlo', 'Se devi vendere un’altra casa'],
 'Altro': ['Una descrizione in due righe', 'L’indirizzo del lavoro', 'Qualche foto, se ne hai'],
}
s.pagina('contatti/', 'Contatti', 'Contatta Crocetti Edilcostruzioni: Via De Amicis 2/3, Certaldo (FI), telefono 0571 668710, dal lunedì al venerdì dalle 8 alle 16.', lambda: f"""{titolo('Parlaci del lavoro','Bastano poche informazioni. Più sono precise, prima possiamo risponderti con qualcosa di concreto.',[('Contatti','')])}
<section class="largo modulo fondo"><form data-mail="{MAIL}" data-oggetto="Richiesta dal sito">
<fieldset data-nome="Lavoro"><legend>Di che cosa si tratta?</legend><div class="scelte">{''.join(f'<label><input type="radio" name="lavoro" value="{k}"{" checked" if i == 0 else ""}>{k}</label>' for i,k in enumerate(PREP))}</div></fieldset>
<div class="prepara" aria-live="polite"><h2 class="h" style="font-size:21px">Tieni pronto, se puoi</h2><ul>{''.join(f'<li>{x}</li>' for x in PREP['Casa nuova'])}</ul></div><script type="application/json" id="liste">{json.dumps(PREP, ensure_ascii=False)}</script>
<div class="coppia">{campo('luogo','Dove si trova',extra='autocomplete="off"')}{campo('quando','Quando vorresti iniziare',extra='autocomplete="off"')}</div>
{campo('messaggio','Descrivi il lavoro','area',True)}
<div class="coppia">{campo('nome','Nome e cognome',req=True,extra='autocomplete="name"')}{campo('tel','Telefono','tel',True,'autocomplete="tel"')}</div>
{campo('email','Email','email',extra='autocomplete="email"')}
<button class="btn" type="submit">Prepara la richiesta</button><p class="esito" role="status"></p><p class="nota">Il modulo prepara un messaggio nel tuo programma di posta. Lì puoi allegare foto e disegni. Niente parte finché non premi invio tu.</p></form>
<dl class="dati recap"><div><dt>Telefono</dt><dd><a href="{TELH}">{TEL}</a></dd></div><div><dt>Fax</dt><dd>0571 663161</dd></div><div><dt>Email</dt><dd style="overflow-wrap:anywhere"><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Ufficio</dt><dd>Via De Amicis 2/3<br>50052 Certaldo (FI)<br><a href="{MAPPA}" target="_blank" rel="noopener">Apri la mappa</a></dd></div><div><dt>Orario</dt><dd>Dal lunedì al venerdì<br>8:00–16:00</dd></div><div><dt>Vuoi lavorare con noi?</dt><dd><a href="mailto:{MAIL}?subject=Candidatura">Mandaci il curriculum</a></dd></div></dl></section>""", briciole=[('Contatti', 'contatti/')])
s.pagina('privacy/', 'Privacy e cookie', 'Informazioni su dati personali e cookie del sito Crocetti Edilcostruzioni.', lambda: f"""{titolo('Privacy e cookie','Questa è una proposta di sito. Prima della pubblicazione definitiva va inserita l’informativa ufficiale dell’impresa.',[('Privacy','')])}
<section class="largo fondo"><div class="prosa" style="margin-inline:0"><h2 style="margin-top:0">Moduli</h2><p>Il modulo prepara un messaggio nel tuo programma di posta. Il sito non riceve e non conserva i dati che scrivi.</p><h2>Cookie</h2><p>Il sito non usa cookie di profilazione né strumenti di statistica. Caratteri, foto e filmati sono caricati dallo stesso sito.</p><h2>Titolare</h2><p>Crocetti Edilcostruzioni, Via De Amicis 2/3, 50052 Certaldo (FI), {MAIL}.</p></div></section>""", briciole=[('Privacy', 'privacy/')])

# ---------------------------------------------------------------- Inglese
ENP = [('ristrutturazione-canonica-castellina-in-chianti-02', 'Stone rectory after renovation', 'Stone rectory', 'Castellina in Chianti'), ('restauro-torre-rivellino-certaldo-3', 'Staircase and arched window in the restored tower', 'Rivellino tower', 'Certaldo'),
       ('ristrutturazione-ex-consorzio-sangimignano-2', 'Renovated interior with timber beams and arches', 'Former farmers’ co-operative', 'San Gimignano'), ('arcidiocesi-siena-agrestone-01', 'Curved façade of the new parish building', 'Agrestone parish building', "Colle di Val d'Elsa")]
s.pagina('en/', 'Building contractor in Certaldo, Tuscany', 'Family building contractor in Certaldo, Tuscany, since the 1960s: new homes, industrial buildings, restoration and civil works.', lambda: f"""<section class="apre"><div class="largo su"><h1>We built a piece of the Elsa Valley</h1><div><p class="intro">Our work is in the Certaldo funicular, the Poggibonsi stadium and many homes, churches and factories. A family firm in Tuscany since the 1960s.</p><div class="fila"><a class="btn" href="#contact">Talk to us</a></div></div></div>{video('gru','Tower crane on a building site at sunset',True)}</section>
<section class="sez" id="company"><div class="largo duo alto"><div class="t"><h2>One firm, from the first survey to the keys</h2></div><div class="t"><p class="intro">Founded by Aniceto Cesare Crocetti in the mid-1960s and still run by the family.</p><p>Our civil engineering office checks drawings, prepares estimates and works alongside your architect. Excavators, cranes and crews are our own, so we can start when we said we would.</p></div></div></section>
<section class="sez tenue" id="work"><div class="largo">{capo('What we build')}{righe([('Homes and public buildings','Detached houses, residential complexes, parish buildings and sports grounds.'),('Industrial buildings','Warehouses, company premises, industrial floors and shops.'),('Renovation and restoration','Farmhouses, churches, towers and historic buildings, with materials that suit the original.'),('Roads and earthworks','Streets, underground networks, excavation and outdoor works.')])}</div></section>
<section class="pieno buio">{video('restauro','Mason repairing an old brick wall')}<div class="t"><h2>Buying an old farmhouse in Tuscany?</h2><p class="intro">Call us before you decide.</p><p>We can look at roof, walls and foundations and tell you what the work involves. Then we work with your architect or suggest local professionals we know.</p></div></section>
<section class="sez" id="projects"><div class="largo">{capo('Selected projects')}<ul class="vetrina">{''.join(f'<li><div class="lav"><span class="foto">{img(n,a,"(max-width:620px) 100vw, 58vw")}</span><h3>{t}</h3><p>{p}</p></div></li>' for n,a,t,p in ENP)}</ul></div></section>
<section class="sez buio" id="contact"><div class="largo chiusa"><div><h2>Tell us about your project</h2><p class="intro">What you would like to build or restore, where it is and when you would like to start. Our office is at Via De Amicis 2/3, Certaldo, open Monday to Friday, 8:00 to 16:00.</p></div><div><a class="grande" href="{TELH}">+39 {TEL}</a><a class="grande" href="mailto:{MAIL}">{MAIL}</a></div></div></section>""", lang='en', menu=MENU_EN)
print('crocetti:', len(s.pagine), 'pagine,', len(LAVORI), 'lavori,', len(SCHEDE), 'schede')
