#!/usr/bin/env python3
"""Generate one static site per company from sites/*.py configs.

Output layout (ready for GitHub Pages):
  out/shared/video/*.mp4, out/shared/stock/*.jpg   shared media
  out/<slug>/index.html, out/<slug>/img/*           one folder per company
"""
import html, json, re, os, sys, importlib.util, glob
from urllib.parse import quote

BASE_CSS = open(os.path.join(os.path.dirname(__file__), 'base.css')).read()
E = html.escape

# Opt-in motion layer (SITE['motion']=True): Motion (motion.dev) + shared/js/fx.js, see _generatore/motion.css.
MOTION_CSS = open(os.path.join(os.path.dirname(__file__), 'motion.css')).read()
MOTION_HEAD = ('\n<script>(function(d){d.classList.add("mo");if(matchMedia("(prefers-reduced-motion: reduce)").matches)d.classList.add("rm");'
               'setTimeout(function(){if(!window.MotionFX)d.classList.remove("mo")},3000)})(document.documentElement)</script>')
MOTION_JS = '\n<script src="../shared/js/motion.min.js" defer></script>\n<script src="../shared/js/fx.js" defer></script>'


def tokens(t):
    light = t['light']; dark = t['dark']
    def block(d):
        return ';'.join(f'--{k}:{v}' for k, v in d.items())
    neutral_l = dict(bg='#f6f7f9', surface='#ffffff', ink='#0f1a2b', muted='#5a6578', line='#dfe3ea', shade='rgba(8,14,26,.55)')
    neutral_d = dict(bg='#0b111c', surface='#121a28', ink='#eef2f8', muted='#9aa6ba', line='#223047', shade='rgba(0,0,0,.6)')
    neutral_l.update(t.get('neutral_light', {})); neutral_d.update(t.get('neutral_dark', {}))
    L = {**neutral_l, **light}; D = {**neutral_d, **dark}
    fonts = f'--display:"{t["display"]}","Inter",system-ui,-apple-system,"Segoe UI",sans-serif;--body:"{t.get("body","Inter")}",system-ui,-apple-system,"Segoe UI",sans-serif;--wrap:1180px;--radius:{t.get("radius","22px")};--on-media:#fff;--brand-style:{t.get("brand_style","normal")}'
    return (f':root{{{block(L)};{fonts}}}\n'
            f'@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{{block(D)};color-scheme:dark}}}}\n'
            f':root[data-theme="dark"]{{{block(D)};color-scheme:dark}}\n')


def mpath(src):
    return re.sub(r'\.(mp4|jpg)$', r'-m.\1', src)


def video(src, poster, cls='', hero=False):
    # src is set by SCRIPT: the small -m file on phones, the full file on large screens.
    # Hero videos load at once, the others only when they get near the viewport.
    return (f'<video{cls} muted loop playsinline preload="none" poster="{mpath(poster)}" aria-hidden="true"'
            f' data-src="{src}" data-src-m="{mpath(src)}"' + (' data-hero' if hero else '') + '></video>')


def btns(ctas, light=False):
    out = []
    for i, (label, href) in enumerate(ctas):
        cls = 'btn btn-main' if i == 0 else ('btn btn-outline' if light else 'btn btn-ghost')
        out.append(f'<a class="{cls}" href="{href}">{E(label)}</a>')
    return '<div class="ctas">' + ''.join(out) + '</div>'


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{E(i)}</li>' for i in items) + '</ul>'


def sid(s):
    return f' id="{s["id"]}"' if s.get('id') else ''


def split_words(h):
    """Wrap each word of a headline in <span class="w"> so CSS can stagger it in. <em> stays one word."""
    out, i = [], 0
    for m in re.finditer(r'<em[^>]*>.*?</em>|<br\s*/?>|[^\s<]+|\s+', h):
        t = m.group(0)
        if t.isspace() or t.startswith('<br'):
            out.append(t)
        else:
            out.append(f'<span class="w" style="--i:{i}">{t}</span>'); i += 1
    return ''.join(out)


def r_hero(s, c):
    facts = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in s.get('facts', []))
    media = video(s['video'], s['poster'], hero=True) if s.get('video') else ''
    return (f'<section class="hero"{sid(s)}><img class="poster" src="{s["poster"]}" alt="" fetchpriority="high">{media}'
            f'<div class="wrap"><div class="eyebrow" style="color:var(--c3)">{E(s["eyebrow"])}</div>'
            f'<h1>{split_words(s["h1"]) if c.get("motion") else s["h1"]}</h1><p>{E(s["sub"])}</p>{btns(s["ctas"])}'
            + (f'<div class="facts">{facts}</div>' if facts else '') + '</div></section>')


