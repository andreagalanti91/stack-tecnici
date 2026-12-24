"""Sito Italnoleggi. Uso: python3 _generatore/istituzionali/italnoleggi.py"""
import json, math
from pezzi_italnoleggi_frameco import *
from italnoleggi_dati import *

MAIL, TEL, TELH = 'info@italnoleggi.com', '0815 283 932', '+390815283932'
SOCIAL = [('Facebook', 'https://www.facebook.com/italnoleggisrl'), ('Instagram', 'https://www.instagram.com/italnoleggiofficial'),
          ('LinkedIn', 'https://www.linkedin.com/company/italnoleggi'), ('YouTube', 'https://www.youtube.com/channel/UCktwyef7e697CvCCYQs99Zw')]
GIU = '<svg width="12" height="8" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.500 6 6.500l5-5" fill="none" stroke="currentColor" stroke-width="1.700"/></svg>'
LENTE = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="9.500" cy="9.500" r="6.500"/><path d="m14.500 14.500 5 5"/></svg>'
ELENCO = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 3h12v16H5zM8.500 8h5M8.500 12h5"/></svg>'
AZIENDA = [('azienda/', 'Chi siamo'), ('marchi/', 'Marchi'), ('dealer/', 'Sedi e dealer'), ('eventi/', 'Eventi e fiere'), ('lavora-con-noi/', 'Lavora con noi')]
SERVIZI = [('noleggio/', 'Noleggio', 'Breve, lungo e con operatore già formato da voi'), ('assistenza/', 'Assistenza', 'Telefono, officina mobile, officina autorizzata'),
           ('trasporto/', 'Consegna e ritiro', 'In tutta Italia, con personale interno'), ('prova-macchina/', 'Prova la macchina', 'Gratis, da noi o in cantiere'), ('formazione/', 'Formazione', 'Corsi e patentini')]
SERVIZI[0] = ('noleggio/', 'Noleggio', 'Come funziona e quali macchine')
FILA = ['imer-speedy', 'ammann-atr-30', 'imer-airone-200-neo', 'imer-expert-7510-x', 'imer-syntesi-250', 'imer-koine-4-evo', 'gruppo-selini-nr860p', 'cormidi-cmf-1500-spec-3', 'imer-im-r-13-t',
        'ammann-arx-26-2', 'imer-im-r-20-da', 'takeuchi-tb260', 'hidromek-hmk-102-b-supra', 'weycor-ar-640', 'hidromek-hmk-600-mg', 'hidromek-hmk-230-nlc-monolitico', 'hidromek-hmk-310-nlc-monolitico', 'hidromek-hmk-520-lc-hd']
per_fam = {k: [m for m in MACCHINE if m['fam'] == k] for k in FAMIGLIE}
for m in MACCHINE:
    m['kv'] = misura_chiave(m)
N_NOL = sum(m['nol'] for m in MACCHINE)


