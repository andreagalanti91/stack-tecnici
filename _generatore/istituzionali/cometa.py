"""Sito Cometa. Uso: python3 _generatore/istituzionali/cometa.py"""
import json, os, re
from pezzi_interglass_cometa import *
from cometa_dati import *

MAIL, TEL, TELH = 'info.cometa@faactechnologies.com', '+39 055 8070303', '+390558070303'
MAIL_ASS, TEL_ASS, TEL_ASSH = 'postvendita@cometaspa.com', '+39 055 8070332', '+390558070332'
IND = 'Via L. Da Vinci 116, 50028 Barberino Tavarnelle (FI)'
MAPPA = 'https://www.google.com/maps/search/?api=1&query=CoMETA+Via+Leonardo+Da+Vinci+116+Barberino+Tavarnelle'
FRECCIA = '<svg width="12" height="8" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.500 6 6.500l5-5" fill="none" stroke="currentColor" stroke-width="1.600"/></svg>'
AZ = [('azienda/', 'Chi siamo'), ('azienda/storia/', 'Storia'), ('azienda/ricerca-e-collaudo/', 'Ricerca e collaudo'), ('azienda/certificazioni/', 'Certificazioni'),
      ('azienda/sostenibilita/', 'Sostenibilità'), ('azienda/showroom/', 'Showroom'), ('eventi/', 'Fiere ed eventi'), ('azienda/lavora-con-noi/', 'Lavora con noi')]


class Cometa(Sito):
    def testata(self, attiva):
        def cur(k):
            return ' aria-current="true"' if attiva == k else ''

        def voce(k, nome, dentro, largo=''):
            q = ' qui' if attiva == k else ''
            return (f'<li class="voce{q}"><button class="voce-b" type="button" aria-expanded="false" aria-controls="m-{k}">{nome} {FRECCIA}</button>'
                    f'<div class="tendina {largo}" id="m-{k}">{dentro}</div></li>')
        fam = '<ul class="m-fam">' + ''.join(f'<li><a href="@/prodotti/{k}/"><b>{f[0]}</b><span>{f[1]}</span></a></li>' for k, f in FAMIGLIE.items()) + '</ul>'
        fam += '<ul class="m-lato"><li><a href="@/trova-il-varco/"><b>Trova il varco adatto</b></a></li><li><a href="@/confronta/"><b>Confronta i modelli</b></a></li><li><a href="@/guide/"><b>Guide tecniche</b></a></li><li><a href="@/prodotti/">Tutti i prodotti</a></li></ul>'
        sol = '<ul class="m-sol">' + ''.join(f'<li><a href="@/soluzioni/{s[0]}/">{s[1]}</a></li>' for s in SOLUZIONI) + '</ul>'
        mer = '<ul>' + ''.join(f'<li><a href="@/mercati/{m[0]}/">{m[1]}</a></li>' for m in MERCATI) + '</ul>'
        az = '<ul>' + ''.join(f'<li><a href="@/{p}">{n}</a></li>' for p, n in AZ) + '</ul>'
        return (f'<header class="nav"><div class="nav-in"><a class="logo" href="@/"><img src="@/img/logo.png" width="640" height="130" alt="CoMETA, pagina iniziale"></a>'
                f'<nav id="menu" aria-label="Principale"><ul>{voce("prodotti", "Prodotti", fam, "ampia")}{voce("soluzioni", "Soluzioni", sol, "media")}{voce("mercati", "Mercati", mer)}'
                f'<li><a href="@/realizzazioni/"{cur("realizzazioni")}>Realizzazioni</a></li>{voce("azienda", "Azienda", az)}<li><a href="@/assistenza/"{cur("assistenza")}>Assistenza</a></li>'
                f'<li class="solo-tel"><a href="@/contatti/"{cur("contatti")}>Contatti</a></li></ul></nav>'
                '<a class="cerca-l" href="@/cerca/" aria-label="Cerca nel sito"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.800" aria-hidden="true"><circle cx="9.500" cy="9.500" r="6.500"/><path d="m14.500 14.500 5 5"/></svg></a>'
                '<a class="btn nav-c" href="@/contatti/">Contatti</a>'
                '<button class="nav-apri" type="button" aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><i></i><i></i></button></div></header>')

    def piede(self):
        def col(t, voci):
            return f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in voci) + '</ul></div>'
        return (f'<footer class="piede"><div class="cont"><div class="piede-t"><img src="@/img/logo-bianco.png" width="640" height="130" alt="CoMETA" loading="lazy">'
                f'<address><b>CoMETA S.p.A.</b><br>{IND}<br><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address></div>'
                '<div class="piede-c">' + col('Prodotti', [(f[0], f'@/prodotti/{k}/') for k, f in FAMIGLIE.items()]) +
                col('Mercati', [(m[1], f'@/mercati/{m[0]}/') for m in MERCATI]) +
                col('Strumenti', [('Trova il varco', '@/trova-il-varco/'), ('Confronta i modelli', '@/confronta/'), ('Guide tecniche', '@/guide/'), ('Cerca nel sito', '@/cerca/')]) +
                col('Azienda', [(n, '@/' + p) for p, n in AZ[:6]]) +
                col('Contatti', [('Sede e filiali', '@/contatti/'), ('Assistenza', '@/assistenza/'), ('Rete internazionale', '@/contatti/#rete'), ('LinkedIn', 'https://www.linkedin.com/company/3040672'), ('YouTube', 'https://www.youtube.com/channel/UCid5tsqfxvGVRIXMA0HApNg')]) +
                '</div><div class="piede-f"><p>Una società del gruppo FAAC Technologies. P. IVA 05048340482</p><ul><li><a href="@/privacy/">Privacy</a></li><li><a href="@/cookie/">Cookie</a></li><li><a href="@/segnalazioni/">Segnalazioni e codice etico</a></li><li><a href="@/note/">Note sui materiali</a></li></ul></div></div></footer>')


S = Cometa('cometa', 'CoMETA', '#1b4193', "<circle cx='32' cy='32' r='17' fill='none' stroke='white' stroke-width='5' stroke-dasharray='35 18.400' stroke-dashoffset='-9'/><circle cx='32' cy='32' r='5' fill='white'/>",
           'family=Encode+Sans:wdth,wght@75..125,300..800',
           {'@type': 'Organization', 'name': 'CoMETA S.p.A.', 'telephone': TEL, 'email': MAIL, 'foundingDate': '1986', 'vatID': 'IT05048340482', 'url': 'https://www.cometaspa.com/',
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Via L. Da Vinci 116', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'},
            'parentOrganization': {'@type': 'Organization', 'name': 'FAAC Technologies'}})
im = lambda n, alt, classe='', pigra=True: img(S, n + '.webp', alt, classe, pigra)
P, INDICE = S.pagina, []


def pag(percorso, titolo, descr, corpo, attiva='', tipo='Pagina', parole='', **k):
    INDICE.append([titolo.split(' | ')[0], descr, percorso, tipo, parole])
    P(percorso, titolo, descr, corpo, attiva, **k)


# ---------- piante in scala ----------
def pianta(x, quote=True, persona=True):
    """Pianta schematica in millimetri. La figura umana misura 460 × 280 mm."""
    L, Pr, _, pas = x['mis']
    m = 330 if quote else 40
    c, d = [], pas / 2
    vx, vy, vw, vh = -m if quote else -40, -250 if quote else -40, L + (m + 60 if quote else 80), Pr + (250 + m if quote else 80)
    cx, cy = L / 2, Pr / 2
    pers = f'<g class="pp"><ellipse cx="{cx:g}" cy="{{0}}" rx="230" ry="140"/><circle cx="{cx:g}" cy="{{0}}" r="95"/></g>'
    if x.get('battente') or x.get('roto'):
        w = max(Pr, 60)
        lat = (L - pas) / 2
        c.append(f'<path class="pm" d="M0 0h{lat:g}v{w}H0zM{L-lat:g} 0h{lat:g}v{w}h-{lat:g}z"/>')
        if x.get('battente'):
            c.append(f'<path class="pa" d="M{lat:g} {w}v{pas:g}"/><path class="pt" d="M{lat:g} {w+pas:g}A{pas:g} {pas:g} 0 0 0 {L-lat:g} {w}"/>')
            vh += pas
            pers = pers.format(f'{-190 if not quote else -10:g}') if False else ''
        else:
            c.append(f'<path class="pa" d="M{lat:g} 30v{Pr-60:g}M{L-lat:g} 30v{Pr-60:g}"/><path class="pt" d="M{lat:g} {cy:g}H{L-lat:g}"/>')
            pers = pers.format(f'{cy:g}')
    elif x.get('tondo'):
        import math
        r = L / 2 - 30
        a = math.asin(min(d / r, .99))
        x1, y1 = r * math.sin(a), r * math.cos(a)
        c.append(f'<path class="pg" d="M{cx-x1:.0f} {cy-y1:.0f}A{r:g} {r:g} 0 0 0 {cx-x1:.0f} {cy+y1:.0f}M{cx+x1:.0f} {cy-y1:.0f}A{r:g} {r:g} 0 0 1 {cx+x1:.0f} {cy+y1:.0f}"/>')
        if x.get('girevole'):
            c.append(''.join(f'<path class="pa" d="M{cx:g} {cy:g}l{(r-20)*math.cos(t):.0f} {(r-20)*math.sin(t):.0f}"/>' for t in (math.pi / 4 + i * math.pi / 2 for i in range(4))))
            pers = pers.format(f'{cy + r*.62:.0f}')
        else:
            c.append(f'<path class="po" d="M{cx-x1:.0f} {cy-y1:.0f}A{r:g} {r:g} 0 0 1 {cx+x1:.0f} {cy-y1:.0f}"/><path class="po" d="M{cx-x1:.0f} {cy+y1:.0f}A{r:g} {r:g} 0 0 0 {cx+x1:.0f} {cy+y1:.0f}"/>')
            pers = pers.format(f'{cy:g}')
    else:
        lat = (L - pas) / 2
        c.append(f'<path class="pg" d="M{lat:g} 30H30V{Pr-30:g}H{lat:g}M{L-lat:g} 30H{L-30:g}V{Pr-30:g}H{L-lat:g}"/>')
        c.append(f'<path class="po" d="M{lat:g} 30H{L-lat:g}M{lat:g} {Pr-30:g}H{L-lat:g}"/>')
        pers = pers.format(f'{cy:g}')
    q = ''
    if quote:
        by = vy + vh - m + 70
        ps = f'<path class="pq" d="M0 {by:g}v80M{L} {by:g}v80M0 {by+40:g}H{L}"/><text x="{cx:g}" y="{by+165:g}" text-anchor="middle">{L} mm</text>'
        if Pr > 200:
            ps += f'<path class="pq" d="M-130 0h80M-130 {Pr}h80M-90 0V{Pr}"/><text transform="translate(-160 {cy:g}) rotate(-90)" text-anchor="middle">{Pr} mm</text>'
        a, b = L / 2 - d, L / 2 + d
        ps += f'<path class="pq" d="M{a:g} -90v50M{b:g} -90v50M{a:g} -65H{b:g}"/><text x="{cx:g}" y="-125" text-anchor="middle">{pas} mm</text>'
        if not x.get('battente'):
            pass
        q = ps
    return (f'<svg class="pianta" viewBox="{vx:g} {vy:g} {vw:g} {vh:g}" style="--L:{vw:g}" role="img" aria-label="Pianta di {e(x["nome"])}: {L} per {Pr} millimetri, passaggio {pas} millimetri">'
            f'{"".join(c)}{pers if persona else ""}{q}</svg>')


