"""Pezzi comuni ai siti di 2B e C.A.V.: ossatura della pagina, video, foto, moduli. Colori, caratteri e impaginazione stanno nei due file dei siti."""
import re
import json, os
from html import escape as h
from urllib.parse import quote
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

BASE = """
*{box-sizing:border-box;margin:0}
html{-webkit-text-size-adjust:100%;scroll-padding-top:100px}
body{font-family:var(--testo);color:var(--ink);background:#fff;line-height:1.6;font-size:18px;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video{display:block;max-width:100%}img{height:auto}
a{color:inherit;text-underline-offset:4px;text-decoration-thickness:1px}
h1,h2,h3{font-family:var(--titoli);text-wrap:balance;line-height:1.08}
p{text-wrap:pretty}
ul,ol,dl,dd{padding:0;margin:0;list-style:none}
button,input,textarea,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0}
[hidden]{display:none!important}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.salta{position:absolute;left:12px;top:-90px;z-index:100;background:var(--ink);color:#fff;padding:12px 18px}.salta:focus{top:12px}
:focus-visible{outline:3px solid var(--fuoco);outline-offset:3px}
.w{width:min(100% - 2*var(--lato),var(--largo));margin-inline:auto}
.foto{width:100%;object-fit:cover}
.vid{position:relative;overflow:hidden;background:var(--ink)}
.vid video{width:100%;height:100%;object-fit:cover}
.vid>button{position:absolute;right:16px;bottom:16px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,.6);color:#fff;z-index:2}
.vid>button svg{width:16px;height:16px}.vid .play,.vid .fermo .pausa{display:none}.vid .fermo .play{display:block}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:10px 26px;text-decoration:none;font-weight:650;line-height:1.2;text-align:center;transition:background-color .16s,color .16s}
.nav{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:28px;padding:10px var(--lato);background:#fff}
.nav .logo{margin-right:auto;display:flex;align-items:center;gap:14px;text-decoration:none;line-height:1.15}
.nav nav{display:flex;gap:26px}.nav nav a{text-decoration:none;padding:10px 0;white-space:nowrap}
.nav nav a:hover{text-decoration:underline}
.nav .btn{min-height:46px;padding:8px 20px;white-space:nowrap}
.apri,.tele{display:none;width:48px;height:48px;padding:0;place-items:center;flex:none}.apri svg{width:26px;height:26px}.tele svg{width:23px;height:23px}
#menu{position:fixed;inset:0;z-index:40;background:#fff;overflow:auto;padding:104px var(--lato) 40px}
#menu a{display:block;font-family:var(--titoli);font-size:28px;line-height:1.2;text-decoration:none;padding:12px 0}
#menu .tel{margin-top:24px;font-size:22px}
@media (min-width:1261px){.nav nav a[href='./']:first-child,.nav nav a[href='../']:first-child{display:none}.logo{white-space:nowrap;flex:none}}
@media (max-width:1340px){.nav{gap:18px}.nav nav{gap:16px}}
@media (max-width:1260px){.nav{gap:4px}.nav nav,.nav .btn{display:none}.apri,.tele{display:grid}}
@media (max-width:360px){h1{font-size:30px!important}h2{font-size:27px!important}}
form{display:grid;gap:18px}
.campi{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.campo{display:grid;gap:6px;align-content:start}
.campo label{font-weight:600}
.campo small{color:var(--tenue)}
input:not([type=checkbox]):not([type=radio]),textarea,select{width:100%;padding:12px 14px;min-height:52px;border:1px solid var(--bordo);background:#fff;border-radius:var(--raggio,0)}
textarea{resize:vertical}
.errore{color:#a81616;font-size:16px}.errore:empty{display:none}
[aria-invalid=true]{border-color:#a81616!important}
.esito{font-weight:600}.esito:empty{display:none}
form .btn{justify-self:start}.copia{display:block;min-height:44px;padding:8px 0;font-weight:600;text-decoration:underline;text-underline-offset:4px}
footer .fine a{padding:8px 0;margin-block:-8px;min-height:44px;display:inline-flex;align-items:center}
@media (max-width:640px){.campi{grid-template-columns:minmax(0,1fr)}form .btn{justify-self:stretch}}
address{font-style:normal}
.bric{font-size:16px;color:var(--tenue)}.bric a{color:inherit}
@media print{.nav,footer,.vid,#menu,.nostampa{display:none!important}}
"""

MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path class="r" d="M3 7h18M3 12h18M3 17h18"/></svg>'
# Indirizzo pubblico, serve solo all'anteprima dei link condivisi: da cambiare quando il sito passa sul dominio del cliente.
BASE_WEB = 'https://andreagalanti91.github.io/stack-tecnici/'
TELEFONO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h4l2 5-2.6 1.7a12 12 0 0 0 5.9 5.9L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'
PAUSA = '<svg class="pausa" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 2h3.5v12H3zM9.5 2H13v12H9.5z" fill="currentColor"/></svg><svg class="play" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 1.5v13l11-6.5z" fill="currentColor"/></svg>'