class Italnoleggi(SitoLingue):
    def testata(self, attiva):
        def voce(k, nome, dentro, classe=''):
            return (f'<li class="voce{" qui" if attiva == k else ""}"><button class="voce-b" type="button" aria-expanded="false" aria-controls="m-{k}">{nome} {GIU}</button>'
                    f'<div class="tendina {classe}" id="m-{k}"><div class="ten-in">{dentro}</div></div></li>')
        fam = '<ul class="t-fam">' + ''.join(
            f'<li><a href="@/macchine/{k}/"><span class="t-i"><img src="@/img/m/{f[3]}-s.webp" alt="" width="{PER_ID[f[3]]["s"][0]}" height="{PER_ID[f[3]]["s"][1]}" loading="lazy" decoding="async"></span><span><b>{f[0]}</b><small>{len(per_fam[k])} modelli</small></span></a></li>'
            for k, f in FAMIGLIE.items()) + '</ul>'
        fam += '<ul class="t-lato"><li><a href="@/macchine/">Tutto il catalogo</a></li><li><a href="@/confronta/">Confronta due o tre macchine</a></li><li><a href="@/marchi/">Cerca per marchio</a></li><li><a href="@/macchine/?nol=1">Solo a noleggio</a></li></ul>'
        lav = '<ul class="t-sem">' + ''.join(f'<li><a href="@/lavori/{l[0]}/"><b>{l[1]}</b><small>{l[4]}</small></a></li>' for l in LAVORI) + '</ul>'
        ser = '<ul class="t-sem">' + ''.join(f'<li><a href="@/{p}"><b>{n}</b><small>{d}</small></a></li>' for p, n, d in SERVIZI) + '</ul>'
        az = '<ul class="t-sem">' + ''.join(f'<li><a href="@/{p}"><b>{n}</b></a></li>' for p, n in AZIENDA) + '</ul>'
        cur = ' aria-current="page"' if attiva == 'contatti' else ''
        return (f'<header class="nav"><div class="nav-in"><a class="logo" href="@/"><img src="@/img/logo.webp" width="1280" height="186" alt="Italnoleggi, pagina iniziale"></a>'
                f'<nav id="menu" aria-label="Principale"><ul>{voce("macchine", "Macchine", fam, "larga")}{voce("lavori", "Per lavoro", lav)}{voce("servizi", "Servizi", ser)}{voce("azienda", "Azienda", az, "stretta")}'
                f'<li><a href="@/contatti/"{cur}>Contatti</a></li></ul></nav>'
                f'<a class="ico" href="@/macchine/#cerca" aria-label="Cerca una macchina">{LENTE}</a>'
                f'<a class="lista-b" href="@/lista/">{ELENCO}<span class="lista-t">Lista cantiere</span><span class="lista-n" hidden></span></a>'
                '<button class="nav-apri" type="button" aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><i></i><i></i></button></div></header>')

    def piede(self):
        sedi = ''.join(f'<li><h2>{s[1]}</h2><p>{s[2]}<br>{s[3]}</p><p><a href="tel:{s[5]}">{s[4]}</a><br><a href="mailto:{s[6]}">{s[6]}</a></p></li>' for s in SEDI)

        def col(t, v):
            return f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{p}">{n}</a></li>' for p, n in v) + '</ul></div>'
        return ('<footer class="piede"><div class="in"><ul class="p-sedi">' + sedi + '</ul><div class="p-col">'
                + col('Macchine', [(f'@/macchine/{k}/', f[0]) for k, f in FAMIGLIE.items()])
                + col('Per lavoro', [(f'@/lavori/{l[0]}/', l[1]) for l in LAVORI])
                + col('Servizi', [('@/' + s[0], s[1]) for s in SERVIZI] + [('@/lista/', 'Lista cantiere'), ('@/confronta/', 'Confronta')])
                + col('Azienda', [('@/' + p, n) for p, n in AZIENDA] + [('@/contatti/', 'Contatti')] + SOCIAL_V)
                + '</div><div class="p-fine"><p>Italnoleggi S.r.l., P. IVA 06633341216</p><ul><li><a href="@/privacy/">Privacy</a></li><li><a href="@/cookie/">Cookie</a></li><li><a href="@/note/">Note su dati e immagini</a></li></ul></div></div></footer>')


SOCIAL_V = [(u, n) for n, u in SOCIAL]
S = Italnoleggi('italnoleggi', 'Italnoleggi', '#20316d', "<path d='M16 14h9v36h-9z' fill='%23fff'/><path d='M31 14h9l9 21V14h0v36h-8l-10-22v22h0z' fill='%235fb0ea'/>".replace('%23', '#'),
                'family=Blinker:wght@400;600;700;800',
                {'@type': 'Organization', 'name': 'Italnoleggi S.r.l.', 'url': 'https://italnoleggi.com', 'telephone': TELH, 'email': MAIL, 'vatID': 'IT06633341216', 'sameAs': [u for _, u in SOCIAL],
                 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Salceto 91', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'postalCode': '53036', 'addressCountry': 'IT'},
                 'department': [{'@type': 'LocalBusiness', 'name': 'Italnoleggi, ' + s[1], 'telephone': s[5], 'email': s[6], 'address': s[2] + ', ' + s[3]} for s in SEDI[:2]]})
IMG = lambda *a, **k: img(S, *a, **k)


def foto(m, piccola=True, classe='', pigra=True, alt=None):
    w, h = m['s'] if piccola else m['g']
    c = ' '.join(x for x in (classe, 'piena' if m['foto'] else 'scont') if x)
    return (f'<img class="{c}" src="@/img/m/{m["id"]}{"-s" if piccola else ""}.webp" width="{w}" height="{h}" alt="{e(m["nome"] if alt is None else alt)}"'
            + (' loading="lazy" decoding="async">' if pigra else ' fetchpriority="high">'))


def misura_testo(m):
    if m['kv'] is None:
        return ''
    et, un, _, _ = MISURE[m['fam']]
    corto = {'Profondità di scavo': 'Scava a', 'Altezza di lavoro': 'Lavora a', 'Portata': 'Porta', 'Potenza': 'Eroga'}[et]
    return f'{corto} {it(m["kv"])} {un}'