def riga_prod(x):
    """Voce di elenco: foto scontornata, nome, frase."""
    d = x.get('mis')
    es = f'<span class="pr-d">Passaggio {d[3]} mm{", ingombro " + (("Ø " + str(d[0])) if x.get("tondo") else f"{d[0]} × {d[1]}") + " mm" if d else ""}</span>' if d else ''
    return (f'<li><a href="@/prodotti/{x["id"]}/"><span class="pr-f{" foto" if x["foto"][0].startswith("f-") else ""}">{im(x["foto"][0], "")}</span><b>{x["nome"]}</b><span>{x["frase"]}</span>{es}</a></li>')


def griglia(ids, classe=''):
    v, fatti = [], []
    for i in ids:
        i = ALIAS.get(i, i)
        if i in PER_ID and i not in fatti:
            fatti.append(i)
            v.append(riga_prod(PER_ID[i]))
    return f'<ul class="prod {classe}">{"".join(v)}</ul>'


def chiusa(t, tx, bot=(('Parla con un tecnico', '@/contatti/'), ('Trova il varco adatto', '@/trova-il-varco/'))):
    b = ''.join(f'<a class="btn{" chiaro" if i == 0 else " vuoto"}" href="{u}">{n}</a>' for i, (n, u) in enumerate(bot))
    return f'<section class="chiusa"><div class="cont"><h2>{t}</h2><div><p>{tx}</p><p class="azioni">{b}</p></div></div></section>'


def testa(t, intro, extra=''):
    return f'<header class="testa cont"><h1>{t}</h1><div><p class="intro">{intro}</p>{extra}</div></header>'


def punti(voci, tit=''):
    h = 'h3' if tit else 'h2'
    return f'<section class="punti cont">{f"<h2>{tit}</h2>" if tit else ""}<div class="punti-g">' + ''.join(f'<div><{h}>{a}</{h}><p>{b}</p></div>' for a, b in voci) + '</div></section>'


def fascia(x):
    return f'<div class="fascia">{x}</div>'


def tabella(t, cap=''):
    h, r = t
    return ('<div class="tab-s" tabindex="0" role="region" aria-label="Tabella"><table' + (' class="pila"' if len(h) > 2 else '') + '>' + (f'<caption>{cap}</caption>' if cap else '') + '<thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in h) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td data-l="{h[i]}">{c}</td>' if c else '<td></td>') for i, c in enumerate(z)) + '</tr>' for z in r) + '</tbody></table></div>')


def foto_case(c):
    return f'<li><a href="@/realizzazioni/{c[0]}/">{im(c[5], "")}<b>{c[1]}, {c[2]}</b><span>{c[4]}</span></a></li>'


# ---------- spiegazione dell'interblocco ----------
INTERBLOCCO = '''<section class="inter" id="interblocco"><div class="cont inter-g">
<div class="inter-t"><h2>Una porta si apre solo quando l’altra è chiusa</h2>
<p>È il principio di ogni bussola. Prova i quattro passaggi, con una persona oppure con due.</p>
<fieldset class="inter-q"><legend>Chi entra</legend><label class="chip"><input type="radio" name="chi" value="1" checked><span>Una persona</span></label><label class="chip"><input type="radio" name="chi" value="2"><span>Due persone insieme</span></label></fieldset>
<ol class="passi"><li><button type="button" aria-pressed="true">Attesa</button></li><li><button type="button" aria-pressed="false">Ingresso</button></li><li><button type="button" aria-pressed="false">Verifica</button></li><li><button type="button" aria-pressed="false">Uscita</button></li></ol>
<p class="inter-s" role="status"></p></div>
<div class="inter-d" data-passo="0" data-chi="1"><svg viewBox="0 0 1200 1000" role="img" aria-label="Pianta di una bussola con due porte, una verso l’esterno e una verso l’interno">
<rect class="id" x="0" y="0" width="1200" height="330"/><text x="40" y="70">Interno</text><text x="40" y="950">Esterno</text>
<path class="im" d="M0 300h300v60H0zM900 300h300v60H900z"/>
<path class="ig" d="M390 300H330V760H390M810 300h60v460h-60"/>
<g class="ip ip-i"><path d="M390 300H600"/><path d="M600 300H810"/></g><g class="ip ip-e"><path d="M390 760H600"/><path d="M600 760H810"/></g>
<circle class="il il-i" cx="930" cy="250" r="20"/><circle class="il il-e" cx="930" cy="810" r="20"/>
<g class="iu iu-1"><ellipse rx="115" ry="70"/><circle r="47"/></g><g class="iu iu-2"><ellipse rx="115" ry="70"/><circle r="47"/></g></svg></div></div></section>'''


# ---------- home ----------
def home():
    fam = [('bussole', 'co136-aperta'), ('porte-girevoli', 'co146-180'), ('porte-blindate', 'co155'), ('serrature', 'co404z'), ('centrali', 'cox953'), ('comandi', 'co635'), ('rilevamento', 'hipecf')]
    fl = ''.join(f'<li class="fam-{i}"><a href="@/prodotti/{k}/"><span>{im(f, "")}</span><b>{FAMIGLIE[k][0]}</b><em>{FAMIGLIE[k][1]}</em></a></li>' for i, (k, f) in enumerate(fam))
    mer = ''.join(f'<li><a href="@/mercati/{m[0]}/">{im(m[3], "")}<b>{m[1]}</b><span>{m[2]}</span></a></li>' for m in MERCATI)
    c = f'''<section class="apre"><picture><source media="(max-width:760px)" srcset="@/img/apertura-m.webp"><img src="@/img/apertura.webp" width="2250" height="1965" alt="Porte automatiche e girevole di sicurezza CoMETA all’ingresso di Europa Experience, a Roma" fetchpriority="high"></picture>
<div class="cont"><h1>Decidere chi entra, una persona alla volta</h1><div class="apre-d"><p>Dal 1986 CoMETA progetta e costruisce bussole, porte blindate e serrature di sicurezza. Tutto in Italia, per banche, data center, aeroporti ed edifici pubblici.</p>
<p class="azioni"><a class="btn" href="@/trova-il-varco/">Trova il varco adatto</a><a class="btn vuoto" href="@/prodotti/">Vedi i prodotti</a></p></div></div></section>
{INTERBLOCCO}
<section class="fam cont"><div class="tit"><h2>Dalla serratura all’intero ingresso</h2><p>Porta, meccanica ed elettronica nascono nella stessa azienda e si parlano senza adattatori.</p></div><ul class="fam-g">{fl}</ul></section>
<section class="pieno">{video("control", "Sala di controllo con operatori davanti agli schermi")}<div class="cont"><h2>Un solo punto da cui vedere ogni porta</h2><p>Bussole, serrature e uscite di emergenza inviano stato ed eventi alla stessa centrale. Una porta forzata si vede subito, ovunque si trovi.</p><p class="azioni"><a class="btn chiaro" href="@/soluzioni/centralizzazione/">Come funziona la centralizzazione</a></p></div></section>
<section class="mer"><div class="cont tit"><h2>Ogni luogo ha il suo modo di entrare</h2><p>Partiamo da chi attraversa la porta: clienti, tecnici, viaggiatori, visitatori.</p></div><ul class="mer-g">{mer}</ul></section>
<section class="cas cont"><div class="tit"><h2>Installate in tutto il mondo</h2><p><a class="link" href="@/realizzazioni/">Tutte le realizzazioni</a></p></div>
<div class="cas-1"><a href="@/realizzazioni/global-bank-panama/">{im("f-panama", "Due bussole Co135 affiancate in una filiale di Global Bank a Panama")}</a><div><p class="numero">72</p><h3>bussole per Global Bank, a Panama</h3><p>Installate a partire dal 2010 nelle filiali del paese. Secondo la banca l’investimento si è ripagato in due anni.</p><a class="link" href="@/realizzazioni/global-bank-panama/">Leggi la realizzazione</a></div></div>
<ul class="cas-g">{"".join(foto_case(CAS[k]) for k in ("vobev-salt-lake-city", "borika-bulgaria", "aeroporto-oradea"))}</ul></section>
<section class="casa"><div class="casa-f">{im("f-sede", "La sede CoMETA a Barberino Tavarnelle")}</div><div class="casa-t"><h2>Progettata, costruita e provata qui</h2><p>A Barberino Tavarnelle, tra Firenze e Siena, lavorano ricerca, officina e collaudo. Ogni componente viene controllato prima di uscire. Dal 2021 l’azienda fa parte di FAAC Technologies.</p>
<ul class="cert-r">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in CERT[:6])}</ul><p class="azioni"><a class="btn" href="@/azienda/">Conosci l’azienda</a><a class="btn vuoto" href="@/azienda/certificazioni/">Tutte le certificazioni</a></p></div></section>
{chiusa("Hai una pianta o anche solo una foto dell’ingresso?", "Mandacela con le misure principali. Un tecnico ti risponde con il modello adatto e gli ingombri.")}'''
    pag('', 'CoMETA | Bussole di sicurezza, porte blindate e serrature', 'Dal 1986 CoMETA progetta e costruisce in Italia bussole interbloccate, porte girevoli di sicurezza, porte blindate RC4 e serrature motorizzate.', c, 'home', classe='home')


