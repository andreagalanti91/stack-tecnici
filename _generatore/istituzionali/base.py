"""Parti comuni ai siti istituzionali a più pagine (Orsi Cornici, F.L.M Tech).

Ogni sito è un oggetto Sito con le sue pagine; ogni testo è una coppia (italiano, inglese) letta con s.t(it, en).
I file generati finiscono in <cartella>/ e <cartella>/en/. Stile e script sono file propri di ogni sito.
"""
import hashlib
import json
import re
from html import escape
from pathlib import Path

from PIL import Image

RADICE = Path(__file__).resolve().parents[2]
QUI = Path(__file__).resolve().parent
PAGES = 'https://andreagalanti91.github.io/stack-tecnici/'

FRECCIA = '<svg class="fr" width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


class Sito:
    def __init__(s, cartella, nome, lingua_menu, pagine, menu, font, icona, colore, chiave):
        s.dir, s.nome, s.pagine, s.menu = cartella, nome, pagine, menu
        s.etichette, s.font, s.icona, s.colore, s.chiave = lingua_menu, font, icona, colore, chiave
        s.lang, s.pagina = 'it', 'home'
        s.fatte = []

    # --- lingua e indirizzi -------------------------------------------------
    def t(s, it, en):
        return it if s.lang == 'it' else en

    def percorso(s, chiave, lang=None):
        """Cartella della pagina rispetto alla radice del sito, con la barra finale ('' per la home italiana)."""
        lang = lang or s.lang
        slug = s.pagine[chiave][0 if lang == 'it' else 1]
        return ('en/' if lang == 'en' else '') + (slug + '/' if slug else '')

    @property
    def su(s):
        return '../' * s.percorso(s.pagina).count('/')

    def link(s, chiave, coda='', lang=None):
        return (s.su + s.percorso(chiave, lang) or './') + coda

    def file(s, nome):
        return s.su + nome

    def versione(s, nome):
        return f'{s.su}{nome}?v={hashlib.md5((RADICE / s.dir / nome).read_bytes()).hexdigest()[:8]}'

    # --- immagini e video ---------------------------------------------------
    def img(s, nome, alt='', sizes='100vw', classe='', subito=False, est='webp'):
        base = RADICE / s.dir / 'img'
        w, h = Image.open(base / f'{nome}.{est}').size
        src = f'{s.su}img/{nome}.{est}'
        srcset = ''
        if (base / f'{nome}-m.{est}').exists():
            wm = Image.open(base / f'{nome}-m.{est}').size[0]
            srcset = f' srcset="{s.su}img/{nome}-m.{est} {wm}w, {src} {w}w" sizes="{sizes}"'
        carico = 'fetchpriority="high"' if subito else 'loading="lazy" decoding="async"'
        c = f' class="{classe}"' if classe else ''
        return f'<img{c} src="{src}"{srcset} width="{w}" height="{h}" alt="{escape(alt)}" {carico}>'

    def video(s, nome, descrizione, subito=False, xl=False, m=True):
        """Video muto in ciclo, con fermo immagine e pulsante di pausa. Parte solo quando entra nello schermo."""
        v = f'{s.su}video/{nome}'
        dati = f'data-src="{v}.mp4"' + (f' data-m="{v}-m.mp4"' if m else '') + (f' data-xl="{v}-xl.mp4"' if xl else '')
        poster = s.img(f'v-{nome}', '', subito=subito)
        pausa = s.t('Ferma il video', 'Pause video')
        return (f'<div class="vid" role="group" aria-label="{escape(descrizione)}">{poster}'
                f'<video muted loop playsinline preload="none" tabindex="-1" aria-hidden="true" {dati}></video>'
                f'<button type="button" class="pausa" data-ferma="{pausa}" data-avvia="{s.t("Avvia il video", "Play video")}" aria-label="{pausa}" hidden></button></div>')

    # --- pagina ---------------------------------------------------------------
    def bottone(s, chiave, testo, classe='', coda=''):
        return f'<a class="bt {classe}" href="{s.link(chiave, coda)}">{testo}</a>'

    def freccia(s, chiave, testo, coda=''):
        return f'<a class="lk" href="{s.link(chiave, coda)}">{testo}{FRECCIA}</a>'

    def testa(s, titolo, descrizione, og, dati=None):
        tit = titolo if s.nome in titolo else f'{titolo} | {s.nome}'
        url = PAGES + s.dir + '/'
        alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{url}{s.percorso(s.pagina, l)}">' for l in ('it', 'en'))
        ld = f'<script type="application/ld+json">{json.dumps(dati, ensure_ascii=False)}</script>' if dati else ''
        # La scelta fatta con il pulsante di moto.js vale per la singola pagina: qui la si estende a tutto il sito
        ponte = ("<script>(function(){try{var L=localStorage,k='moto-sito:%s',p='moto:'+location.pathname.replace(/index\\.html$/,''),v=L.getItem(k);"
                 "if(v!==null)L.setItem(p,v);addEventListener('pagehide',function(){var n=L.getItem(p);if(n!==null)L.setItem(k,n)})}catch(e){}})()</script>") % s.chiave
        return f'''<!DOCTYPE html>
<html lang="{s.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{escape(tit)}</title>
<meta name="description" content="{escape(descrizione)}">
<meta name="theme-color" content="{s.colore}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(tit)}">
<meta property="og:description" content="{escape(descrizione)}">
<meta property="og:image" content="{url}img/{og}">
<link rel="canonical" href="{url}{s.percorso(s.pagina)}">{alt}
<link rel="icon" href="data:image/svg+xml,{s.icona}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{s.font}">
<link rel="stylesheet" href="{s.versione('stile.css')}">
{ponte}
<script src="{s.su}../shared/js/moto.js"></script>
<script src="{s.versione('sito.js')}" defer></script>
{ld}
</head>'''

    def cambio_lingua(s):
        altra = 'en' if s.lang == 'it' else 'it'
        nome = {'en': 'English', 'it': 'Italiano'}[altra]
        return f'<a class="lingua" href="{s.link(s.pagina, lang=altra)}" lang="{altra}" hreflang="{altra}">{altra.upper()}<span class="sr">, {nome}</span></a>'

    def voci(s, chiavi):
        def attiva(k):
            return ' aria-current="page"' if k == s.pagina else (' class="qui"' if s.pagina.startswith(k + ':') else '')
        return ''.join(f'<a href="{s.link(k)}"{attiva(k)}>{s.etichetta(k)}</a>' for k in chiavi)

    def etichetta(s, k):
        return s.etichette[k][0 if s.lang == 'it' else 1]

    def scrivi(s, html):
        dest = RADICE / s.dir / s.percorso(s.pagina) / 'index.html'
        dest.parent.mkdir(parents=True, exist_ok=True)
        html = re.sub(r"(<\w[^<>]*? (?:class|style))='([^'\"<>]+)'", r'\1="\2"', html)   # apici singoli usati dentro le f-string
        dest.write_text(re.sub(r'\n\s*\n+', '\n', html), encoding='utf-8')
        s.fatte.append(dest)

    def genera(s, costruttori):
        for s.lang in ('it', 'en'):
            for s.pagina in s.pagine:
                nome = s.pagina.split(':')
                f = costruttori[nome[0]]
                s.scrivi(f(nome[1]) if len(nome) > 1 else f())
        print(f'{s.dir}: {len(s.fatte)} pagine')


def poster(cartella):
    """Fermo immagine di ogni video, preso dal primo fotogramma."""
    import subprocess
    d = RADICE / cartella
    for v in sorted((d / 'video').glob('*.mp4')):
        if re.search(r'-(m|xl)$', v.stem) or (d / f'img/v-{v.stem}.webp').exists():
            continue
        tmp = f'/tmp/{cartella}-{v.stem}.png'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(v), '-frames:v', '1', tmp], check=True)
        im = Image.open(tmp).convert('RGB')
        im.save(d / f'img/v-{v.stem}.webp', quality=78)
        im.resize((960, round(im.height * 960 / im.width))).save(d / f'img/v-{v.stem}-m.webp', quality=74)