def scheda(m, livello='h3'):
    dati = ' '.join(f'data-{k}="{v}"' for k, v in (('id', m['id']), ('fam', m['fam']), ('g', e(m['gruppo'])), ('marca', e(m['marca'])), ('peso', int(m['peso'] or 0)), ('kv', m['kv'] or 0), ('nol', int(m['nol'])), ('el', int(m['el']))))
    righe = [x for x in (peso_leggibile(m['peso']), misura_testo(m)) if x]
    return (f'<li class="mac" {dati}><a href="@/macchine/{m["id"]}/"><span class="palco">{foto(m, alt="")}</span><{livello} class="mac-n">{e(m["nome"])}</{livello}>'
            f'<span class="mac-g">{e(m["gruppo"])}{", elettrico" if m["el"] and "elettric" not in m["gruppo"].lower() else ""}</span>'
            + (f'<span class="mac-m">{"".join(f"<span>{r}</span>" for r in righe)}</span>' if righe else '')
            + f'</a>{"<span class=etic>Noleggio</span>" if m["nol"] else ""}<button class="agg" type="button" data-id="{m["id"]}" data-nome="{e(m["nome"])}" aria-pressed="false" aria-label="Aggiungi {e(m["nome"])} alla lista cantiere"><span>Aggiungi alla lista</span></button></li>')


def testa(bri, h1, intro, extra='', classe=''):
    return f'<div class="testa {classe}"><div class="in">{briciole(*bri)}<h1>{h1}</h1><div class="testa-t"><p class="intro">{intro}</p>{extra}</div></div></div>'


def invito(titolo, testo, azioni):
    return f'<section class="invito"><div class="in"><h2>{titolo}</h2><div><p>{testo}</p><p class="azioni">{azioni}</p></div></div></section>'


INVITO = invito('Dicci che lavoro devi fare', 'Un referente commerciale risponde con la macchina adatta, il prezzo e i tempi di consegna. Il sopralluogo e il preventivo sono gratuiti.',
                f'<a class="btn" href="@/contatti/">Chiedi un preventivo</a><a class="btn vuoto" href="tel:{TELH}">Chiama {TEL}</a>')


def scena(nome, alt, h1, testo, azioni='', classe='', bri=''):
    m = video(nome, alt) if nome and os.path.exists(os.path.join(S.out, 'video', nome + '.mp4')) else ''
    return f'<section class="scena {classe}">{m}<div class="scena-t"><div class="in">{bri}<h1>{h1}</h1><p>{testo}</p>{azioni}</div></div></section>'