# ---------- prodotti ----------
def prodotti():
    c = testa('Prodotti', 'Trentacinque schede con misure, classi di resistenza e piante. Se non sai da dove partire, rispondi a quattro domande.',
              '<p class="azioni"><a class="btn" href="@/trova-il-varco/">Trova il varco adatto</a><a class="btn vuoto" href="@/confronta/">Confronta i modelli</a></p>')
    c += '<nav class="salti cont" aria-label="Famiglie">' + ''.join(f'<a href="#{k}">{f[0]}</a>' for k, f in FAMIGLIE.items()) + '</nav>'
    for k, f in FAMIGLIE.items():
        c += f'<section class="blocco cont" id="{k}"><div class="tit"><h2><a href="@/prodotti/{k}/">{f[0]}</a></h2><p>{f[1]}</p></div>{griglia([x["id"] for x in PRODOTTI if x["fam"] == k])}</section>'
    c += chiusa('Non trovi il modello giusto?', 'Costruiamo anche fuori catalogo: scrivici che cosa deve fare la porta e in quale spazio.')
    pag('prodotti/', 'Prodotti | CoMETA', 'Bussole, porte girevoli, porte e pareti blindate, serrature, centrali, consolle, metal detector e biometria.', briciole(('CoMETA', ''), ('Prodotti', None)) + c, 'prodotti')
    for k, f in FAMIGLIE.items():
        xs = [x for x in PRODOTTI if x['fam'] == k]
        c = briciole(('CoMETA', ''), ('Prodotti', 'prodotti/'), (f[0], None)) + testa(f[0], f[3])
        c += fascia({'bussole': video('atrio', 'Atrio di un edificio moderno'), 'porte-girevoli': video('girevole', 'Porta girevole di un ingresso'), 'porte-blindate': video('laser2', 'Taglio laser della lamiera d’acciaio'),
                     'centrali': video('server', 'Corridoio di un data center')}.get(k) or im(f[2], ''))
        c += f'<section class="blocco cont">{griglia([x["id"] for x in xs], "ampio" if len(xs) < 5 else "")}</section>'
        con = [x for x in xs if x.get('mis')]
        if len(con) > 2:
            c += ('<section class="piante"><div class="cont"><div class="tit"><h2>Le piante, tutte nella stessa scala</h2><p>La sagoma al centro è una persona adulta vista dall’alto. In verde il passaggio utile.</p></div><ul>' +
                  ''.join(f'<li><a href="@/prodotti/{x["id"]}/">{pianta(x, quote=False)}<b>{x["nome"]}</b><span>{("Ø " + str(x["mis"][0])) if x.get("tondo") else f"""{x["mis"][0]} × {x["mis"][1]}"""} mm</span></a></li>' for x in con) + '</ul><p class="azioni"><a class="btn" href="@/confronta/">Confrontali fianco a fianco</a></p></div></section>')
        if k == 'bussole':
            c += INTERBLOCCO
        c += chiusa('Quale modello per il tuo ingresso?', 'Bastano larghezza del varco, numero di persone nelle ore di punta e livello di protezione richiesto.')
        pag(f'prodotti/{k}/', f'{f[0]} | CoMETA', f[1], c, 'prodotti', 'Famiglia')
    for x in PRODOTTI:
        scheda(x)


NOMI_FOTO = {'co155s': 'Con spioncino', 'co156': 'Co156.C, cieca', 'co156v': 'Co156.E, vetrata', 'co138-nero-pieno': 'Vetri oscurati', 'co136-aperta': 'Porta aperta',
             'pn7': '02PN7', 'hipecf': 'HIPE/CF', 'hipel': 'HIPE/LARGE', 'cassettiere': 'Cassettiere'}


def sigla(n, x):
    """Didascalia di una foto scontornata, ricavata dal nome del file."""
    if n in NOMI_FOTO:
        return NOMI_FOTO[n]
    m = re.fullmatch(r'co(\d+)(?:-(\d+))?', n)
    if not m:
        return ''
    if m[2]:
        return f'Co{m[1]}.{m[2]}'
    return x['nome'] if f'co{m[1]}' == x['id'] else f'Co{m[1]}'


def scheda(x):
    f = FAMIGLIE[x['fam']]
    fo = x['foto']
    scont = not fo[0].startswith('f-')
    c = briciole(('CoMETA', ''), ('Prodotti', 'prodotti/'), (f[0], f'prodotti/{x["fam"]}/'), (x['nome'], None))
    col = ''
    if x.get('colori'):
        col = ('<fieldset class="colori"><legend>Colore: <output>' + x['colori'][0][1] + '</output></legend>' + ''.join(
            f'<label><input type="radio" name="colore" value="{n}" data-img="{i}"{" checked" if j == 0 else ""}><span style="--t:{t}"></span><span class="nas">{n}</span></label>' for j, (i, n, t) in enumerate(x['colori'])) +
            '</fieldset><p class="mini">Sono foto di prodotti costruiti. Altri colori RAL su richiesta.</p>')
    prima = x['colori'][0][0] if x.get('colori') else fo[0]
    c += (f'<section class="sch"><div class="sch-f{"" if scont else " foto"}">{im(prima, x["nome"] + ", " + x["tipo"].lower(), "sch-i", False)}</div>'
          f'<div class="sch-t"><p class="sch-k">{x["tipo"]}</p><h1>{x["nome"]}</h1><p class="sch-fr">{x["frase"]}</p><p>{x["intro"]}</p>{col}'
          f'<p class="azioni"><a class="btn" href="@/contatti/?prodotto={quote(x["nome"])}">Chiedi un’offerta</a>' +
          (f'<a class="btn vuoto" href="@/confronta/?a={x["id"]}">Confronta</a>' if x.get('mis') else '') + '</p></div></section>')
    c += punti(x['punti'])
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in x['dati'])
    pn = ''
    if x.get('mis'):
        pn = f'<figure class="sch-p">{pianta(x)}<figcaption>Pianta schematica in scala, con una persona adulta. Passaggio utile {x["mis"][3]} mm.</figcaption></figure>'
        if x.get('formati'):
            pn = '<div class="sch-p tre">' + ''.join(f'<figure>{pianta(dict(x, mis=(d, d, 2325, w), nome=n), quote=False)}<figcaption><b>{n}</b>Ø {d} mm, passaggio {w} mm</figcaption></figure>' for n, d, w in x['formati']) + '</div>'
    elif len(fo) > 1:
        pn = f'<figure class="sch-p acc">{im(fo[1], x["nome"])}' + (f'<figcaption>{sigla(fo[1], x)}</figcaption>' if sigla(fo[1], x) not in ('', x['nome']) else '') + '</figure>'
    if x.get('calcolo'):
        pn = ('<form class="calc" id="calc"><h2>Quanti pannelli servono</h2><p class="campo"><label for="k-l">Lunghezza della parete, in metri</label><input id="k-l" type="number" min="0.300" max="60" step="0.100" value="4"></p>'
              '<p class="campo"><label for="k-c">Versione</label><select id="k-c"><option value="72,58">Grado 2</option><option value="100,81">Classe RC3, grado 3</option></select></p><output for="k-l k-c"></output><p class="mini">Stima per pannelli alti 2700 mm con 300 mm a vista, senza porte e aperture.</p></form>')
    c += f'<section class="dati"><div class="cont dati-g"><div><h2>Dati tecnici</h2><dl>{dl}</dl><p class="mini">Dati dalle schede pubblicate da CoMETA. Le configurazioni definitive si confermano in offerta.</p></div>{pn}</div></section>'
    if x.get('tab'):
        c += f'<section class="cont blocco"><h2>I modelli</h2>{tabella(x["tab"])}</section>'
    gal = [n for n in fo[1:] if n.startswith('f-')]
    acc = [n for n in fo[1:] if not n.startswith('f-') and n not in [k[0] for k in x.get('colori', [])]]
    if x.get('mis') is None and acc and pn.find('acc') > 0:
        acc = acc[1:]
    if x.get('mis') is None and gal and pn.find('acc') > 0 and fo[1] == gal[0]:
        gal = gal[1:]
    if gal:
        c += f'<section class="gal n{min(len(gal), 3)}">' + ''.join(im(n, f'{x["nome"]} installato') for n in gal[:3]) + '</section>'
    if len(acc) == 1:
        acc.insert(0, next(n for n in fo if not n.startswith('f-')))
    if acc:
        c += '<section class="cont var"><h2>Le versioni</h2><ul>' + ''.join(f'<li><figure>{im(n, "")}<figcaption>{sigla(n, x)}</figcaption></figure></li>' for n in acc) + '</ul></section>'
    if x.get('nota'):
        c += f'<p class="cont nota">{x["nota"]}</p>'
    if x.get('casi'):
        c += '<section class="cas cont"><h2>Dove è installato</h2><ul class="cas-g">' + ''.join(foto_case(CAS[k]) for k in x['casi']) + '</ul></section>'
    c += '<section class="cont lega"><div><h2>Dove si usa</h2><ul>' + ''.join(f'<li><a href="@/mercati/{u}/">{MER[u][1]}</a></li>' for u in x['usi']) + '</ul></div>'
    ss = [s for s in SOLUZIONI if x['id'] in s[6]]
    if ss:
        c += '<div><h2>In quali soluzioni</h2><ul>' + ''.join(f'<li><a href="@/soluzioni/{s[0]}/">{s[1]}</a></li>' for s in ss) + '</ul></div>'
    c += f'</section><section class="cont blocco"><h2>Si abbina a</h2>{griglia(x["vedi"], "tre")}</section>'
    c += chiusa(f'Parliamo di {x["nome"]}', 'Per un’offerta servono quantità, luogo di installazione e, se possibile, una pianta del varco.', (('Chiedi un’offerta', f'@/contatti/?prodotto={quote(x["nome"])}'), ('Tutti i prodotti', '@/prodotti/')))
    pag(f'prodotti/{x["id"]}/', f'{x["nome"]}, {x["tipo"][0].lower() + x["tipo"][1:] if not x["tipo"].startswith(("Co", "02", "Serie")) else x["tipo"]} | CoMETA', x['frase'] + ' ' + x['intro'].split('. ')[0].rstrip('.') + '.', c, 'prodotti', 'Prodotto',
        x['tipo'] + ' ' + f[0] + ' ' + ' '.join(r[0] for r in x['tab'][1]) if x.get('tab') else x['tipo'] + ' ' + f[0] + ' ' + x.get('rc', ''),
        ld=[{'@type': 'Product', 'name': x['nome'], 'category': f[0], 'description': x['frase'], 'brand': {'@type': 'Brand', 'name': 'CoMETA'}}])