def r_hero_split(s, c):
    media = video(s['video'], s['poster'], hero=True) if s.get('video') else f'<img src="{s["poster"]}" alt="{E(s.get("alt",""))}" fetchpriority="high">'
    badge = f'<div class="badge"><b>{E(s["badge"][0])}</b><span>{E(s["badge"][1])}</span></div>' if s.get('badge') else ''
    facts = ''.join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in s.get('facts', []))
    return (f'<section class="hero-split"{sid(s)}><div class="wrap"><div class="grid"><div>'
            f'<div class="eyebrow">{E(s["eyebrow"])}</div><h1 style="margin-top:14px">{s["h1"]}</h1>'
            f'<p class="sub">{E(s["sub"])}</p>{btns(s["ctas"], light=True)}'
            + (f'<div class="mini-facts">{facts}</div>' if facts else '') +
            f'</div><div class="media">{media}{badge}</div></div></div></section>')


def r_statement(s, c):
    paras = ''.join(f'<p>{p}</p>' for p in s['paras'])
    fig = (f'<figure class="rv"><img src="{s["img"]}" alt="{E(s.get("alt",""))}" loading="lazy">'
           + (f'<figcaption>{E(s["caption"])}</figcaption>' if s.get('caption') else '') + '</figure>') if s.get('img') else ''
    cta = f'<p><a class="btn btn-line" href="{s["cta"][1]}">{E(s["cta"][0])}</a></p>' if s.get('cta') else ''
    return (f'<section class="statement wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 class="rv" style="margin-top:14px">{s["h2"]}</h2><div class="grid">{fig}'
            f'<div class="copy rv">{paras}{cta}</div></div></section>')


def r_tiles(s, c):
    tiles = ''.join(
        f'<a class="tile rv" href="{t.get("href","#contatti")}"><img src="{t["img"]}" alt="" loading="lazy"><div class="in">'
        f'<div class="tag">{E(t["tag"])}</div><h3>{E(t["h3"])}</h3><p>{E(t["p"])}</p></div></a>' for t in s['items'])
    return (f'<section class="services wrap"{sid(s)}><div class="sec-head"><h2>{E(s["h2"])}</h2>'
            f'<p class="lead" style="max-width:38ch">{E(s["lead"])}</p></div><div class="tiles">{tiles}</div></section>')


def r_band(s, c):
    cards = ''.join(f'<div class="rv"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in s.get('cards', []))
    return (f'<section class="band"{sid(s)}>{video(s["video"], s["poster"])}<div class="wrap">'
            f'<div class="eyebrow" style="color:var(--c3)">{E(s["eyebrow"])}</div>'
            f'<h2 class="rv" style="margin-top:14px">{E(s["h2"])}</h2><p class="rv">{E(s["p"])}</p>'
            + (f'<div class="pv-types">{cards}</div>' if cards else '') + '</div></section>')


def r_split(s, c):
    media = video(s['video'], s['poster']) if s.get('video') else f'<img src="{s["img"]}" alt="{E(s.get("alt",""))}" loading="lazy">'
    rev = ' rev' if s.get('rev') else ''
    return (f'<section class="split{rev} wrap"{sid(s)}><div class="grid"><div class="media rv">{media}</div><div>'
            f'<div class="eyebrow">{E(s["eyebrow"])}</div><h2>{E(s["h2"])}</h2><p class="lead">{E(s["lead"])}</p>'
            + (checks(s['checks']) if s.get('checks') else '') + '</div></div></section>')


def r_metric(s, c):
    return (f'<section class="metric"{sid(s)}><div class="wrap"><div class="num rv">{E(s["num"])}<small>{E(s.get("unit",""))}</small></div>'
            f'<div><div class="eyebrow">{E(s["eyebrow"])}</div><h2 style="margin-top:10px">{E(s["h2"])}</h2><p>{E(s["p"])}</p></div></div></section>')


def r_cards(s, c):
    cards = ''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in s['items'])
    return (f'<section class="incent"{sid(s)}><div class="wrap"><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 style="margin-top:12px">{E(s["h2"])}</h2><div class="row">{cards}</div></div></section>')