# ---------- HOME ----------
def home():
    cerca = ('<form class="cerca-g" action="@/macchine/" role="search"><label class="nas" for="q">Cerca una macchina</label>'
             '<input id="q" name="q" type="search" placeholder="Per esempio: mini escavatore" autocomplete="off" aria-describedby="sugg-t"><button class="btn" type="submit">Cerca</button>'
             '<div class="sugg" hidden></div><p class="nas" id="sugg-t" role="status"></p></form>'
             '<p class="scena-l">Oppure scegli il lavoro: ' + ', '.join(f'<a href="@/lavori/{l[0]}/">{l[1].split(" e ")[0].split(" di ")[0].lower() if l[0] != "quota" else "lavori in quota"}</a>' for l in LAVORI) + '.</p>')
    b = scena('terra', 'Cantiere visto dall\'alto: una macchina spiana il terreno', '<span>Dietro ogni macchina,</span> <span>la nostra officina</span>', 'Noleggio e vendita di macchine per edilizia, industria, logistica e agricoltura. I&nbsp;nostri tecnici rispondono al telefono e, quando serve, arrivano in cantiere con il furgone attrezzato.', cerca, 'alta')
    # fila in scala di peso
    pezzi = ''
    for i in reversed(FILA):
        m = PER_ID[i]
        lato = 17 * (m['peso'] ** (1 / 3))
        w = lato * math.sqrt(m['g'][0] / m['g'][1])
        pezzi += (f'<li style="--w:{w:.0f}"><a href="@/macchine/{i}/">{foto(m, piccola=w < 200, alt="")}<span class="fila-n"><b>{e(m["nome"])}</b><span>{peso_leggibile(m["peso"])}</span></span></a></li>')
    b += ('<section class="sez fila-s" aria-labelledby="h-fila"><div class="in tit"><h2 id="h-fila">Da 54 tonnellate a 18 chili</h2>'
          f'<p>In catalogo ci sono {len(MACCHINE) - 3} macchine di 13 marchi. Qui ne vedi diciotto in fila, dalla più pesante alla più leggera. Tocca quella che ti serve.</p></div>'
          f'<div class="fila-c"><button class="fila-b" type="button" data-d="-1" aria-label="Macchine più pesanti" disabled>{FRE_S}</button><button class="fila-b" type="button" data-d="1" aria-label="Macchine più leggere">{FRE_D}</button></div>'
          f'<div class="fila" tabindex="0" role="region" aria-label="Macchine in ordine di peso"><ul>{pezzi}</ul></div><p class="in mini">Le proporzioni sono indicative: la grandezza segue il peso operativo.</p></section>')
    # lavori
    t = ''
    for l in LAVORI:
        if l[2]:
            med = video(l[2], l[3])
        else:
            med = f'<div class="fisso"><span class="palco">{foto(PER_ID["rcm-supra-e"], piccola=False, alt="")}</span></div>'
        t += f'<li class="lav l-{l[0]}">{med}<div class="lav-t"><h3><a href="@/lavori/{l[0]}/">{l[1]}</a></h3><p>{l[4]}</p></div></li>'
    b += f'<section class="sez" aria-labelledby="h-lav"><div class="in"><div class="tit"><h2 id="h-lav">Parti dal lavoro, non dal modello</h2><p>Sette percorsi con le macchine che servono davvero, le domande da farsi prima e il patentino richiesto.</p></div><ul class="lavori">{t}</ul></div></section>'
    # famiglie
    fam = ''.join(f'<li><a href="@/macchine/{k}/"><span class="palco">{foto(PER_ID[f[3]], alt="")}</span><b>{f[0]}</b><small>{f[1]}</small></a></li>' for k, f in FAMIGLIE.items() if k != 'usato')
    b += f'<section class="sez grigia" aria-labelledby="h-fam"><div class="in"><div class="tit"><h2 id="h-fam">Il parco macchine</h2><p>Dodici famiglie. Ogni macchina ha la sua scheda con dati, foto e il confronto con le altre della stessa gamma.</p></div><ul class="fam">{fam}</ul><p class="azioni"><a class="btn" href="@/macchine/">Apri tutto il catalogo</a><a class="btn vuoto" href="@/macchine/?nol=1">Solo le macchine a noleggio</a></p></div></section>'
    # lista cantiere
    b += ('<section class="sez" aria-labelledby="h-lis"><div class="in due"><div><h2 id="h-lis">Una lista sola per tutto il cantiere</h2><p class="intro">Metti insieme le macchine che ti servono, scrivi le date e il luogo, e manda un\'unica richiesta. Niente telefonate separate per ogni mezzo.</p>'
          '<p class="azioni"><a class="btn" href="@/lista/">Apri la lista cantiere</a><a class="btn vuoto" href="@/confronta/">Confronta le macchine</a></p></div>'
          '<ol class="passi"><li><h3>Aggiungi le macchine</h3><p>Il pulsante è in ogni scheda del catalogo. La lista resta sul tuo dispositivo.</p></li><li><h3>Scrivi date e luogo</h3><p>Indica se vuoi noleggiare o comprare, e se ti serve la consegna.</p></li><li><h3>Invia alla filiale</h3><p>Napoli o Salerno per il sud, Poggibonsi per il resto.</p></li></ol></div></section>')
    # assistenza
    b += ('<section class="spezza" aria-labelledby="h-ass">' + video('officina', 'Meccanico al lavoro sul motore di un mezzo pesante') + '<div class="spezza-t"><h2 id="h-ass">Se la macchina si ferma, ci muoviamo noi</h2>'
          '<p>Una squadra dedicata risponde al telefono e risolve subito quello che si può risolvere a voce. Per il resto parte il furgone officina.</p>'
          '<dl class="fatti"><div><dt>24 ore</dt><dd>il tempo massimo per intervenire se si rompe il motore</dd></div><div><dt>14 marchi</dt><dd>per cui siamo centro assistenza autorizzato</dd></div><div><dt>Un\'altra macchina</dt><dd>se il danno è grave, sostituiamo il mezzo</dd></div></dl>'
          '<p class="azioni"><a class="btn chiaro" href="@/assistenza/">Come funziona l\'assistenza</a></p></div></section>')
    # marchi
    lg = ''.join(f'<li><a href="@/marchi/{k}/">{IMG(v[1], v[0])}</a></li>' for k, v in MARCHI.items() if v[1]) + ''.join(f'<li><a href="@/marchi/#altri">{IMG(v[1], v[0])}</a></li>' for v in ALTRI_MARCHI)
    b += f'<section class="sez" aria-labelledby="h-mar"><div class="in"><div class="tit"><h2 id="h-mar">Marchi scelti, ricambi e officina autorizzata</h2><p>Distribuiamo Hidromek, Morooka, Sinoboom e Weycor. Siamo concessionari Takeuchi e Cormidi in Campania.</p></div><ul class="loghi">{lg}</ul></div></section>'
    # formazione + prova
    b += ('<section class="coppia"><article>' + IMG('corso-ple.webp', 'Corso pratico in capannone con una piattaforma aerea al lavoro') + '<div><h2>Patentini e corsi</h2><p>Piattaforme, carrelli, escavatori: scopri quale abilitazione serve per la tua macchina e quante ore dura.</p><p><a class="btn" href="@/formazione/">Trova il patentino</a></p></div></article>'
          '<article>' + IMG('fila.webp', 'Fila di escavatori Takeuchi rossi e bianchi in un capannone') + '<div><h2>Provala prima di comprarla</h2><p>Il test è gratuito: in sede da noi, oppure nella tua azienda con la macchina che ti interessa.</p><p><a class="btn" href="@/prova-macchina/">Prenota una prova</a></p></div></article></section>')
    b += INVITO.replace('class="invito"', 'class="invito stacco"')
    S.pagina('', 'Italnoleggi: noleggio, vendita e assistenza di macchine da cantiere', 'Escavatori, piattaforme aeree, carrelli, rulli e attrezzature a noleggio e in vendita. Catalogo con 439 macchine, officina mobile, consegna in tutta Italia.', b, 'home', classe='home',
             prima='<link rel="preload" as="image" href="@/video/terra.jpg" fetchpriority="high">\n')