class Sito:
    """Un sito fatto di più pagine. voci = [(cartella, nome nel menu)], la home ha cartella ''."""

    def __init__(self, cartella, nome, voci, css, caratteri, tema, sigla, logo, piede, chiama, tel, ld):
        self.scritta = ' '.join(re.sub(r'<[^>]+>', ' ', logo).split())
        self.__dict__.update(cartella=cartella, nome=nome, voci=voci, css=css, caratteri=caratteri, tema=tema, sigla=sigla, logo=logo, piede=piede, chiama=chiama, tel=tel, ld=ld)

    def su(self, dove):
        return '../' if dove else ''

    def pagina(self, dove, titolo, descrizione, corpo, dopo=''):
        su, qui = self.su(dove), dove
        def voce(c, n):
            return f'<a href="{su}{c + "/" if c else "./" if not su else ""}"{" aria-current=page" if c == qui else ""}>{n}</a>'
        menu = ''.join(voce(c, n) for c, n in self.voci)
        num = ''.join(c for c in self.tel if c.isdigit())
        icona = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='10' fill='{self.tema}'/><text x='32' y='43' font-family='Arial,sans-serif' font-size='{30 if len(self.sigla) < 3 else 23}' font-weight='700' fill='#fff' text-anchor='middle'>{self.sigla}</text></svg>"
        chiave = f'moto:{self.cartella}'
        # La scelta "ferma le animazioni" di moto.js è per pagina: qui la si porta su tutte le pagine del sito.
        porta = ("(function(){try{var s=localStorage,p='moto:'+location.pathname.replace(/index\\.html$/,''),k='" + chiave + "',v=s.getItem(k);if(v!==null)s.setItem(p,v);"
                 "addEventListener('pagehide',function(){var n=s.getItem(p);if(n!==null)s.setItem(k,n)})}catch(e){}})()")
        # La prima immagine della pagina, se è il fermo di un video, si chiede subito al server.
        fermo = re.search(r'preload="metadata" poster="@([^"]+)"', corpo)
        prima = f'\n<link rel="preload" as="image" href="{su}{fermo[1][1:]}" fetchpriority="high">' if fermo else ''
        html = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{h(titolo)}</title>
