"""Pezzi comuni dei siti istituzionali a più pagine (Interglass, Cometa).

Ogni sito ha il suo generatore, il suo foglio di stile e il suo script nella cartella pubblicata.
Nei testi HTML `@/` indica la radice del sito e diventa un percorso relativo pagina per pagina."""
import html, json, os, re, shutil
from urllib.parse import quote

RADICE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
e = html.escape


class Sito:
    def __init__(self, cartella, nome, tema, sigla, font, organizzazione):
        self.cartella, self.nome, self.tema, self.sigla, self.font, self.org = cartella, nome, tema, sigla, font, organizzazione
        self.out = os.path.join(RADICE, cartella)
        self.pagine = []

    def testata(self, attiva):
        raise NotImplementedError

    def piede(self):
        raise NotImplementedError

    def pagina(self, percorso, titolo, descrizione, corpo, attiva='', ld=None, classe=''):
        """percorso: '' per la home, altrimenti 'azienda/' ecc."""
        prof = percorso.count('/')
        su = '../' * prof or './'
        icona = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='8' fill='{self.tema}'/>{self.sigla}</svg>")
        dati = [dict({'@context': 'https://schema.org'}, **self.org)] if not percorso else []
        if percorso and '<nav class="briciole"' in corpo:
            voci = re.search(r'<nav class="briciole".*?</nav>', corpo, re.S).group(0)
            nomi = re.findall(r'<li>(?:<a[^>]*>)?([^<]+)', voci)
            dati.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'name': html.unescape(n)} for i, n in enumerate(nomi)]})
        for x in ld or []:
            dati.append(dict({'@context': 'https://schema.org'}, **x))
        lds = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' for x in dati)
        t = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descrizione)}">
<meta property="og:title" content="{e(titolo)}">
<meta property="og:description" content="{e(descrizione)}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ffffff">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{quote(icona)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{self.font}&display=swap">
<link rel="stylesheet" href="@/stile.css">
{lds}<script>try{{var m=localStorage.getItem('moto:{self.cartella}');if(m!==null)localStorage.setItem('moto:'+location.pathname.replace(/index\\.html$/,''),m)}}catch(x){{}}</script>
<script src="@/../shared/js/moto.js"></script>
<script src="@/../shared/js/istituzionale.js" defer></script>
<script src="@/sito.js" defer></script>
</head>
<body class="{classe}" data-sito="{self.cartella}" data-radice="@/">
<a class="salta" href="#contenuto">Vai al contenuto</a>
{self.testata(attiva)}
<main id="contenuto">
{corpo}
</main>
{self.piede()}
</body>
</html>
"""
        t = apostrofi(t.replace('@/', su))
        d = os.path.join(self.out, percorso)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(t)
        self.pagine.append((percorso, titolo))

    def pulisci(self):
        """Toglie le pagine generate prima e non più previste."""
        tenute = {os.path.normpath(os.path.join(self.out, p)) for p, _ in self.pagine}
        for r, _, ff in os.walk(self.out, topdown=False):
            if 'index.html' in ff and os.path.normpath(r) not in tenute:
                os.remove(os.path.join(r, 'index.html'))
                if not os.listdir(r):
                    os.rmdir(r)


def apostrofi(t):
    """Apostrofo tipografico nei testi visibili, senza toccare tag, script e JSON."""
    pezzi = re.split(r'(<script.*?</script>|<[^>]+>)', t, flags=re.S)
    return ''.join(p if p.startswith('<') else re.sub(r"(?<=\w)(?:'|&#x27;)(?=\w|«|$)", '’', p) for p in pezzi)


def briciole(*voci):
    """voci: ('Nome', 'percorso/') e per ultima la pagina corrente ('Nome', None)"""
    li = ''.join(f'<li><a href="@/{p}">{e(n)}</a></li>' if p is not None else f'<li aria-current="page">{e(n)}</li>' for n, p in voci)
    return f'<nav class="briciole" aria-label="Percorso"><ol>{li}</ol></nav>'


def video(nome, alt, classe=''):
    """Video muto in ciclo: parte quando entra nello schermo, si ferma con il pulsante."""
    return (f'<div class="vid {classe}"><video muted loop playsinline preload="none" poster="@/video/{nome}.jpg" data-src="@/video/{nome}.mp4" '
            f'data-piccolo="@/video/{nome}-m.mp4" aria-label="{e(alt)}"></video>'
            '<button type="button" class="vid-b" aria-label="Metti in pausa il video"><svg width="16" height="16" viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d="M3 2h3v10H3zM8 2h3v10H8z"/></svg></button></div>')


_misure = {}


def misura(sito, nome):
    from PIL import Image
    k = (sito.cartella, nome)
    if k not in _misure:
        with Image.open(os.path.join(sito.out, 'img', nome)) as im:
            _misure[k] = im.size
    return _misure[k]


def img(sito, nome, alt, classe='', pigra=True, stile=''):
    w, hh = misura(sito, nome)
    c = f' class="{classe}"' if classe else ''
    s = f' style="{stile}"' if stile else ''
    return f'<img src="@/img/{nome}" width="{w}" height="{hh}" alt="{e(alt)}"{c}{s}' + (' loading="lazy" decoding="async"' if pigra else ' fetchpriority="high"') + '>'


def campo(nome, etichetta, tipo='text', obbl=False, autoc='', righe=0, valore='', opzioni=None, largo=False):
    i = 'c-' + re.sub(r'\W+', '-', nome.lower())
    r = ' required' if obbl else ''
    a = f' autocomplete="{autoc}"' if autoc else ''
    segno = '' if obbl else ' <span class="fac">facoltativo</span>'
    if opzioni:
        c = f'<select id="{i}" name="{e(nome)}"{r}>' + ''.join(f'<option>{e(o)}</option>' for o in opzioni) + '</select>'
    elif righe:
        c = f'<textarea id="{i}" name="{e(nome)}" rows="{righe}"{r}>{e(valore)}</textarea>'
    else:
        c = f'<input id="{i}" name="{e(nome)}" type="{tipo}" value="{e(valore)}"{r}{a}>'
    return f'<p class="campo{" largo" if largo or righe else ""}"><label for="{i}">{e(etichetta)}{segno}</label>{c}</p>'


def modulo(mail, oggetto, campi, invio, privacy='@/privacy/', dopo=''):
    return (f'<form class="modulo" data-mail="{mail}" data-oggetto="{e(oggetto)}">{"".join(campi)}'
            f'<p class="campo largo spunta"><input id="c-privacy" type="checkbox" required><label for="c-privacy">Ho letto l\'<a href="{privacy}">informativa privacy</a></label></p>'
            f'<div class="largo invio"><button class="btn" type="submit">{e(invio)}</button><p class="esito" role="status"></p></div>{dopo}</form>')


def domande(voci):
    return '<div class="domande">' + ''.join(f'<details><summary>{e(q)}</summary><div><p>{a}</p></div></details>' for q, a in voci) + '</div>'


def ld_domande(voci):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in voci]}