def r_chips(s, c):
    chips = ''.join(f'<span>{E(i)}</span>' for i in s['items'])
    return (f'<section class="acts wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 style="font-size:clamp(30px,4vw,48px);font-weight:800;margin-top:12px;max-width:20ch">{E(s["h2"])}</h2>'
            f'<div class="chips">{chips}</div></section>')


def r_steps(s, c):
    st = ''.join(f'<div class="rv"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in s['items'])
    return f'<section class="process wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div><div class="steps">{st}</div></section>'


def r_gallery(s, c):
    figs = ''.join(f'<figure><img src="{i}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>' for i, cap in s['items'])
    return (f'<section class="gallery"{sid(s)}><div class="wrap"><div class="sec-head"><div><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 style="margin-top:12px">{E(s["h2"])}</h2></div><div class="rail-nav"><button type="button" class="prev" aria-label="Foto precedente">←</button>'
            f'<button type="button" class="next" aria-label="Foto successiva">→</button></div></div>'
            f'<div class="rail" tabindex="0" aria-label="{E(s["h2"])}">{figs}</div></div></section>')


def r_certs(s, c):
    li = ''.join(f'<li><b>{E(a)}</b>{E(b)}</li>' for a, b in s['items'])
    return (f'<section class="certs wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 style="font-size:clamp(28px,3.6vw,44px);font-weight:800;margin-top:12px">{E(s["h2"])}</h2><ul>{li}</ul></section>')


def r_reviews(s, c):
    return (f'<section class="reviews wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div><div class="score" style="margin-top:12px">'
            f'<b>{E(s["score"])}</b><div><div class="stars" aria-hidden="true">★★★★★</div><p>{E(s["p"])}</p></div></div></section>')


def r_faq(s, c):
    q = ''.join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in s['items'])
    return (f'<section class="faq wrap"{sid(s)}><div class="eyebrow">{E(s["eyebrow"])}</div>'
            f'<h2 style="font-size:clamp(28px,3.6vw,44px);font-weight:800;margin:12px 0 18px">{E(s["h2"])}</h2>{q}</section>')


def r_contact(s, c):
    info = ''.join(f'<div><span>{E(a)}</span><b>{b}</b></div>' for a, b in s['info'])
    bg = video(s['video'], s['poster']) if s.get('video') else f'<img src="{s["poster"]}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
    return (f'<section class="contact" id="contatti">{bg}<div class="wrap"><div>'
            f'<div class="eyebrow" style="color:var(--c3)">Contatti</div><h2 style="margin-top:12px">{E(s["h2"])}</h2>'
            f'<p style="margin-top:16px;color:rgba(255,255,255,.85);max-width:44ch">{E(s["p"])}</p><div class="info">{info}</div></div>'
            + form_or_call(s, c) + '</div></section>')


def tel(phone):
    return 'tel:+39' + re.sub(r'\D', '', phone)


def maps(c):
    return 'https://www.google.com/maps/search/?api=1&query=' + quote(c['legal_name'] + ' ' + c['address'])


def form_or_call(s, c):
    if not (c.get('email') or c.get('whatsapp')):
        # No channel to deliver a written request: show a call panel instead of a form that goes nowhere.
        return (f'<div class="callcard"><span class="eyebrow" style="color:var(--c3)">Il modo più veloce</span>'
                f'<a class="big" href="{tel(c["phone"])}">{E(c["phone"])}</a>'
                f'<p>{E(s.get("call_note", "Chiamaci: ti rispondiamo e fissiamo il sopralluogo."))}</p>'
                f'<div class="ctas"><a class="btn btn-main" href="{tel(c["phone"])}">Chiama ora</a>'
                f'<a class="btn btn-ghost" href="{maps(c)}" target="_blank" rel="noopener">Come arrivare</a></div></div>')
    opts = ''.join(f'<option>{E(o)}</option>' for o in s['options'])
    via = 'whatsapp' if not c.get('email') else 'email'
    ok = ('Si apre WhatsApp con il messaggio già scritto: premi invio per mandarcelo.' if via == 'whatsapp'
          else f'Si apre il tuo programma di posta con la richiesta già compilata. Se non si apre, chiamaci al {E(c["phone"])}.')
    return (f'<form id="f" data-to="{E(c.get("email") or "")}" data-wa="{E(c.get("whatsapp") or "")}" novalidate>'
            f'<label for="nome">Nome e cognome<input id="nome" name="nome" autocomplete="name" placeholder="Mario Rossi"></label>'
            f'<label for="tel">Telefono o email<input id="tel" name="tel" autocomplete="tel" inputmode="tel" placeholder="333 1234567"></label>'
            f'<label for="tipo">Mi interessa<select id="tipo" name="tipo">{opts}</select></label>'
            f'<label for="msg">Messaggio<textarea id="msg" name="msg" placeholder="{E(s["placeholder"])}"></textarea></label>'
            f'<button class="btn btn-main" type="submit">{E(s["submit"])}</button>'
            f'<p class="ok" id="ok" hidden>{ok}</p></form>')


