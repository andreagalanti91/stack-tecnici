"""Pezzi comuni ai siti delle aziende medio-grandi. Ogni sito ha il proprio CSS e la propria impaginazione."""
import json, os
from html import escape as h
from urllib.parse import quote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# Icone Solar (480 Design, CC BY 4.0) da Iconify
_I = {
 'phone': '<path d="M20.0011 19.254C19.6399 19.6343 19.1917 19.9122 18.6763 19.9631C17.0468 20.1239 13.0621 19.9462 8.81536 15.4752C4.81072 11.259 4.09304 7.64546 4.00289 5.96594C3.96765 5.30945 4.25823 4.71766 4.69185 4.26114L6.26145 2.60864C7.13596 1.68795 8.61028 1.8305 9.37326 2.90961L10.6342 4.6931C11.2507 5.56497 11.1841 6.75924 10.4775 7.50311L10.1907 7.80507C10.1907 7.80507 9.10812 8.94484 12.0631 12.0559C15.0181 15.167 16.1007 14.0272 16.1007 14.0272L16.5562 13.5477C17.1858 12.8848 18.1672 12.7486 18.9728 13.2123L20.8833 14.312C22.1102 15.0182 22.3806 16.7489 21.4217 17.7584L20.0011 19.254Z"/>',
 'menu': '<path d="M20 7L4 7M20 12L4 12M20 17L4 17"/>',
 'close': '<circle cx="12" cy="12" r="10"/><path d="M14.5 9.5L9.5 14.5M9.5 9.5L14.5 14.5"/>',
 'down': '<path stroke-linejoin="round" d="M19 9L12 15L5 9"/>',
 'pause': '<path d="M8 5V19M16 5V19" stroke-width="3"/>',
 'play': '<path d="M3 5.0329L3 18.9671C3 21.2763 5.53435 22.736 7.59662 21.6145L20.4086 14.6474C22.5305 13.4935 22.5305 10.5065 20.4086 9.35258L7.59661 2.38548C5.53435 1.26402 3 2.72368 3 5.0329Z"/>',
}
def ico(n, c=''):
    return f'<svg class="i {c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true">{_I[n]}</svg>'

BASE = """
*{box-sizing:border-box;margin:0}
html{-webkit-text-size-adjust:100%;scroll-padding-top:90px}
html.lenis,html.lenis body{height:auto}.lenis.lenis-stopped{overflow:hidden}
body{font-family:var(--font);color:var(--ink);background:var(--bg);line-height:1.55;font-size:17px;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video{display:block;max-width:100%}
img{height:auto}
a{color:inherit}
h1,h2,h3{text-wrap:balance;line-height:1.08}
p{text-wrap:pretty}
ul,ol{padding:0;list-style:none}
button,input,textarea,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0}
[hidden]{display:none!important}
section,footer{scroll-margin-top:84px}
[tabindex="-1"]:focus{outline:none}
.w{display:inline-block;will-change:transform}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.i{width:22px;height:22px;flex:none}
.skip{position:absolute;left:12px;top:-80px;z-index:100;background:var(--ink);color:var(--bg);padding:12px 18px}
.skip:focus{top:12px}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.wrap{width:min(100% - 2*var(--gut),var(--max));margin-inline:auto}
.vid{position:relative;overflow:hidden}
.vid video{width:100%;height:100%;object-fit:cover}
.vid>button{position:absolute;right:20px;bottom:20px;width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,.55);color:#fff;z-index:2}
.vid>button .play,.vid>button.paused .pause{display:none}.vid>button.paused .play{display:block}
.field{display:grid;gap:6px}
.err{color:var(--err);font-size:15px;min-height:1.4em}
details summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:24px}
details summary::-webkit-details-marker{display:none}
details .i{transition:transform .25s cubic-bezier(.2,.8,.2,1)}details[open] .i{transform:rotate(180deg)}
dialog{border:0;padding:0;margin:auto;color:inherit;max-width:none;max-height:none}
dialog::backdrop{background:rgba(12,18,22,.6)}
dialog[open]{animation:dlg .24s cubic-bezier(.2,.8,.2,1)}
@keyframes dlg{from{opacity:0;transform:translateY(14px)}}
#menu{position:fixed;inset:0;z-index:40;visibility:hidden;opacity:0;transition:opacity .22s ease-out,visibility 0s .22s;overflow:auto}
#menu.open{visibility:visible;opacity:1;transition:opacity .22s ease-out}
.burger{display:none}
@media (max-width:960px){.burger{display:grid}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
"""