FRE_D = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.200" aria-hidden="true"><path d="M3 10h14M11 4l6 6-6 6"/></svg>'
FRE_S = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.200" aria-hidden="true"><path d="M17 10H3M9 4l-6 6 6 6"/></svg>'


def sedi_blocco():
    li = ''.join(f'<li><h3>{s[1]}</h3><p>{s[2]}<br>{s[3]}</p><p class="sede-c"><a href="tel:{s[5]}">{s[4]}</a><a href="mailto:{s[6]}">{s[6]}</a></p>'
                 f'<p><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query={quote("Italnoleggi " + s[2] + " " + s[3])}" target="_blank" rel="noopener">Apri la mappa</a></p></li>' for s in SEDI)
    return f'<section class="sez" aria-labelledby="h-sedi"><div class="in"><h2 id="h-sedi">Dove siamo</h2><ul class="sedi">{li}</ul></div></section>'


# ---------- CATALOGO ----------
def filtri(ms, fam=None):
    marche = sorted({m['marca'] for m in ms}, key=str.lower)
    gruppi = list(dict.fromkeys(m['gruppo'] for m in sorted(ms, key=lambda x: x['gruppo'])))
    r = '<form class="filtri" id="filtri" role="search" aria-label="Filtra le macchine">'
    r += '<p class="f-cerca"><label for="cerca">Cerca</label><input id="cerca" name="q" type="search" placeholder="Modello, marca o tipo" autocomplete="off"></p>'
    r += '<details class="f-altri" open><summary>Filtri</summary><div class="f-in">'
    if not fam:
        r += '<p><label for="f-fam">Famiglia</label><select id="f-fam" name="fam"><option value="">Tutte</option>' + ''.join(f'<option value="{k}">{f[0]}</option>' for k, f in FAMIGLIE.items()) + '</select></p>'
    elif len(gruppi) > 1:
        r += '<p><label for="f-g">Tipo</label><select id="f-g" name="g"><option value="">Tutti</option>' + ''.join(f'<option>{e(g)}</option>' for g in gruppi) + '</select></p>'
    if len(marche) > 1:
        r += '<p><label for="f-marca">Marca</label><select id="f-marca" name="marca"><option value="">Tutte</option>' + ''.join(f'<option>{e(x)}</option>' for x in marche) + '</select></p>'
    pesi = [('750', 'fino a 750 kg'), ('1500', 'fino a 1,5 t'), ('3500', 'fino a 3,5 t'), ('10000', 'fino a 10 t'), ('20000', 'fino a 20 t')]
    pesi = [p for p in pesi if any((m['peso'] or 0) > int(p[0]) for m in ms) and any(m['peso'] and m['peso'] <= int(p[0]) for m in ms)]
    if pesi:
        r += '<p><label for="f-peso">Peso</label><select id="f-peso" name="peso"><option value="">Qualsiasi</option>' + ''.join(f'<option value="{a}">{b}</option>' for a, b in pesi) + '</select></p>'
    if fam in MISURE:
        et, un, _, _ = MISURE[fam]
        v = sorted(m['kv'] for m in ms if m['kv'])
        tetto = v[-1]
        passo = 1 if tetto > 12 else .25
        r += f'<p class="f-kv"><label for="f-kv">{et}: almeno <output id="kv-o">0 {un}</output></label><input id="f-kv" name="kv" type="range" min="0" max="{math.floor(tetto / passo) * passo:g}" step="{passo:g}" value="0" data-u="{un}"></p>'
    r += '<p><label for="f-ord">Ordina per</label><select id="f-ord" name="ord"><option value="">Famiglia</option><option value="su">Peso, dal più leggero</option><option value="giu">Peso, dal più pesante</option><option value="nome">Nome</option></select></p>'.replace('>Famiglia<', '>Come da catalogo<')
    if any(m['nol'] for m in ms):
        r += '<p class="f-si"><input id="f-nol" name="nol" type="checkbox" value="1"><label for="f-nol">In catalogo noleggio</label></p>'
    if any(m['el'] for m in ms) and not all(m['el'] for m in ms):
        r += '<p class="f-si"><input id="f-el" name="el" type="checkbox" value="1"><label for="f-el">Elettriche</label></p>'
    r += '</div></details><p class="f-esito"><span id="conta" role="status"></span><button type="reset" class="link" id="azzera" hidden>Togli i filtri</button></p></form>'
    return r