<meta name="description" content="{h(descrizione)}">
<meta property="og:title" content="{h(titolo)}">
<meta property="og:description" content="{h(descrizione)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{BASE_WEB}{self.cartella}/img/social.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="it_IT">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{self.tema}">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{quote(icona)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{self.caratteri}&display=swap">
<link rel="stylesheet" href="{su}stile.css">{prima}
<script type="application/ld+json">{json.dumps(dict({'@context': 'https://schema.org'}, **self.ld), ensure_ascii=False)}</script>
<script>{porta}</script>
<script src="{su}../shared/js/moto.js"></script>
<script src="{su}sito.js" defer></script>
</head>
<body>
<a class="salta" href="#main">Vai al contenuto</a>
<header class="nav"><a class="logo" href="{su or './'}" aria-label="{h(self.scritta)}, pagina iniziale">{self.logo.replace('@/', su)}</a><nav aria-label="Principale">{menu}</nav><a class="btn" href="{su}{self.chiama[0]}">{self.chiama[1]}</a><a class="tele" href="tel:+39{num}" aria-label="Chiamate {self.tel}">{TELEFONO}</a><button class="apri" type="button" aria-label="Menu" aria-controls="menu" aria-expanded="false">{MENU}</button></header>
<div id="menu" hidden>{menu}<a href="{su}{self.chiama[0]}">{self.chiama[1]}</a><a class="tel" href="tel:+39{num}">{self.tel}</a></div>
<main id="main" tabindex="-1">
{corpo.replace('@/', su)}
</main>
{self.piede.replace('@/', su)}
{dopo}</body>
</html>
"""
        self.scrivi((dove + '/' if dove else '') + 'index.html', html)

    def scrivi(self, nome, testo):
        p = os.path.join(ROOT, self.cartella, nome)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(testo)
        print(self.cartella + '/' + nome, len(testo))

    def foto(self, file, alt='', classe='foto', subito=False, sizes='100vw'):
        """Foto con misure lette dal file e, se c'è, la versione -m per il telefono."""
        p = os.path.join(ROOT, self.cartella, 'img', file)
        w, a = Image.open(p).size
        n, est = file.rsplit('.', 1)
        piccola = os.path.join(ROOT, self.cartella, 'img', f'{n}-m.{est}')
        srcset = ''
        if os.path.exists(piccola):
            srcset = f' srcset="@/img/{n}-m.{est} {Image.open(piccola).size[0]}w, @/img/{file} {w}w" sizes="{sizes}"'
        return f'<img src="@/img/{file}"{srcset} width="{w}" height="{a}" alt="{h(alt)}" class="{classe}"{" fetchpriority=high" if subito else " loading=lazy"} decoding="async">'

    def video(self, nome, classe='', subito=False):
        """Video muto in ciclo: parte quando è sullo schermo, con il pulsante per fermarlo."""
        return (f'<div class="vid {classe}"><video muted loop playsinline preload="{"metadata" if subito else "none"}" poster="@/video/{nome}.jpg" width="1920" height="1080" aria-hidden="true" tabindex="-1">'
                f'<source src="@/video/{nome}-m.mp4" type="video/mp4" media="(max-width:800px)"><source src="@/video/{nome}.mp4" type="video/mp4"></video>'
                f'<button type="button" aria-label="Ferma il video" hidden>{PAUSA}</button></div>')


def campo(nome, etichetta, tipo='text', serve=False, aiuto='', extra='', scelte=None, righe=5):
    att = f'id="{nome}" name="{etichetta}" aria-describedby="{nome}-e"{" required" if serve else ""} {extra}'
    if scelte:
        c = f'<select {att}><option value="">Scegliete</option>' + ''.join(f'<option>{h(s)}</option>' for s in scelte) + '</select>'
    elif tipo == 'area':
        c = f'<textarea rows="{righe}" {att}></textarea>'
    else:
        c = f'<input type="{tipo}" {att}>'
    return f'<div class="campo"><label for="{nome}">{etichetta}{"" if serve else " <small>(facoltativo)</small>"}</label>{f"<small>{aiuto}</small>" if aiuto else ""}{c}<span class="errore" id="{nome}-e"></span></div>'


JS = r"""/* Comportamento comune delle pagine: menu, video, moduli. */
(function () {
  'use strict';
  var d = document, calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu del telefono */
  var apri = d.querySelector('.apri'), menu = d.getElementById('menu');
  function mostra(si) {
    [].forEach.call(d.querySelectorAll('main, footer, .barra'), function (x) { x.inert = si; });
    menu.hidden = !si; apri.setAttribute('aria-expanded', si); apri.setAttribute('aria-label', si ? 'Chiudi il menu' : 'Menu');
    apri.querySelector('path').setAttribute('d', si ? 'M5 5l14 14M19 5L5 19' : 'M3 7h18M3 12h18M3 17h18');
    d.body.style.overflow = si ? 'hidden' : '';
  }
  apri.addEventListener('click', function () { mostra(menu.hidden); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { mostra(false); apri.focus(); } });
  matchMedia('(min-width:1261px)').addEventListener('change', function (e) { if (e.matches) mostra(false); });

  /* Video: partono quando si vedono e si fermano quando escono, così non pesano */
  [].forEach.call(d.querySelectorAll('.vid'), function (box) {
    var v = box.querySelector('video'), b = box.querySelector('button'), fermato = calmo;
    function segna() { b.classList.toggle('fermo', v.paused); b.setAttribute('aria-label', v.paused ? 'Avvia il video' : 'Ferma il video'); }
    b.hidden = false; v.addEventListener('play', segna); v.addEventListener('pause', segna); segna();
    b.addEventListener('click', function () { if (v.paused) { fermato = false; v.play().catch(function () {}); } else { fermato = true; v.pause(); } });
    new IntersectionObserver(function (e) { if (e[e.length - 1].isIntersecting) { if (!fermato) v.play().catch(function () {}); } else v.pause(); }, { rootMargin: '80px' }).observe(box);
  });

  /* Moduli: controllano i campi e preparano l'email nel programma di posta di chi scrive */
  [].forEach.call(d.querySelectorAll('form[data-mail]'), function (f) {
    var esito = f.querySelector('.esito'); f.noValidate = true;
    function controlla(c) {
      var e = d.getElementById(c.id + '-e'), t = '';
      if (c.required && !c.value.trim()) t = 'Compilate questo campo.';
      else if (c.type === 'email' && c.value && !c.checkValidity()) t = 'Controllate l’indirizzo: manca qualcosa, per esempio la @.';
      if (e) e.textContent = t; c.setAttribute('aria-invalid', !!t); return !t;
    }
    f.addEventListener('change', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') controlla(e.target); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var campi = [].filter.call(f.elements, function (c) { return c.name && c.type !== 'checkbox'; }), male = campi.filter(function (c) { return !controlla(c); });
      if (male.length) { male[0].focus(); esito.textContent = ''; return; }
      var righe = campi.filter(function (c) { return c.value.trim(); }).map(function (c) { var v = c.value.trim(); return c.name + (v.indexOf('\n') > -1 ? ':\n' : ': ') + v; });
      [].forEach.call(f.querySelectorAll('fieldset[data-nome]'), function (g) {
        var s = [].map.call(g.querySelectorAll('input:checked'), function (c) { return c.value; }); if (s.length) righe.push(g.dataset.nome + ': ' + s.join(', '));
      });
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(righe.join('\n').replace(/\r?\n/g, '\r\n'));
      esito.textContent = 'Abbiamo preparato l’email nel vostro programma di posta: controllatela e premete Invia. Se non si apre, copiate il testo e mandatelo a ' + f.dataset.mail + '.';
      if (navigator.clipboard) {
        var k = d.createElement('button'); k.type = 'button'; k.className = 'copia'; k.textContent = 'Copia il testo'; esito.appendChild(k);
        k.addEventListener('click', function () { navigator.clipboard.writeText(righe.join('\n')).then(function () { k.textContent = 'Testo copiato'; }, function () { k.textContent = 'Copia non riuscita'; }); });
      }
    });
  });
})();
"""