R = {k[2:]: v for k, v in globals().items() if k.startswith('r_')}

SCRIPT = """<script>
(function(){
  document.querySelectorAll('.gallery').forEach(function(g){
    var rail=g.querySelector('.rail');
    function step(d){var f=rail.querySelector('figure');var w=f?f.getBoundingClientRect().width+16:300;rail.scrollBy({left:d*w,behavior:'smooth'});}
    g.querySelector('.prev').addEventListener('click',function(){step(-1)});
    g.querySelector('.next').addEventListener('click',function(){step(1)});
    rail.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();step(1)}if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}});
  });
  var f=document.getElementById('f');
  if(f)f.addEventListener('submit',function(e){
    e.preventDefault();
    var to=f.getAttribute('data-to');
    var body='Nome: '+f.nome.value+'\\nContatto: '+f.tel.value+'\\nInteresse: '+f.tipo.value+'\\n\\n'+f.msg.value;
    document.getElementById('ok').hidden=false;
    var wa=f.getAttribute('data-wa');
    if(to)window.location.href='mailto:'+to+'?subject='+encodeURIComponent('Richiesta dal sito: '+f.tipo.value)+'&body='+encodeURIComponent(body);
    else if(wa)window.location.href='https://wa.me/'+wa+'?text='+encodeURIComponent('Richiesta dal sito\\n'+body);
  });
  document.querySelectorAll('.mnav a').forEach(function(a){a.addEventListener('click',function(){a.closest('details').open=false;})});
  var still=window.matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData);
  var small=window.matchMedia('(max-width: 860px)').matches;
  var vids=[].slice.call(document.querySelectorAll('video[data-src]'));
  function load(v){if(!v.src){v.src=small?v.getAttribute('data-src-m'):v.getAttribute('data-src');}}
  function play(v){load(v);var p=v.play();if(p&&p.catch)p.catch(function(){});}
  if(!still){
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)play(e.target);else if(e.target.src)e.target.pause();});},{rootMargin:'200px 0px'});
      vids.forEach(function(v){if(v.hasAttribute('data-hero'))play(v);io.observe(v);});
    }else vids.forEach(play);
  }
})();
</script>"""


def page(c):
    t = c['theme']
    fonts = '&'.join(f'family={f.replace(" ", "+")}:wght@{w}' for f, w in t['fonts'])
    nav = ''.join(f'<li><a href="#{i}">{E(l)}</a></li>' for i, l in c['nav'])
    if c.get('logo'):
        brand = f'<img src="{c["logo"]}" alt="{E(c["name"])}">'
    else:
        a, b = c['wordmark']
        brand = f'<b><span style="color:var(--c2)">{E(a)}</span><span style="color:var(--c1)">{E(b)}</span></b><small>{E(c["tagline"])}</small>'
    body = ''.join(R[s['type']](s, c) for s in c['sections'])
    legal = ' · '.join(x for x in [c['legal_name'], c['address'], 'Tel. ' + c['phone'], c.get('piva') and 'P.IVA ' + c['piva']] if x)
    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['description'])}">