# ---------- strumenti ----------
def dati_js():
    r = []
    for x in PRODOTTI:
        if not x.get('mis'):
            continue
        L, Pr, H, w = x['mis']
        if x['id'] == 'co156':
            w = 1200
        r.append(dict(id=x['id'], n=x['nome'], t=x['tipo'], f=x['frase'], L=L, P=Pr, H=H, w=w, kg=x['kg'], v=x['vetro'], br=x['br'], rc=x.get('rc', ''), ora=x.get('ora', 0), pav=x.get('pav', ''), smonta=x.get('smonta', 0),
                      sedia=1 if w >= 900 else 0, bat=x.get('battente', 0), roto=x.get('roto', 0), gir=x.get('girevole', 0), tondo=x.get('tondo', 0), fam=x['fam'], usi=x['usi'], img=x['foto'][0], pianta=pianta(x, quote=False).replace('\n', '')))
    return r


def strumenti():
    j = json.dumps(dati_js(), ensure_ascii=False).replace('</', '<\\/')
    dati = f'<script type="application/json" id="dati">{j}</script>'
    op = ''.join(f'<option value="{x["id"]}">{x["nome"]}, {x["tipo"].lower()}</option>' for x in PRODOTTI if x.get('mis'))
    sel = ''.join(f'<p class="campo"><label for="s{i}">Modello {i + 1}</label><select id="s{i}"><option value="">Nessuno</option>{op}</select></p>' for i in range(3))
    c = briciole(('CoMETA', ''), ('Confronta i modelli', None)) + testa('Confronta i modelli', 'Scegli fino a tre varchi. Le piante sono disegnate nella stessa scala, nella tabella sono in evidenza le voci che cambiano.')
    c += f'<section class="cont conf"><div class="conf-s">{sel}</div><div class="conf-p" id="conf-p"></div><div class="tab-s" tabindex="0" role="region" aria-label="Confronto"><table id="conf-t"></table></div><p class="azioni"><button class="btn vuoto" type="button" id="copia">Copia il link di questo confronto</button></p><p class="esito" role="status"></p></section>{dati}'
    c += chiusa('Ancora in dubbio tra due modelli?', 'Racconta a un tecnico dove va installato: spesso decide lo spazio, non la classe.')
    pag('confronta/', 'Confronta bussole e porte | CoMETA', 'Confronto tra bussole, porte girevoli e porte blindate CoMETA con piante nella stessa scala.', c, 'prodotti', 'Strumento', 'confronto misure ingombro passaggio')

    def q(nome, leg, voci, nota=''):
        return f'<fieldset><legend>{leg}</legend>{f"<p>{nota}</p>" if nota else ""}' + ''.join(f'<label class="chip"><input type="radio" name="{nome}" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(voci)) + '</fieldset>'
    f = (q('uso', 'Che cosa deve fare il varco?', [('', 'Non so ancora'), ('bussola', 'Far entrare una persona alla volta'), ('flusso', 'Gestire molti passaggi'), ('uscita', 'Servire da uscita di emergenza'), ('chiuso', 'Chiudere un locale riservato')]) +
         q('sedia', 'Devono passare sedie a rotelle o carrelli?', [('', 'Non è necessario'), ('1', 'Sì, almeno 90 cm di passaggio')]) +
         q('rc', 'Serve una classe antieffrazione certificata?', [('', 'Non è richiesta'), ('3', 'RC3 o superiore'), ('4', 'RC4')]) +
         '<fieldset><legend>Quanto è largo lo spazio disponibile?</legend><p class="slitta"><input type="range" id="largh" name="largh" min="100" max="260" step="5" value="260" aria-label="Larghezza disponibile in centimetri"><output for="largh">Oltre 2,50 m</output></p></fieldset>')
    c = briciole(('CoMETA', ''), ('Trova il varco', None)) + testa('Trova il varco adatto', 'Quattro domande. I modelli si riordinano mentre rispondi e accanto a ognuno trovi il motivo.')
    c += f'<section class="cont trova"><form id="trova">{f}<p class="tr-vai"><a class="btn" href="#tr-n">Vedi i modelli</a></p></form><div><p id="tr-n" role="status"></p><ul id="tr-l"></ul><details id="tr-no"><summary>Modelli esclusi e perché</summary><ul></ul></details><p class="mini">È un orientamento sui dati di scheda. La scelta definitiva richiede il sopralluogo e la verifica delle norme applicabili.</p></div></section>{dati}'
    c += chiusa('Mandaci la tua risposta', 'Le risposte che hai dato finiscono già scritte nella richiesta. Aggiungi solo luogo e misure.', (('Invia le mie risposte', '@/contatti/'), ('Confronta i modelli', '@/confronta/')))
    pag('trova-il-varco/', 'Trova il varco adatto | CoMETA', 'Quattro domande per capire quale bussola, porta girevole o porta blindata CoMETA è adatta al tuo ingresso.', c, 'prodotti', 'Strumento', 'selettore scelta guida quale bussola')
    c = briciole(('CoMETA', ''), ('Cerca', None)) + testa('Cerca nel sito', 'Scrivi una sigla, una norma o un luogo.') + '<section class="cont cerca"><form id="cerca" role="search"><label class="nas" for="q">Che cosa cerchi</label><input id="q" type="search" placeholder="Per esempio Co135, RC4, aeroporto" autocomplete="off"></form><p id="ce-n" role="status"></p><ul id="ce-l"></ul></section>'
    P('cerca/', 'Cerca | CoMETA', 'Cerca prodotti, soluzioni, norme e realizzazioni nel sito CoMETA.', c, 'cerca')


# ---------- soluzioni e mercati ----------
def soluzioni():
    c = briciole(('CoMETA', ''), ('Soluzioni', None)) + testa('Soluzioni', 'Dodici problemi concreti e come li risolviamo, mettendo insieme porte, serrature ed elettronica.')
    c += '<section class="cont elenco"><ul>' + ''.join(f'<li><a href="@/soluzioni/{s[0]}/"><span class="el-f">{im(s[3], "")}</span><b>{s[1]}</b><span>{s[2]}</span></a></li>' for s in SOLUZIONI) + '</ul></section>'
    c += chiusa('Il tuo caso non è in elenco?', 'Descrivilo come lo spiegheresti a un collega. Partiamo da lì.')
    pag('soluzioni/', 'Soluzioni di sicurezza | CoMETA', 'Portali, caveau, aree safe, self-banking, controllo accessi, uscite di emergenza, panic room e mezzi forti.', c, 'soluzioni')
    vid = {'portali-di-sicurezza': 'girevole', 'centralizzazione': 'control', 'area-safe': 'laser2', 'controllo-accessi': 'atrio'}
    for i, s in enumerate(SOLUZIONI):
        k, n, fr, f, intro, pt, pr = s
        me = [m for m in MERCATI if k in m[7]]
        alt = [SOLUZIONI[(i + j) % 12] for j in (1, 2, 3)]
        c = briciole(('CoMETA', ''), ('Soluzioni', 'soluzioni/'), (n, None)) + testa(n, fr)
        v = vid.get(k)
        c += fascia(video(v, n)) if v else f'<div class="mezza cont">{im(f, n)}<p>{intro}</p></div>'
        if v:
            c += f'<div class="mezza inv cont">{im(f, n)}<p>{intro}</p></div>'
        c += punti(pt) + f'<section class="blocco cont"><h2>I prodotti che servono</h2>{griglia(pr)}</section>'
        c += '<section class="cont lega">' + (f'<div><h2>Per chi</h2><ul>{"".join(f"""<li><a href="@/mercati/{m[0]}/">{m[1]}</a></li>""" for m in me)}</ul></div>' if me else '') + '<div><h2>Altre soluzioni</h2><ul>' + ''.join(f'<li><a href="@/soluzioni/{a[0]}/">{a[1]}</a></li>' for a in alt) + '</ul></div></section>'
        c += chiusa('Progettiamola sul tuo edificio', 'Un sopralluogo chiarisce quello che una scheda tecnica non può dire.')
        pag(f'soluzioni/{k}/', f'{n} | CoMETA', fr + ' ' + intro.split('. ')[0].rstrip('.') + '.', c, 'soluzioni', 'Soluzione')
    c = briciole(('CoMETA', ''), ('Mercati', None)) + testa('Mercati', 'La stessa porta non va bene per una banca e per un aeroporto. Ecco che cosa cambia.')
    c += '<ul class="mer-g largo-g">' + ''.join(f'<li><a href="@/mercati/{m[0]}/">{im(m[3], "")}<b>{m[1]}</b><span>{m[2]}</span></a></li>' for m in MERCATI) + '</ul>' + chiusa('Lavori in un altro settore?', 'Musei, scuole, carceri, sedi congressuali, industrie: abbiamo costruito varchi anche per loro.')
    pag('mercati/', 'Mercati | CoMETA', 'Sicurezza degli accessi per banche, data center, edifici pubblici, aeroporti, stazioni e negozi.', c, 'mercati')
    for m in MERCATI:
        k, n, fr, f, v, intro, es, so, ca = m
        pr = [x['id'] for x in PRODOTTI if k in x['usi']]
        pr = [x for x in pr if PER_ID[x].get('mis')][:4] + [x for x in pr if not PER_ID[x].get('mis')][:4]
        c = briciole(('CoMETA', ''), ('Mercati', 'mercati/'), (n, None)) + testa(n, fr)
        c += fascia(video(v, n) if v and v != 'bronzo' else im(f, n)) + f'<section class="cont esig"><p class="grande">{intro}</p><div><h2>Le esigenze che incontriamo</h2><ul>{"".join(f"<li>{a}</li>" for a in es)}</ul></div></section>'
        if v:
            c += fascia(im('f-bronzo' if v == 'bronzo' else f, n)) if v != 'server' else fascia(im(f, 'Ricostruzione di un data center con i prodotti CoMETA e FAAC'))
        c += '<section class="cont elenco"><h2>Le soluzioni</h2><ul>' + ''.join(f'<li><a href="@/soluzioni/{a}/"><span class="el-f">{im(SOL[a][3], "")}</span><b>{SOL[a][1]}</b><span>{SOL[a][2]}</span></a></li>' for a in so) + '</ul></section>'
        c += f'<section class="blocco cont"><h2>I prodotti più adatti</h2>{griglia(pr)}</section>'
        if ca:
            z = CAS[ca[0]]
            c += f'<section class="cas cont"><div class="cas-1"><a href="@/realizzazioni/{z[0]}/">{im(z[5], z[1])}</a><div><h2>{z[4]}</h2><p>{z[9][0]}</p><a class="link" href="@/realizzazioni/{z[0]}/">Leggi la realizzazione</a></div></div></section>'
        c += chiusa('Raccontaci il tuo edificio', 'Orari, flussi, ingressi: bastano poche informazioni per una prima proposta.')
        pag(f'mercati/{k}/', f'Sicurezza per {n.lower()} | CoMETA', fr + ' ' + intro.split('. ')[0].rstrip('.') + '.', c, 'mercati', 'Mercato')


def realizzazioni():
    c = briciole(('CoMETA', ''), ('Realizzazioni', None)) + testa('Realizzazioni', 'Sette ingressi, dal corridoio di un operatore telefonico in Oman a un palazzo storico di piazza Venezia.')
    c += '<section class="cont"><ul class="cas-g tutte">' + ''.join(foto_case(x) for x in CASI) + '</ul></section>' + chiusa('Il prossimo può essere il tuo', 'Raccontaci il varco che hai in mente: partiamo dall’installazione che gli somiglia di più.')
    pag('realizzazioni/', 'Realizzazioni | CoMETA', 'Bussole e porte di sicurezza CoMETA installate a Roma, Panama, in Bulgaria, Oman, Romania, Austria e Stati Uniti.', c, 'realizzazioni')
    for i, (k, n, l, set_, t, f, altre, data, num, tx, pr) in enumerate(CASI):
        nx = CASI[(i + 1) % len(CASI)]
        g = altre
        c = briciole(('CoMETA', ''), ('Realizzazioni', 'realizzazioni/'), (n, None)) + testa(t, f'{n}, {l}')
        c += f'<div class="caso-f cont">{im(f, f"{n}: installazione CoMETA", pigra=False)}</div>'
        c += '<section class="cont caso"><dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in num) + f'</dl><div>{"".join(f"<p>{a}</p>" for a in tx)}<p class="mini">Settore: {set_}{". " + data if data else ""}</p></div></section>'
        if g:
            c += f'<section class="gal n{len(g)} cont">' + ''.join(im(a, f'{n}, altra vista') for a in g) + '</section>'
        c += f'<section class="blocco cont"><h2>I prodotti installati</h2>{griglia(pr, "uno" if len(pr) == 1 else "ampio")}</section>'
        c += f'<section class="pross"><a class="cont" href="@/realizzazioni/{nx[0]}/"><span>Prossima realizzazione</span><b>{nx[1]}, {nx[2]}</b></a></section>'
        pag(f'realizzazioni/{k}/', f'{n}, {l} | Realizzazioni CoMETA', t + '. ' + tx[0], c, 'realizzazioni', 'Realizzazione', set_)


# ---------- guide ----------
def guide():
    c = briciole(('CoMETA', ''), ('Guide tecniche', None)) + testa('Guide tecniche', 'Per chi scrive un capitolato o deve scegliere e vuole capire le sigle.')
    c += f'<ul class="mer-g due-g"><li><a href="@/guide/classi-di-sicurezza/">{im("f-safe2", "")}<b>Leggere le classi di sicurezza</b><span>RC, BR, P, FB: che cosa misurano e quando servono.</span></a></li><li><a href="@/guide/come-funziona-una-bussola/">{im("f-bronzo", "")}<b>Come funziona una bussola</b><span>Interblocco, presenza singola, oggetti dimenticati, emergenza.</span></a></li></ul>'
    c += chiusa('Ti serve un testo per il capitolato?', 'Indica il modello e il tipo di gara: ti prepariamo la descrizione tecnica.')
    pag('guide/', 'Guide tecniche | CoMETA', 'Guide alle classi di sicurezza e al funzionamento delle bussole.', c, 'prodotti', 'Guida')
    rc = (['Classe', 'Chi attacca', 'Tempo di resistenza nella prova', 'Dove si usa spesso'], [
        ['RC2', 'Scassinatore occasionale con attrezzi semplici', '3 minuti', 'Uffici, abitazioni'], ['RC3', 'Scassinatore esperto con piede di porco', '5 minuti', 'Ingressi di filiali, negozi'],
        ['RC4', 'Scassinatore esperto con sega, martello, trapano a batteria', '10 minuti', 'Locali tecnici, uscite di emergenza di banche, data center'], ['RC5', 'Attrezzi elettrici', '15 minuti', 'Rischi elevati'], ['RC6', 'Attrezzi elettrici ad alta potenza', '20 minuti', 'Rischi molto elevati']])
    br = (['Classe', 'Arma della prova'], [['BR1', 'Carabina calibro .22 LR'], ['BR2', 'Pistola 9 mm Luger'], ['BR3', 'Revolver .357 Magnum'], ['BR4', 'Revolver .44 Magnum'], ['BR5', 'Fucile 5,56 × 45'], ['BR6', 'Fucile 7,62 × 51'], ['BR7', 'Fucile 7,62 × 51 perforante']])
    pv = (['Classe', 'Che cosa misura'], [['P3A', 'Caduta di una sfera d’acciaio di 4,11 kg da 6 metri'], ['P5A', 'Nove cadute della stessa sfera da 9 metri'], ['P6B', 'Da 31 a 50 colpi di mazza e ascia'], ['P7B', 'Da 51 a 70 colpi'], ['P8B', 'Oltre 70 colpi']])
    voci = [('La S accanto alla classe BR che cosa vuol dire?', 'Che nella prova possono staccarsi schegge dal lato protetto. La sigla NS indica invece assenza di schegge.'),
            ('Se il vetro è P8B, tutta la porta è RC4?', 'No. La classe RC riguarda l’insieme di telaio, anta, vetro e serratura provati insieme. Un vetro resistente su un telaio debole non basta.'),
            ('Che cos’è la classe FB?', 'È l’equivalente della classe BR per porte e serramenti completi, secondo la norma EN 1522. FB3 corrisponde al .357 Magnum, FB4 aggiunge il .44 Magnum.'),
            ('Che cosa vuol dire grado 7 per una serratura?', 'È il livello più alto di sicurezza previsto dalla norma EN 12209 per le serrature meccaniche.')]
    c = briciole(('CoMETA', ''), ('Guide tecniche', 'guide/'), ('Classi di sicurezza', None)) + testa('Leggere le classi di sicurezza', 'Quattro famiglie di sigle che spesso si confondono. Ognuna risponde a una domanda diversa.')
    c += ('<section class="cont guida">'
          f'<div><h2>RC: quanto resiste allo scasso</h2><p>La norma EN 1627 prova la porta completa. Il tempo è quello di contatto degli attrezzi durante la prova.</p>{tabella(rc)}<p><a class="link" href="@/prodotti/porte-blindate/">Porte blindate in classe RC4</a></p></div>'
          f'<div><h2>BR: quale proiettile ferma il vetro</h2><p>La norma EN 1063 riguarda solo il vetro.</p>{tabella(br)}<p><a class="link" href="@/prodotti/bussole/">Bussole con vetri da BR1 a BR3</a></p></div>'
          f'<div><h2>P: quanto resiste il vetro ai colpi</h2><p>Nella norma EN 356 le classi A usano una sfera che cade, le classi B mazza e ascia.</p>{tabella(pv)}</div>'
          f'<div><h2>Domande frequenti</h2>{domande(voci)}<p class="mini">Sintesi divulgativa delle norme europee. Per progetti e capitolati fa fede il testo della norma in vigore.</p></div></section>')
    c += chiusa('Quale classe chiedere nel tuo caso?', 'Dipende dall’assicurazione, dal valore protetto e dal tempo di intervento della vigilanza. Ne parliamo volentieri.')
    pag('guide/classi-di-sicurezza/', 'Classi RC, BR, P e FB spiegate | CoMETA', 'Che cosa significano le classi RC2-RC6, BR1-BR7, P3A-P8B e FB per porte, vetri e serrature di sicurezza.', c, 'prodotti', 'Guida', 'EN 1627 EN 1063 EN 356 EN 1522 RC2 RC3 RC4 BR1 BR2 BR3 BR4 P6B P7B P8B FB3 FB4 antiproiettile antieffrazione', ld=[ld_domande(voci)])
    voci = [('Quante persone passano in un’ora?', 'Con Co135, Co136 e Co140 fino a 350. Con le porte girevoli il flusso è continuo.'),
            ('Che cosa succede se manca la corrente?', 'La batteria tampone tiene in funzione la bussola. Sulla Co135 dura fino a otto ore o duecento passaggi.'),
            ('E se qualcuno dimentica una borsa?', 'La Co135 segnala gli oggetti oltre i 200 grammi, in opzione oltre i 50.'),
            ('Serve scavare il pavimento?', 'Dipende dal modello: si va dai 20 millimetri della Co137 ai 65 della Co136. Le girevoli Co146.N non hanno base.'),
            ('Una bussola basta come uscita di emergenza?', 'Di solito si affianca una porta con maniglione, come la Co156. La valutazione spetta al progettista antincendio.')]
    c = briciole(('CoMETA', ''), ('Guide tecniche', 'guide/'), ('Come funziona una bussola', None)) + testa('Come funziona una bussola', 'Due porte, un controllo in mezzo. Il resto sono dettagli, e i dettagli fanno la differenza.') + INTERBLOCCO
    c += punti([('Presenza singola', 'Celle di carico nel pavimento o sensori volumetrici verificano che dentro ci sia una persona sola.'), ('Metalli', 'Il metal detector integrato può bloccare la seconda porta e invitare a lasciare gli oggetti in cassettiera.'), ('Identità', 'Badge, codice o impronta dicono chi sta entrando. Il consenso può arrivare anche dalla consolle.')], 'I controlli possibili nella cabina')
    c += fascia(im('f-bronzo', 'Tre bussole cilindriche affiancate')) + f'<section class="cont stretto"><h2>Domande frequenti</h2>{domande(voci)}</section>' + chiusa('Vuoi vederne una dal vivo?', 'Nello showroom di Barberino Tavarnelle puoi provarle tutte.', (('Lo showroom', '@/azienda/showroom/'), ('Tutte le bussole', '@/prodotti/bussole/')))
    pag('guide/come-funziona-una-bussola/', 'Come funziona una bussola di sicurezza | CoMETA', 'Interblocco, presenza singola, metal detector e funzionamento in emergenza di una bussola di sicurezza.', c, 'prodotti', 'Guida', 'interblocco antiostaggio batteria flusso', ld=[ld_domande(voci)])


# ---------- azienda ----------
def azienda():
    b = lambda n: briciole(('CoMETA', ''), ('Azienda', 'azienda/'), (n, None))
    c = briciole(('CoMETA', ''), ('Azienda', None)) + testa('Quarant’anni di porte che sanno a chi aprire', 'CoMETA sta per Costruzioni Micro Elettroniche Tecnologicamente Avanzate. Il nome è del 1986, il mestiere è rimasto lo stesso.')
    c += fascia(im('f-sede2', 'Veduta aerea degli stabilimenti CoMETA')) + '''<section class="cont esig"><p class="grande">Progettiamo, produciamo, assembliamo e collaudiamo in Italia. Nello stesso stabilimento nascono la carpenteria, le serrature e l’elettronica che le governa.</p><div><h2>I nostri valori</h2><ul><li>Affidabilità</li><li>Qualità</li><li>Lealtà</li><li>Onestà</li></ul></div></section>'''
    c += punti([('Engineering', 'Progetti su misura e integrazione con l’edificio.'), ('Cabine e portali', 'Bussole, girevoli e rototraslanti.'), ('Controllo accessi', 'Centrali, lettori e software.'), ('Security Locks', 'Serrature motorizzate ed elettroriferme.'), ('Mechatronics', 'Meccanica ed elettronica sullo stesso prodotto.')], 'Cinque divisioni')
    c += f'<section class="casa"><div class="casa-f">{video("laser2", "Taglio laser della lamiera d’acciaio")}</div><div class="casa-t"><h2>Parte di FAAC Technologies</h2><p>Dal 2021 CoMETA appartiene al gruppo FAAC: quaranta società commerciali, diciotto stabilimenti, più di 3.700 persone. Significa ricambi, assistenza e installatori vicino a chi compra, anche lontano dalla Toscana.</p><p class="azioni"><a class="btn vuoto" href="@/contatti/#rete">La rete internazionale</a></p></div></section>'
    c += '<section class="cont lega larga">' + ''.join(f'<div><h2><a href="@/{p}">{n}</a></h2><p>{t}</p></div>' for p, n, t in [
        ('azienda/storia/', 'Storia', 'Dal laboratorio dei fratelli Anselmi al gruppo FAAC.'), ('azienda/ricerca-e-collaudo/', 'Ricerca e collaudo', 'Laboratorio interno, prototipi e prove su ogni componente.'), ('azienda/certificazioni/', 'Certificazioni', 'Otto sistemi di gestione, dalla qualità alla parità di genere.'),
        ('azienda/sostenibilita/', 'Sostenibilità', 'Energia dal tetto, acquisti e responsabilità sociale.'), ('azienda/showroom/', 'Showroom', 'Novecento metri quadrati per provare i prodotti.'), ('azienda/lavora-con-noi/', 'Lavora con noi', 'Le posizioni aperte nel gruppo.')]) + '</section>'
    c += chiusa('Vieni a vedere come lavoriamo', 'Siamo tra Firenze e Siena, a pochi minuti dal raccordo autostradale.', (('Prenota una visita', '@/azienda/showroom/#visita'), ('Contatti', '@/contatti/')))
    pag('azienda/', 'Azienda | CoMETA', 'CoMETA progetta, costruisce e collauda in Italia sistemi per la sicurezza degli accessi. Dal 2021 fa parte di FAAC Technologies.', c, 'azienda')

    c = b('Storia') + testa('Storia', 'Quarant’anni, una valle, un solo mestiere.') + f'<section class="cont storia"><div class="storia-f">{im("f-sede", "La sede CoMETA")}</div><ol>' + ''.join(f'<li><b>{a}</b><div><h2>{t}</h2><p>{x}</p></div></li>' for a, t, x in STORIA) + '</ol></section>'
    c += chiusa('Il prossimo capitolo', 'Ogni nuovo modello nasce da una richiesta che prima non aveva risposta.', (('Raccontaci la tua', '@/contatti/'), ('Le realizzazioni', '@/realizzazioni/')))
    pag('azienda/storia/', 'Storia | CoMETA', 'Dal 1986 a oggi: le prime serrature elettriche, le bussole per le banche, l’ingresso in FAAC Technologies.', c, 'azienda', 'Azienda')

    c = b('Ricerca e collaudo') + testa('Ricerca e collaudo', 'Più del tre per cento del fatturato va in ricerca. Il resto lo fa il collaudo, componente per componente.')
    c += fascia(video('laser2', 'Macchina per il taglio laser al lavoro')) + punti([('Laboratorio interno', 'Prove preliminari di compatibilità elettromagnetica e verifiche per la marcatura CE, prima degli enti esterni.'), ('Prototipi', 'Ogni meccanismo viene costruito e provato prima di entrare in produzione.'), ('Collaudo completo', 'Il controllo riguarda ogni componente, non un campione.')])
    c += f'<section class="casa inv"><div class="casa-f">{im("f-serratura", "Serratura motorizzata montata su una porta blindata")}</div><div class="casa-t"><h2>Due milioni di cicli</h2><p>Le elettroriferme superano i due milioni di aperture senza manutenzione. Su un varco da mille passaggi al giorno sono più di cinque anni.</p><p class="azioni"><a class="btn vuoto" href="@/prodotti/elettroriferme/">Le elettroriferme</a></p></div></section>'
    c += '<section class="cont lega"><div><h2>Con chi lavoriamo</h2><ul class="fermi"><li>CEIA</li><li>ANIMA Confindustria</li><li>ANIE Sicurezza</li><li>OSSIF, ABI</li><li>Bussole Italiane</li></ul></div></section>' + chiusa('Hai una specifica fuori standard?', 'Mandala al nostro ufficio tecnico: ti diciamo che cosa si può fare e in quanto tempo.')
    pag('azienda/ricerca-e-collaudo/', 'Ricerca e collaudo | CoMETA', 'Laboratorio interno, prototipi e collaudo di ogni componente per bussole, porte e serrature.', c, 'azienda', 'Azienda', 'EMC CE laboratorio')

    c = b('Certificazioni') + testa('Certificazioni', 'Otto sistemi di gestione verificati da enti esterni e prove sui singoli prodotti.') + '<section class="cont cert"><h2>L’azienda</h2><dl>' + ''.join(f'<div><dt>{a}</dt><dd>{t}</dd></div>' for a, t in CERT) + '</dl>'
    c += '<h2>I prodotti</h2>' + tabella((['Prodotto', 'Norma', 'Risultato'], [['<a href="@/prodotti/co146/">Co146.N</a>', 'EN 1627', 'RC4, rapporto Istituto Giordano n. 376994'], ['<a href="@/prodotti/co156/">Co156</a>', 'EN 1627, EN 14351-1', 'RC4, marcatura CE'], ['<a href="@/prodotti/co158/">Co158.115.3</a>', 'EN 1627', 'RC3'], ['<a href="@/prodotti/co170/">Co170</a>', 'UNI EN 1143-1', 'Grado 2; versione RC3 in grado 3, rapporto n. 379509'], ['<a href="@/prodotti/co306/">Co301, Co302, Co306</a>', 'EN 12209, EN 1125', 'Grado 7; esodo con maniglione Co3M3']])) + '<p class="mini">Copie dei certificati su richiesta.</p></section>'
    c += chiusa('Ti serve un certificato per una gara?', 'Scrivi quale e per quale prodotto: lo ricevi per email.', (('Richiedi il certificato', '@/contatti/?prodotto=Certificati'), ('Le classi spiegate', '@/guide/classi-di-sicurezza/')))
    pag('azienda/certificazioni/', 'Certificazioni | CoMETA', 'ISO 9001, 14001, 45001, 37001, 27001, SA8000, ISO 20400, UNI/PdR 125 e prove di prodotto.', c, 'azienda', 'Azienda', 'ISO 9001 14001 45001 27001 37001 SA8000 parità di genere Istituto Giordano')

    c = b('Sostenibilità') + testa('Sostenibilità', 'Energia dal tetto, fornitori scelti con criterio, attenzione alle persone.')
    c += f'<section class="casa"><div class="casa-f">{im("f-sede2", "Pannelli fotovoltaici sul tetto dello stabilimento")}</div><div class="casa-t"><h2>1.186 megawattora dal tetto</h2><p>È l’energia prodotta dall’impianto fotovoltaico nei suoi primi undici anni e otto mesi, dal 2010 al 2021. Secondo i calcoli dell’azienda sono 221 tonnellate di petrolio non bruciate e 522 tonnellate di anidride carbonica non emesse.</p></div></section>'
    c += punti([('Ambiente', 'Sistema di gestione certificato ISO 14001.'), ('Acquisti', 'Linea guida ISO 20400 per scegliere i fornitori anche in base al loro impatto.'), ('Persone', 'SA8000 per il lavoro, ISO 45001 per la sicurezza, UNI/PdR 125 per la parità di genere.')])
    c += chiusa('Si ripara, prima di sostituire', 'Ricambi e aggiornamenti software allungano la vita delle porte già installate.', (('Assistenza', '@/assistenza/'), ('Certificazioni', '@/azienda/certificazioni/')))
    pag('azienda/sostenibilita/', 'Sostenibilità | CoMETA', 'Fotovoltaico, acquisti sostenibili, salute e parità di genere in CoMETA.', c, 'azienda', 'Azienda')

    c = b('Showroom') + testa('Showroom', 'Novecento metri quadrati nella prima sede dell’azienda, dove le porte si provano camminandoci dentro.')
    c += f'<section class="show">{im("f-showroom2", "Bussole nello showroom, dietro un telo con la scritta Security Doors")}{im("f-showroom", "Lo showroom con la mappa della rete internazionale", pigra=False)}{im("f-showroom3", "Tornelli e varchi Magnetic")}{im("f-showroom4", "Barriere e accessi pedonali FAAC")}</section>'
    c += '<section class="cont esig"><p class="grande">Bussole, girevoli, porte automatiche e barriere sono collegate e funzionanti. Il progetto è degli architetti Flavio Cambi e Barbara Fitzi, Studio Fonderia 51.</p><div><h2>Tre marchi, un percorso</h2><ul><li>CoMETA, sicurezza fisica</li><li>FAAC, automazioni</li><li>Magnetic, varchi pedonali</li></ul></div></section>'
    c += '<section class="visita" id="visita"><div class="cont due-c"><div><h2>Prenota una visita</h2><p>Scrivi quando vorresti venire e che cosa ti interessa vedere. Prepariamo i modelli prima del tuo arrivo.</p></div>' + modulo(MAIL, 'Visita allo showroom CoMETA', [campo('Nome e cognome', 'Nome e cognome', obbl=True, autoc='name'), campo('Azienda', 'Azienda', autoc='organization'), campo('Email', 'Email', 'email', True, 'email'), campo('Data preferita', 'Data preferita', 'date'), campo('Che cosa vuoi vedere', 'Che cosa vuoi vedere', righe=3)], 'Prepara l’email') + '</div></section>'
    pag('azienda/showroom/', 'Showroom | CoMETA', 'Lo showroom CoMETA, FAAC e Magnetic a Barberino Tavarnelle: 900 metri quadrati per provare porte e varchi.', c, 'azienda', 'Azienda', 'visita')

    c = b('Lavora con noi') + testa('Lavora con noi', 'Cerchiamo persone a cui piace capire perché una cosa funziona.') + fascia(im('f-fiera', 'Lo stand CoMETA in fiera'))
    c += '<section class="cont esig"><p class="grande">Le candidature passano dal portale del gruppo FAAC, dove trovi anche le posizioni nelle altre sedi.</p><div><h2>Posizione segnalata sul sito attuale</h2><ul><li>Progettista elettronico</li></ul><p class="azioni"><a class="btn" href="https://careers.faacgroup.com/" rel="noopener">Vai al portale del gruppo</a></p></div></section>' + chiusa('Vuoi prima conoscerci?', 'Guarda che cosa facciamo e dove finiscono le nostre porte.', (('Le realizzazioni', '@/realizzazioni/'), ('Ricerca e collaudo', '@/azienda/ricerca-e-collaudo/')))
    pag('azienda/lavora-con-noi/', 'Lavora con noi | CoMETA', 'Posizioni aperte in CoMETA e nel gruppo FAAC, con il collegamento al portale delle candidature.', c, 'azienda', 'Azienda', 'carriere candidatura lavoro')

    c = briciole(('CoMETA', ''), ('Fiere ed eventi', None)) + testa('Fiere ed eventi', 'Dove incontrarci e dove siamo stati.') + fascia(im('f-stand', 'Lo stand del gruppo FAAC a una fiera'))
    c += '<section class="cont eventi"><h2>Prossimo appuntamento</h2><p class="ev-1"><b>BAU, Monaco di Baviera</b><span>Dall’11 al 15 gennaio 2027</span><span>Padiglione B3, stand 514</span></p><h2>Nel 2026</h2><ul><li><b>The Security Event, Birmingham</b><span>28–30 aprile</span></li><li><b>PTE, Londra</b><span>17–19 marzo</span></li><li><b>Data Centre World, Londra</b><span>4–5 marzo</span></li></ul></section>'
    c += chiusa('Ci vediamo a Monaco?', 'Scrivi prima della fiera: fissiamo un orario e portiamo la documentazione del tuo progetto.', (('Fissa un incontro', '@/contatti/?prodotto=' + quote('Incontro a BAU 2027')), ('Lo showroom', '@/azienda/showroom/')))
    pag('eventi/', 'Fiere ed eventi | CoMETA', 'CoMETA a BAU Monaco, dall’11 al 15 gennaio 2027, padiglione B3 stand 514.', c, 'azienda', 'Azienda', 'BAU Monaco fiera')


# ---------- assistenza, contatti, note ----------
def servizio():
    voci = [('Quale numero devo dare quando chiamo?', 'La sigla del modello e, se c’è, il numero di matricola sulla targhetta. Servono a preparare subito i ricambi.'),
            ('La porta non è più aggiornata, va sostituita?', 'Spesso no. Molti impianti ricevono aggiornamenti software e parti nuove.'),
            ('Chi installa?', 'Centri autorizzati e tecnici formati da CoMETA. In Italia opera il consorzio CICoS, isole comprese.'),
            ('Fate formazione?', 'Sì, corsi per installatori e per il personale che usa la porta ogni giorno.')]
    c = briciole(('CoMETA', ''), ('Assistenza', None)) + testa('Assistenza', 'Una porta di sicurezza ferma è un problema. Ecco a chi rivolgersi, subito.')
    c += f'<section class="cont pronto"><a href="tel:{TEL_ASSH}"><span>Telefono dell’assistenza</span><b>{TEL_ASS}</b></a><a href="mailto:{MAIL_ASS}"><span>Email postvendita</span><b>{MAIL_ASS}</b></a></section>'
    c += f'<section class="casa"><div class="casa-f">{im("f-austria4", "Due tecnici montano una porta girevole", "alta")}</div><div class="casa-t"><h2>Dalla progettazione al ricambio</h2><ul class="spunte"><li>Consulenza in fase di progetto e documenti per il capitolato</li><li>Installazione e manutenzione con centri autorizzati</li><li>Supporto telefonico e intervento sul posto</li><li>Aggiornamenti software</li><li>Formazione per installatori</li></ul></div></section>'
    c += punti([('CICoS', 'Il consorzio nato nel 1999 per l’assistenza tecnica copre tutta l’Italia, isole comprese. <a href="https://www.cicos.it" rel="noopener">www.cicos.it</a>'), ('Nel mondo', 'Le società del gruppo FAAC e i distributori autorizzati seguono i clienti fuori dall’Italia.'), ('Prima di chiamare', 'Controlla l’alimentazione, il pulsante di emergenza e che nulla ostacoli le ante.')])
    c += '<section class="visita"><div class="cont due-c"><div><h2>Apri una richiesta</h2><p>Più dettagli scrivi, meno passaggi servono. Una foto dell’etichetta si può allegare direttamente all’email.</p></div>' + modulo(MAIL_ASS, 'Richiesta di assistenza', [
        campo('Nome e cognome', 'Nome e cognome', obbl=True, autoc='name'), campo('Azienda', 'Azienda', obbl=True, autoc='organization'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Email', 'Email', 'email', True, 'email'),
        campo('Modello', 'Modello o matricola'), campo('Stato', 'Stato della porta', opzioni=['Funziona con un difetto', 'Ferma, varco chiuso', 'Ferma, varco aperto', 'Manutenzione programmata']), campo('Luogo', 'Indirizzo dell’impianto', largo=True), campo('Che cosa succede', 'Che cosa succede', righe=4, obbl=True)], 'Prepara l’email') + '</div></section>'
    c += f'<section class="cont stretto"><h2>Domande frequenti</h2>{domande(voci)}</section>'
    pag('assistenza/', 'Assistenza | CoMETA', 'Assistenza tecnica, ricambi, aggiornamenti e formazione per porte e bussole CoMETA.', c, 'assistenza', 'Servizio', 'manutenzione ricambi CICoS guasto', ld=[ld_domande(voci)])

    fil = [('Milano', 'Via Pellizza da Volpedo 40<br>20092 Cinisello Balsamo (MI)', '02 255516', '+3902255516'), ('Padova', 'Via dell’Industria 64<br>35129 Padova', '049 8966592', '+390498966592')]
    est = [('Panama', 'Bussole Italiane S.A.', 'Calle 50, Edificio Los Leones', '+507 389 3196'), ('Francia', 'FAAC Entrance Solutions France', '560 avenue Marguerite Perey, 77127 Lieusaint', '+33 6 47 21 06 13'),
           ('Stati Uniti', 'Online River, Security Entrances', '606 Post Road East, Suite 723, Westport CT 06880', '+1 203 801 5900'), ('Australia', 'FAAC Technologies Australia', '38 Metrolink Circuit, Campbellfield VIC 3061', '1300 322 228')]
    c = briciole(('CoMETA', ''), ('Contatti', None)) + testa('Contatti', 'Per un’offerta, un sopralluogo o una domanda tecnica.')
    c += f'<section class="cont due-c contatti"><div><h2>Sede</h2><p class="grande"><a href="tel:{TELH}">{TEL}</a></p><p class="grande"><a href="mailto:{MAIL}">{MAIL.replace("@", "<wbr>@")}</a></p><p>{IND}<br><a class="link" href="{MAPPA}" rel="noopener">Apri nella mappa</a></p><p>Assistenza: <a href="tel:{TEL_ASSH}">{TEL_ASS}</a></p><h2>Filiali</h2>' + ''.join(f'<p class="fil"><b>{a}</b><br>{i}<br><a href="tel:{h}">{t}</a></p>' for a, i, t, h in fil) + '</div>'
    c += modulo(MAIL, 'Richiesta dal sito CoMETA', [campo('Nome e cognome', 'Nome e cognome', obbl=True, autoc='name'), campo('Azienda', 'Azienda o ente', autoc='organization'), campo('Email', 'Email', 'email', True, 'email'), campo('Telefono', 'Telefono', 'tel', autoc='tel'),
                campo('Argomento', 'Prodotto o argomento', largo=True), campo('Larghezza', 'Larghezza del varco in cm', 'number'), campo('Settore', 'Settore', opzioni=['Non indicato'] + [m[1] for m in MERCATI] + ['Altro']), campo('Messaggio', 'Di che cosa hai bisogno', righe=5, obbl=True)], 'Prepara l’email', dopo='<p class="mini largo">Puoi allegare pianta e foto direttamente all’email prima di inviarla.</p>') + '</section>'
    c += '<section class="rete" id="rete"><div class="cont"><div class="tit"><h2>Rete internazionale</h2><p>Distributori e società del gruppo che seguono i prodotti CoMETA. Per gli altri paesi scrivi alla sede.</p></div><ul>' + ''.join(f'<li><h3>{a}</h3><p>{n}<br>{i}<br><a href="tel:{re.sub("[^+0-9]", "", t)}">{t}</a></p></li>' for a, n, i, t in est) + '</ul></div></section>'
    pag('contatti/', 'Contatti | CoMETA', 'Sede di Barberino Tavarnelle, filiali di Milano e Padova, distributori nel mondo.', c, 'contatti', 'Servizio', 'telefono email indirizzo Milano Padova Panama Francia Stati Uniti Australia')

    def testo(percorso, nome, descr, blocchi):
        P(percorso, f'{nome} | CoMETA', descr, briciole(('CoMETA', ''), (nome, None)) + testa(nome, descr) + '<section class="cont testo">' + ''.join(f'<h2>{a}</h2><p>{t}</p>' for a, t in blocchi) + '</section>')
    testo('privacy/', 'Privacy', 'Come trattiamo i dati di chi ci scrive da questo sito.', [('Titolare', f'CoMETA S.p.A., {IND}, {MAIL}.'), ('Dati raccolti', 'I moduli di questo sito preparano un’email nel tuo programma di posta. Nessun dato viene salvato o trasmesso dalla pagina. Riceviamo solo quello che decidi di inviare.'),
          ('Uso e conservazione', 'Usiamo i dati per rispondere alla richiesta e per gli adempimenti che ne derivano, per il tempo necessario.'), ('Diritti', 'Puoi chiedere accesso, correzione o cancellazione scrivendo all’indirizzo indicato, e presentare reclamo al Garante per la protezione dei dati personali.'), ('Nota', 'Testo provvisorio della proposta: prima della pubblicazione definitiva va sostituito con l’informativa ufficiale dell’azienda.')])
    testo('cookie/', 'Cookie', 'Questo sito non usa cookie di profilazione e non raccoglie statistiche.', [('Memoria del browser', 'Il sito ricorda sul tuo dispositivo soltanto se hai fermato le animazioni. L’informazione non viene inviata a nessuno.'), ('Servizi esterni', 'I caratteri tipografici sono caricati da Google Fonts, che riceve l’indirizzo IP della richiesta.')])
    testo('segnalazioni/', 'Segnalazioni e codice etico', 'Come segnalare in modo riservato un comportamento scorretto.', [('Portale delle segnalazioni', 'Le segnalazioni si inviano dal <a href="https://customer-portal.smartintegrityplatform.com/IT/faacgroup-237/third-party/home" rel="noopener">portale del gruppo FAAC</a>.'), ('Organismo di vigilanza', 'Per il modello organizzativo previsto dal D.Lgs. 231/2001 si può scrivere a <a href="mailto:odv231@faactechnologies.com">odv231@faactechnologies.com</a>.'), ('Codice etico', 'Il codice etico si applica a dipendenti, fornitori e partner. La copia aggiornata è disponibile su richiesta.')])
    testo('note/', 'Note sui materiali', 'Da dove vengono testi, foto e video di questa proposta.', [('Che cos’è', 'È una proposta di nuovo sito, non il sito ufficiale di CoMETA. Il sito ufficiale è <a href="https://www.cometaspa.com/" rel="noopener">www.cometaspa.com</a>.'), ('Foto e dati', 'Foto dei prodotti, misure e classi provengono dal sito ufficiale. Le piante sono schemi disegnati sulle misure pubblicate.'), ('Video', 'I video mostrano ambienti e lavorazioni del settore, non le sedi o gli impianti di CoMETA. Provengono da Pexels (38779100, 7140928, 40849292, 5354706, 31011799) e Mixkit (4642), con licenza che ne permette l’uso.')])


home(); prodotti(); strumenti(); soluzioni(); realizzazioni(); guide(); azienda(); servizio()
S.pulisci()
with open(os.path.join(S.out, 'indice.json'), 'w', encoding='utf-8') as f:
    json.dump(INDICE, f, ensure_ascii=False, separators=(',', ':'))
print(len(S.pagine), 'pagine')