def griglia(ms, fam=None):
    return (filtri(ms, fam) + f'<ul class="macs" id="macs">{"".join(scheda(m, "h2" if not fam else "h3") for m in ms)}</ul>'
            '<p class="vuoto-m" id="nessuna" hidden>Nessuna macchina con questi filtri. Togline uno, oppure <a href="@/contatti/">descrivici il lavoro</a>: ne cerchiamo una noi.</p>'
            '<p class="altre"><button class="btn vuoto" type="button" id="altre" hidden>Mostra altre macchine</button></p>')


def catalogo():
    ordine = {k: i for i, k in enumerate(FAMIGLIE)}
    ms = sorted(MACCHINE, key=lambda m: (ordine[m['fam']], not m['nol'], m['peso'] or 9e9))
    b = testa([('Home', ''), ('Macchine', None)], 'Tutte le macchine', f'{len(MACCHINE)} macchine tra nuovo e usato. Per {N_NOL} modelli il noleggio è già in catalogo; per gli altri chiedi la disponibilità.')
    fam = ''.join(f'<li><a href="@/macchine/{k}/">{f[0]}</a></li>' for k, f in FAMIGLIE.items())
    b += f'<div class="in"><nav class="salti" aria-label="Famiglie"><ul>{fam}</ul></nav>{griglia(ms)}</div>' + INVITO
    S.pagina('macchine/', 'Catalogo macchine da cantiere, noleggio e vendita | Italnoleggi', 'Cerca tra 442 macchine per tipo, marca, peso e alimentazione. Escavatori, pale, dumper, rulli, piattaforme aeree, carrelli elevatori.', b, 'macchine')


def famiglia(k):
    n, breve, testo, cop, dom = FAMIGLIE[k]
    ms = sorted(per_fam[k], key=lambda m: (not m['nol'], m['gruppo'], m['peso'] or 9e9))
    c = PER_ID[cop]
    b = (f'<div class="testa con-foto"><div class="in">{briciole(("Home", ""), ("Macchine", "macchine/"), (n, None))}<h1>{n}</h1><div class="testa-t"><p class="intro">{testo}</p></div>'
         f'<figure class="palco">{foto(c, piccola=False, pigra=False)}</figure></div></div>')
    if dom:
        b += '<section class="sez stretta" aria-labelledby="h-dom"><div class="in"><h2 id="h-dom" class="medio">Prima di scegliere</h2><dl class="dom3">' + ''.join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in dom) + '</dl></div></section>'
    b += f'<section class="sez sotto" aria-labelledby="h-gam"><div class="in"><h2 id="h-gam" class="medio">{len(ms)} modelli</h2>{griglia(ms, k)}</div></section>'
    lav = [l for l in LAVORI if k in l[8]]
    if lav:
        b += '<section class="sez grigia stretta"><div class="in"><h2 class="medio">Dove si usano</h2><ul class="righe">' + ''.join(f'<li><a href="@/lavori/{l[0]}/"><b>{l[1]}</b><span>{l[4]}</span></a></li>' for l in lav) + '</ul></div></section>'
    b += INVITO
    S.pagina(f'macchine/{k}/', f'{n}: {"noleggio e vendita" if any(m["nol"] for m in ms) else "vendita"} | Italnoleggi', f'{breve}. {len(ms)} modelli con dati, foto e confronto.', b, 'macchine')


def paragrafo(t):
    return ''.join(f'<p>{e(x)}</p>' for x in t)