# Ossatura comune ai siti più recenti: misure e comportamento, mai colori o caratteri
OSSA = """
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;text-decoration:none;font-weight:600;transition:transform .16s cubic-bezier(.2,.8,.2,1),background-color .16s,color .16s}
.btn:active{transform:scale(.97)}
.nav{position:fixed;z-index:50;display:flex;align-items:center;gap:30px}
.logo{text-decoration:none;margin-right:auto}
.nav nav{display:flex;gap:28px}.nav nav a{text-decoration:none}
.nav .btn{min-height:44px;padding:0 20px}
.burger{width:44px;height:44px;place-items:center}
@media (hover:hover) and (pointer:fine){.nav nav a:hover,footer a:hover,.logo:hover{text-decoration:underline;text-underline-offset:5px}}
.nav.aperta{--sulmenu:1;background:none!important;box-shadow:none!important}
.nav.aperta .logo{color:inherit}
#menu{padding:110px var(--gut) 40px}
#menu a{display:block;font-size:36px;text-decoration:none;padding:10px 0}
#menu .tel{font-size:22px;margin-top:30px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:clamp(30px,6vw,110px)}
.even{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.pad{padding-block:clamp(80px,10vw,150px)}
address{font-style:normal;line-height:1.9}address a{text-underline-offset:4px}
form{display:grid;gap:12px}
input:not([type=range]),textarea,select{width:100%;padding:13px 14px;min-height:50px;border-radius:0}
form .btn{justify-self:start}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px 40px;justify-content:space-between}
.vid{aspect-ratio:16/9}
@media (max-width:960px){.nav nav,.nav .btn{display:none}.nav{gap:0}.two,.even{grid-template-columns:minmax(0,1fr)}}
"""

def nav(items, cta, tel, logo, lang_link=''):
    """Barra e pannello di navigazione con le stesse voci."""
    a = ''.join(f'<a href="{x}">{t}</a>' for x, t in items); n = ''.join(c for c in tel if c.isdigit())
    return (f'<header class="nav"><a class="logo" href="#main">{logo}</a><nav aria-label="Principale">{a}{lang_link}</nav><a class="btn" href="#contatti">{cta}</a><button class="burger" data-menu aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico("menu")}</button></header>'
            f'<div id="menu">{a}{lang_link}<a href="#contatti">{cta}</a><a class="tel" href="tel:+39{n}">{tel}</a></div>')

def form(mail, subject, ask, cta, extra=''):
    return (f'<form data-mail="{mail}" data-subject="{subject}">{field("nome","Nome e azienda",req=True,extra="autocomplete=\'name\'")}{field("email","Email","email",True,"autocomplete=\'email\'")}'
            f'{field("telefono","Telefono (facoltativo)","tel",extra="autocomplete=\'tel\'")}{extra}{field("messaggio",ask,"area",True)}<button class="btn">{cta}</button><p role="status"></p></form>')

def img(src, w, hh, alt='', c='', eager=False):
    return f'<img src="img/{src}" width="{w}" height="{hh}" alt="{h(alt)}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{" fetchpriority=high" if eager else " loading=lazy"}>'

def head(*, title, desc, theme, letter, fonts, css, ld, faq=None, lang='it', up='../', preload='', text=None, alt='', js=()):
    icon = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='8' fill='{theme}'/><text x='32' y='46' font-family='Arial,sans-serif' font-size='40' font-weight='700' fill='#fff' text-anchor='middle'>{letter}</text></svg>"
    lds = [dict({'@context': 'https://schema.org'}, **ld)]
    if faq: lds.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
    extra = js
    js = ''.join(f'<script src="{up}shared/js/{f}" defer></script>\n' for f in ('gsap.min.js', 'ScrollTrigger.min.js', 'lenis.min.js', 'scena.js'))
    js += ''.join(f'<script src="{f}" defer></script>\n' for f in extra)
    t = f'<script>window.SITE_TEXT={json.dumps(text, ensure_ascii=False)}</script>\n' if text else ''
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{h(title)}</title>
<meta name="description" content="{h(desc)}">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{theme}">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{quote(icon)}">
{alt}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
{preload}{''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' + chr(10) for x in lds)}{t}{js}<style>{BASE}{css}</style>
<script src="{up}shared/js/moto.js" data-3d></script>
</head>
"""

def video(src, poster, w=1280, hgt=720):
    return f'<div class="vid" data-video><video muted loop playsinline preload="none" poster="{poster}" width="{w}" height="{hgt}"><source src="{src}" type="video/mp4"></video><button type="button" hidden>{ico("pause","pause")}{ico("play","play")}</button></div>'

def field(id, label, kind='text', req=False, extra=''):
    r = ' required' if req else ''
    c = f'<textarea id="{id}" name="{id}" rows="5"{r} aria-describedby="{id}-e" {extra}></textarea>' if kind == 'area' else f'<input id="{id}" name="{id}" type="{kind}"{r} aria-describedby="{id}-e" {extra}>'
    return f'<div class="field"><label for="{id}">{label}</label>{c}<span class="err" id="{id}-e"></span></div>'

def faqs(items):
    return ''.join(f'<details><summary><h3>{h(q)}</h3>{ico("down")}</summary><p>{h(a)}</p></details>' for q, a in items)

def write(path, html):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html); print(path, len(html))
