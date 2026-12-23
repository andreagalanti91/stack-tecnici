"""Pezzi comuni ai siti completi di Olio Cerrini e Chianti Salumi: ossatura della pagina, video, foto, moduli.
Colori, caratteri e impaginazione stanno nel file di ogni sito."""
import json, os
from html import escape as h
from urllib.parse import quote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

_I = {
 'menu': '<path d="M4 8h16M4 16h16"/>',
 'close': '<path d="M6 6l12 12M18 6L6 18"/>',
 'down': '<path stroke-linejoin="round" d="M6 9l6 6 6-6"/>',
 'pause': '<path d="M8 5v14M16 5v14" stroke-width="3"/>',
 'play': '<path d="M7 4.5v15l12-7.5z" fill="currentColor" stroke-linejoin="round"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>', 'minus': '<path d="M5 12h14"/>',
 'cerca': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
}
def ico(n, c=''):
    return f'<svg class="i {c}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">{_I[n]}</svg>'

BASE = """
*{box-sizing:border-box;margin:0}
html{-webkit-text-size-adjust:100%;scroll-padding-top:110px}
body{font-family:var(--testo);color:var(--ink);background:var(--fondo);line-height:1.55;font-size:18px;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video{display:block;max-width:100%;height:auto}
a{color:inherit;text-underline-offset:.2em}
h1,h2,h3{font-family:var(--titoli);text-wrap:balance}
p{text-wrap:pretty}
ul,ol{padding:0;list-style:none}
button,input,textarea,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0}
main section>*,main .wrap>*,main article>*,main form>*,main figure,main li,.guida .testo>*{min-width:0}
[hidden]{display:none!important}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.i{width:24px;height:24px;flex:none}
.skip{position:absolute;left:12px;top:-80px;z-index:100;background:var(--ink);color:#fff;padding:12px 18px}.skip:focus{top:12px}
:focus-visible{outline:3px solid var(--fuoco);outline-offset:3px}
.wrap{width:min(100% - 2*var(--gut),var(--max));margin-inline:auto}
.vid{position:relative;overflow:hidden;background:#000}
.vid video,.cop img{width:100%;height:100%;object-fit:cover}
.vid>button{position:absolute;right:18px;bottom:18px;width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,.5);color:#fff;z-index:3}
.vid>button .play,.vid>button.ferma .pause{display:none}.vid>button.ferma .play{display:block}
.burger{display:none}
.field{display:grid;gap:6px;align-content:start}.field label{font-weight:600}
input:not([type=range]):not([type=radio]):not([type=checkbox]):not([type=color]),textarea,select{width:100%;padding:12px 14px;min-height:50px}
.err{color:var(--errore);font-size:16px}.err:empty{display:none}
.stato{font-weight:600}.stato:empty{display:none}
.copia{display:block;margin-top:8px;min-height:44px;text-decoration:underline;text-underline-offset:.2em;font-weight:600;padding:0}
.trappola{position:absolute;left:-9999px}
"""

def foto(sito, src, alt, w, hh, c='', eager=False, sizes='100vw', up=''):
    """Foto in due misure: <nome>.webp e <nome>-m.webp (1000 px, o metà se la foto è piccola)."""
    e = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    wm = 1000 if w > 1000 else w // 2
    return f'<img src="{up}img/{src}.webp" srcset="{up}img/{src}-m.webp {wm}w, {up}img/{src}.webp {w}w" sizes="{sizes}" width="{w}" height="{hh}" alt="{h(alt)}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{e}>'

def video(nome, alt, up='', c='', subito=False, etichette=('Ferma il video', 'Avvia il video')):
    """Il file giusto (1920 o 960 px) lo sceglie sito.js. Senza JavaScript resta la foto."""
    return (f'<div class="vid {c}" data-video="{up}video/{nome}" role="group" aria-label="{h(alt)}"><video muted loop playsinline preload="none" poster="{up}video/{nome}.jpg" width="1920" height="1080"{" data-subito" if subito else ""} aria-hidden="true" tabindex="-1"></video>'
            f'<button type="button" hidden data-ferma="{etichette[0]}" data-avvia="{etichette[1]}" aria-label="{etichette[0]}">{ico("pause","pause")}{ico("play","play")}</button></div>')

def campo(id, label, kind='text', req=False, extra='', valore=''):
    r = ' required' if req else ''
    if kind == 'area': c = f'<textarea id="{id}" name="{id}" rows="5"{r} aria-describedby="{id}-e" {extra}>{valore}</textarea>'
    elif isinstance(kind, (list, tuple)): c = f'<select id="{id}" name="{id}"{r} aria-describedby="{id}-e" {extra}>' + ''.join(f'<option>{h(o)}</option>' for o in kind) + '</select>'
    else: c = f'<input id="{id}" name="{id}" type="{kind}"{r} aria-describedby="{id}-e" {extra}>'
    return f'<div class="field"><label for="{id}">{label}</label>{c}<span class="err" id="{id}-e"></span></div>'

def pagina(*, lang, titolo, desc, theme, icona, up, corpo, preload='', ld=(), alternate='', bodyclass=''):
    lds = ''.join('<script type="application/ld+json">' + json.dumps(dict({'@context': 'https://schema.org'}, **x), ensure_ascii=False) + '</script>\n' for x in ld)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{h(titolo)}</title>