def pulisci_dato(v):
    v = re.sub(r'(\d)\s*lt/min', r'\1 l/min', v)
    v = re.sub(r'kg(?=[a-z]{4})', 'kg, ', v)
    v = re.sub(r'\)\s+(?=\d)', '), ', v)
    return re.sub(r'\bKmh\b', 'km/h', re.sub(r'\bMM\b', 'mm', re.sub(r'm3\b', 'm³', v)))


def pagina_macchina(m):
    k = m['fam']
    f = FAMIGLIE[k]
    acq = 'data-id="%s" data-nome="%s"' % (m['id'], e(m['nome']))
    modo = 'Noleggio e vendita' if m['nol'] else ('Usato in vendita' if k == 'usato' else 'Vendita. Per il noleggio chiedi la disponibilità')
    righe = ''.join(f'<div><dt>{e(re.sub(" *[(] *(.*?) *[)]$", r" (\1)", a).replace("aperto )", "aperto").replace("chiuso )", "chiuso"))}</dt><dd>{e(pulisci_dato(v))}</dd></div>' for a, v in m['dati'])
    corso = corso_macchina(m)
    if k == 'usato':
        pat = ''
    elif corso:
        pat = f'<div><dt>Patentino</dt><dd>Serve: {corso[1]}. <a href="@/formazione/#{corso[0]}">Vedi il corso</a></dd></div>'
    else:
        pat = '<div><dt>Patentino</dt><dd>Nessuna abilitazione specifica nell\'accordo del 2025. Resta l\'obbligo di formare chi la usa.</dd></div>'
    alla = next(l for l in LAVORI if k in l[8]) if any(k in l[8] for l in LAVORI) else None
    testo = m['testo']
    lungo = paragrafo(testo[:2]) + (f'<details class="leggi"><summary>Leggi tutto</summary>{paragrafo(testo[2:])}</details>' if len(testo) > 2 else '')
    b = (f'<div class="in sch">{briciole(("Home", ""), ("Macchine", "macchine/"), (f[0], f"macchine/{k}/"), (m["nome"], None))}'
         f'<div class="sch-a"><figure class="palco{" pieno" if m["foto"] else ""}">{foto(m, piccola=False, pigra=False)}</figure>'
         f'<div class="sch-t"><h1>{e(m["nome"])}</h1><p class="sch-g">{e(m["gruppo"])}{", elettrico" if m["el"] and "elettric" not in m["gruppo"].lower() else ""}</p>'
         + (f'<dl class="grandi">' + (f'<div><dt>Peso</dt><dd>{peso_leggibile(m["peso"])}</dd></div>' if m['peso'] else '') + (f'<div><dt>{MISURE[k][0]}</dt><dd>{it(m["kv"])} {MISURE[k][1]}</dd></div>' if m['kv'] else '') + '</dl>' if m['peso'] or m['kv'] else '')
         + f'<p class="modo">{modo}</p><p class="azioni"><a class="btn" href="@/contatti/?macchina={m["id"]}" data-nomi="{e(m["nome"])}">Chiedi un preventivo</a><button class="btn vuoto agg-g" type="button" {acq} aria-pressed="false">Aggiungi alla lista</button></p>'
         f'<p class="sch-l"><a class="link" href="@/confronta/?m={m["id"]}">Confronta con altre macchine</a></p></div></div>'
         f'<div class="sch-b"><section aria-labelledby="h-dati"><h2 id="h-dati" class="medio">Dati tecnici</h2><dl class="tab">{righe}{pat}</dl><p class="mini">Dati dal catalogo Italnoleggi. Prima dell\'ordine fa fede la scheda del costruttore.</p></section>'
         f'<section class="prosa" aria-labelledby="h-desc"><h2 id="h-desc" class="medio">{"Il veicolo" if k == "usato" else "La macchina"}</h2>{"<p class=intro>" + e(m["intro"]) + "</p>" if len(m["intro"]) < 170 else "<p>" + e(m["intro"]) + "</p>"}{lungo}</section></div></div>')
    # posizione nella gamma
    ms = per_fam[k]
    usa = 'kv' if m['kv'] and sum(1 for x in ms if x['kv']) > 6 else 'peso'
    if m[usa] and len(ms) > 6:
        v = [x for x in ms if x[usa]]
        lo, hi = min(x[usa] for x in v), max(x[usa] for x in v)
        pos = lambda x: 100 * (math.log(x[usa]) - math.log(lo)) / (math.log(hi) - math.log(lo))
        fmt = (lambda x: f'{it(x["kv"])} {MISURE[k][1]}') if usa == 'kv' else (lambda x: peso_leggibile(x['peso']))
        nome = MISURE[k][0].lower() if usa == 'kv' else 'peso'
        tac = ''.join(f'<i style="left:{pos(x):.1f}%"></i>' for x in v if x is not m)
        pari = [x for x in v if x['gruppo'] == m['gruppo']]
        giu = max((x for x in ([y for y in pari if y[usa] < m[usa]] or v) if x[usa] < m[usa]), key=lambda x: (x[usa], x['nol'], x['marca'] == m['marca']), default=None)
        su = min((x for x in ([y for y in pari if y[usa] > m[usa]] or v) if x[usa] > m[usa]), key=lambda x: (x[usa], not x['nol'], x['marca'] != m['marca']), default=None)

        def vicino(x, t):
            return f'<a href="@/macchine/{x["id"]}/"><span class="palco">{foto(x, alt="")}</span><span><small>{t}</small><b>{e(x["nome"])}</b><span>{fmt(x)}</span></span></a>' if x else ''
        b += (f'<section class="sez grigia stretta" aria-labelledby="h-pos"><div class="in"><h2 id="h-pos" class="medio">Dove sta nella gamma, per {nome}</h2>'
              f'<div class="asta" aria-hidden="true"><div class="asta-l">{tac}<b style="left:{pos(m):.1f}%" class="{"dx" if pos(m) > 80 else "sx" if pos(m) < 20 else ""}"><span>{fmt(m)}</span></b></div><p><span>{fmt(min(v, key=lambda x: x[usa]))}</span><span>{fmt(max(v, key=lambda x: x[usa]))}</span></p></div>'
              f'<div class="vicini">{vicino(giu, "Un gradino sotto")}{vicino(su, "Un gradino sopra")}</div></div></section>')
    simili = [x for x in ms if x is not m and x['gruppo'] == m['gruppo']]
    simili = sorted(simili, key=lambda x: (abs(math.log((x['peso'] or 1) / (m['peso'] or 1))), not x['nol']))[:4]
    if simili:
        b += f'<section class="sez"><div class="in"><h2 class="medio">Altre macchine simili</h2><ul class="macs quattro">{"".join(scheda(x) for x in simili)}</ul></div></section>'
    cosa = ('Vuoi vederla al lavoro?', 'La prova è gratuita, in sede da noi oppure nella tua azienda. Alla consegna il nostro personale ti spiega comandi e controlli.') if k != 'usato' else ('Vuoi vederlo dal vivo?', 'Chiama la filiale: ti diciamo dove si trova, i chilometri e lo stato del veicolo.')
    b += invito(cosa[0], cosa[1], f'<a class="btn" href="@/prova-macchina/?macchina={m["id"]}">Prenota una prova</a><a class="btn vuoto" href="tel:{TELH}">Chiama {TEL}</a>')
    ld = {'@type': 'Product', 'name': m['nome'], 'brand': {'@type': 'Brand', 'name': m['marca']}, 'category': m['gruppo'], 'image': f'{LIVE}italnoleggi/img/m/{m["id"]}.webp', 'description': m['intro'][:300]}
    d = f'{m["nome"]}, {m["gruppo"].lower()}' + (f', {peso_leggibile(m["peso"])}' if m['peso'] else '') + f'. {"Noleggio e vendita" if m["nol"] else "Vendita"} con assistenza e consegna in tutta Italia.'
    S.pagina(f'macchine/{m["id"]}/', f'{m["nome"]} | Italnoleggi', d, b, 'macchine', [ld])


def indice():
    r = [{'i': m['id'], 'n': m['nome'], 'm': m['marca'], 'f': FAMIGLIE[m['fam']][0], 'g': m['gruppo'], 'p': m['peso'], 'k': [MISURE[m['fam']][0], f'{it(m["kv"])} {MISURE[m["fam"]][1]}'] if m['kv'] else None,
          'nol': int(m['nol']), 'el': int(m['el']), 's': m['s'], 'ft': int(m['foto']), 'd': [[a, pulisci_dato(v)] for a, v in m['dati']]} for m in MACCHINE]
    with open(os.path.join(S.out, 'indice.json'), 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False, separators=(',', ':'))


from italnoleggi_pagine import costruisci  # noqa: E402  (pagine di servizio, usano le funzioni qui sopra)

if __name__ == '__main__':
    import sys
    home()
    catalogo()
    for k in FAMIGLIE:
        famiglia(k)
    for m in MACCHINE:
        pagina_macchina(m)
    indice()
    costruisci(sys.modules['__main__'])
    S.pulisci()
    print(len(S.pagine), 'pagine')