<meta property="og:title" content="{E(c['title'])}">
<meta property="og:description" content="{E(c['description'])}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{t['light']['c1']}">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{favicon(c)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<script type="application/ld+json">{json.dumps(c['jsonld'], ensure_ascii=False)}</script>
<style>
{BASE_CSS.replace('/*TOKENS*/', tokens(t))}
{t.get('extra_css','')}
{MOTION_CSS + chr(10) if c.get('motion') else ''}</style>
<script src="../shared/js/moto.js"></script>{MOTION_HEAD if c.get('motion') else ''}
</head>
<body>
<header class="nav"><div class="wrap">
<a class="brand" href="#top" aria-label="{E(c['name'])}, torna all'inizio">{brand}</a>
<ul>{nav}</ul>
<a class="btn btn-main" href="#contatti">{E(c['nav_cta'])}</a>
<details class="mnav"><summary aria-label="Apri il menu">☰</summary><ul>{nav}<li><a href="#contatti">{E(c['nav_cta'])}</a></li></ul></details>
</div></header>
<main id="top">
{body}
</main>
{ctabar(c)}
<footer><div class="wrap"><span>{E(legal)}</span><span>{E(c.get('footer_note',''))}</span></div></footer>
{SCRIPT}{MOTION_JS if c.get('motion') else ''}
</body>
</html>
"""
    return head


ICON_CALL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.1.1.6-.1 1.3z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.2V17h16V7.2l-8 5.3-8-5.3zM5.4 7l6.6 4.4L18.6 7H5.4z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'


def ctabar(c):
    """Fixed bar: always Chiama + Scrivici (WhatsApp if there is a mobile, else email).
    Companies with neither get directions instead of a write button that would go nowhere."""
    call = f'<a class="cb-call" href="{tel(c["phone"])}">{ICON_CALL}<span>Chiama</span></a>'
    if c.get('whatsapp'):
        txt = quote('Buongiorno, vi scrivo dal sito. Vorrei informazioni su: ')
        w = f'<a class="cb-write" href="https://wa.me/{c["whatsapp"]}?text={txt}" target="_blank" rel="noopener">{ICON_WA}<span>Scrivici</span></a>'
    elif c.get('email'):
        sub = quote('Richiesta dal sito')
        w = f'<a class="cb-write" href="mailto:{c["email"]}?subject={sub}">{ICON_MAIL}<span>Scrivici</span></a>'
    else:
        w = f'<a class="cb-write" href="{maps(c)}" target="_blank" rel="noopener">{ICON_PIN}<span>Come arrivare</span></a>'
    return f'<nav class="ctabar" aria-label="Contatti rapidi">{call}{w}</nav>'


def favicon(c):
    t = c['theme']['light']
    letter = (c.get('wordmark') or [c['name']])[0][:1].upper()
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='{t['c1']}'/>"
           f"<text x='32' y='44' font-family='Arial,sans-serif' font-size='36' font-weight='700' fill='#fff' text-anchor='middle'>{letter}</text></svg>")
    return 'data:image/svg+xml,' + quote(svg)


def srcset(html_text, root):
    """Add a 900px variant (made beforehand as name-m.jpg) to every large jpg <img>."""
    def fix(m):
        tag = m.group(0); src = m.group(1)
        if 'srcset' in tag or not src.endswith('.jpg'): return tag
        msrc = src[:-4] + '-m.jpg'
        if not os.path.exists(os.path.normpath(os.path.join(root, msrc))): return tag
        hero = 'fetchpriority' in tag
        sizes = '100vw' if ('class="poster"' in tag or 'class="tile' in tag) else '(max-width:860px) 100vw, 50vw'
        from PIL import Image
        w = Image.open(os.path.normpath(os.path.join(root, src))).width
        extra = f' srcset="{msrc} 900w, {src} {w}w" sizes="{sizes}"' + ('' if hero else ' decoding="async"')
        return tag[:-1] + extra + '>'
    html_text = re.sub(r'<img [^>]*src="([^"]+)"[^>]*>', fix, html_text)
    # video posters point at the -m variant; fall back to the original when no variant was made
    def pfix(m):
        return m.group(0) if os.path.exists(os.path.normpath(os.path.join(root, m.group(1)))) else 'poster="' + m.group(1)[:-6] + '.jpg"'
    return re.sub(r'poster="([^"]+-m\.jpg)"', pfix, html_text)


def jsonld(c):
    return {"@context": "https://schema.org", "@type": c.get('schema_type', 'Plumber'), "name": c['legal_name'], "telephone": c['phone'],
            "email": c.get('email') or None, "address": {"@type": "PostalAddress", "streetAddress": c['street'],
            "addressLocality": c['city'], "postalCode": c.get('cap'), "addressRegion": "SI", "addressCountry": "IT"},
            "areaServed": c.get('area', 'Provincia di Siena')}


if __name__ == '__main__':
    out = sys.argv[1]
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'sites', '*.py'))):
        spec = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        c = m.SITE
        c['jsonld'] = {k: v for k, v in jsonld(c).items() if v}
        os.makedirs(os.path.join(out, c['slug']), exist_ok=True)
        open(os.path.join(out, c['slug'], 'index.html'), 'w').write(srcset(page(c), os.path.join(out, c['slug'])))
        print('built', c['slug'])