<meta name="description" content="{h(desc)}">
<meta property="og:title" content="{h(titolo)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{theme}">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{quote(icona)}">
{alternate}{preload}<link rel="stylesheet" href="{up}sito.css">
<style>@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation-duration:.01ms!important;transition-duration:.01ms!important}}}}</style>
<script src="{up}../shared/js/moto.js"></script>
{lds}<script src="{up}sito.js" defer></script>
</head>
<body{f' class="{bodyclass}"' if bodyclass else ''}>
{corpo}
</body>
</html>
"""

def scrivi(path, testo):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(testo)

# Comportamento comune: menu, video, moduli. Ogni sito aggiunge in coda il suo.
JS = r"""(function () {
  'use strict';
  var d = document, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu del telefono */
  var nav = $('.nav'), burger = $('.burger'), menu = $('#menu');
  function apri(si) {
    nav.classList.toggle('aperta', si); menu.classList.toggle('open', si); menu.inert = !si; burger.setAttribute('aria-expanded', si);
    d.documentElement.style.overflow = si ? 'hidden' : ''; $$('main,footer').forEach(function (x) { x.inert = si; });
  }
  if (burger) {
    menu.inert = true;
    burger.addEventListener('click', function () { apri(!menu.classList.contains('open')); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) apri(false); });
    matchMedia('(min-width:1101px)').addEventListener('change', function (m) { if (m.matches) apri(false); });
  }
  /* Tendine della barra: una aperta alla volta, si chiudono con Esc o cliccando fuori */
  var tendine = $$('.nav details');
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (menu && menu.classList.contains('open')) { apri(false); burger.focus(); }
    tendine.forEach(function (t) { if (t.open) { t.open = false; $('summary', t).focus(); } });
  });
  d.addEventListener('click', function (e) { tendine.forEach(function (t) { if (t.open && (!t.contains(e.target) || e.target.closest('a'))) t.open = false; }); });
  tendine.forEach(function (t) { t.addEventListener('focusout', function (e) { if (e.relatedTarget && !t.contains(e.relatedTarget)) t.open = false; }); });

  /* Video: si caricano vicino allo schermo, vanno solo quando si vedono */
  var piccolo = innerWidth * Math.min(devicePixelRatio || 1, 2) < 1100;
  $$('[data-video]').forEach(function (box) {
    var v = $('video', box), b = $('button', box), voluto = !calmo;
    v.muted = true; b.hidden = false;
    function stato() { b.classList.toggle('ferma', v.paused); b.setAttribute('aria-label', v.paused ? b.dataset.avvia : b.dataset.ferma); }
    function carica() { if (!v.src) v.src = box.dataset.video + (piccolo ? '-m' : '') + '.mp4'; }
    function vai() { carica(); var p = v.play(); if (p) p.catch(stato); }
    v.addEventListener('play', stato); v.addEventListener('pause', stato); stato();
    b.addEventListener('click', function () { voluto = v.paused; if (voluto) vai(); else v.pause(); });
    new IntersectionObserver(function (x) { if (x[0].isIntersecting) { if (voluto) vai(); } else if (!v.paused) v.pause(); }, { rootMargin: '80px' }).observe(box);
  });

  /* Moduli: controllo dei campi e preparazione dell'email */
  var T = d.documentElement.lang === 'en' ? { vuoto: 'Fill in this field.', mail: 'Check the address: something like name@company.com.', ok: 'Your email app is opening with the message ready. If nothing happens, copy the message and send it to ', copia: 'Copy the message', fatto: 'Copied' }
    : { vuoto: 'Compila questo campo.', mail: 'Controlla l’indirizzo: serve qualcosa come nome@azienda.it.', ok: 'Si apre il tuo programma di posta con il messaggio pronto. Se non succede nulla, copia il messaggio e mandalo a ', copia: 'Copia il messaggio', fatto: 'Copiato' };
  function errore(c) {
    var t = c.required && !c.value.trim() ? T.vuoto : c.type === 'email' && c.value && !/^\S+@\S+\.\S{2,}$/.test(c.value) ? T.mail : '', s = d.getElementById(c.id + '-e');
    if (s) s.textContent = t; if (t) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid'); return t;
  }
  $$('form[data-mail]').forEach(function (f) {
    f.noValidate = true;
    f.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid')) errore(e.target); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var campi = $$('input[id],select[id],textarea[id]', f), male = campi.filter(errore);
      if (male.length) { male[0].focus(); return; }
      var righe = campi.filter(function (c) { return c.value.trim(); }).map(function (c) { return $('label[for="' + c.id + '"]', f).textContent.replace(/\s*\(.*\)/, '') + ': ' + c.value.trim(); });
      if (f.dataset.allegato && window[f.dataset.allegato]) righe.push('', window[f.dataset.allegato]());
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(righe.join('\n'));
      $('.stato', f).textContent = T.ok + f.dataset.mail + '.';
      /* Chi usa la posta dal browser non ha un programma che si apre: può copiare tutto */
      var c = $('.copia', f); if (!c) { c = d.createElement('button'); c.type = 'button'; c.className = 'copia'; f.appendChild(c); }
      c.textContent = T.copia; c.hidden = !navigator.clipboard;
      c.onclick = function () { navigator.clipboard.writeText(righe.join('\n')).then(function () { c.textContent = T.fatto; }); };
    });
  });
/*SITO*/
})();
"""
