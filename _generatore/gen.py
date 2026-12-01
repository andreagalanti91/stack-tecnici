#!/usr/bin/env python3
"""Generate one static site per company from sites/*.py configs.

Output layout (ready for GitHub Pages):
  out/shared/video/*.mp4, out/shared/stock/*.jpg   shared media
  out/<slug>/index.html, out/<slug>/img/*           one folder per company
"""
import html, json, os, sys, importlib.util, glob

BASE_CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'base.css')).read()
E = html.escape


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


def video(src, poster, cls=''):
    return (f'<video{cls} autoplay muted loop playsinline preload="metadata" poster="{poster}" aria-hidden="true">'
            f'<source src="{src}" type="video/mp4"></video>')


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


def r_hero(s, c):
    facts = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in s.get('facts', []))
    media = video(s['video'], s['poster']) if s.get('video') else ''
    return (f'<section class="hero"{sid(s)}><img class="poster" src="{s["poster"]}" alt="">{media}'
            f'<div class="wrap"><div class="eyebrow" style="color:var(--c3)">{E(s["eyebrow"])}</div>'
            f'<h1>{s["h1"]}</h1><p>{E(s["sub"])}</p>{btns(s["ctas"])}'
            + (f'<div class="facts">{facts}</div>' if facts else '') + '</div></section>')


def r_hero_split(s, c):
    media = video(s['video'], s['poster']) if s.get('video') else f'<img src="{s["poster"]}" alt="{E(s.get("alt",""))}">'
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
    opts = ''.join(f'<option>{E(o)}</option>' for o in s['options'])
    bg = video(s['video'], s['poster']) if s.get('video') else f'<img src="{s["poster"]}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
    return (f'<section class="contact" id="contatti">{bg}<div class="wrap"><div>'
            f'<div class="eyebrow" style="color:var(--c3)">Contatti</div><h2 style="margin-top:12px">{E(s["h2"])}</h2>'
            f'<p style="margin-top:16px;color:rgba(255,255,255,.85);max-width:44ch">{E(s["p"])}</p><div class="info">{info}</div></div>'
            f'<form id="f" data-to="{E(c["email"] or "")}" novalidate>'
            f'<label for="nome">Nome e cognome<input id="nome" name="nome" autocomplete="name" placeholder="Mario Rossi"></label>'
            f'<label for="tel">Telefono o email<input id="tel" name="tel" placeholder="333 1234567"></label>'
            f'<label for="tipo">Mi interessa<select id="tipo" name="tipo">{opts}</select></label>'
            f'<label for="msg">Messaggio<textarea id="msg" name="msg" placeholder="{E(s["placeholder"])}"></textarea></label>'
            f'<button class="btn btn-main" type="submit">{E(s["submit"])}</button>'
            + (f'<p class="ok" id="ok" hidden>Si apre il tuo programma di posta con la richiesta già compilata. Se non si apre, chiamaci al {E(c["phone"])}.</p>' if c.get('email') else f'<p class="ok" id="ok" hidden>Grazie! Per una risposta immediata chiamaci al {E(c["phone"])}.</p>')
            + f'</form></div></section>')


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
    if(to)window.location.href='mailto:'+to+'?subject='+encodeURIComponent('Richiesta dal sito: '+f.tipo.value)+'&body='+encodeURIComponent(body);
  });
  document.querySelectorAll('.mnav a').forEach(function(a){a.addEventListener('click',function(){a.closest('details').open=false;})});
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){document.querySelectorAll('video').forEach(function(v){v.removeAttribute('autoplay');v.pause();});}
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<script type="application/ld+json">{json.dumps(c['jsonld'], ensure_ascii=False)}</script>
<style>
{BASE_CSS.replace('/*TOKENS*/', tokens(t))}
{t.get('extra_css','')}
</style>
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
<footer><div class="wrap"><span>{E(legal)}</span><span>{E(c.get('footer_note',''))}</span></div></footer>
{SCRIPT}
</body>
</html>
"""
    return head


def jsonld(c):
    return {"@context": "https://schema.org", "@type": "Plumber", "name": c['legal_name'], "telephone": c['phone'],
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
        open(os.path.join(out, c['slug'], 'index.html'), 'w').write(page(c))
        print('built', c['slug'])
