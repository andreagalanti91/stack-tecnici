"""Home delle aziende tra 1 e 10 milioni di fatturato: stessi pezzi comuni dei siti in ../medie."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'medie'))
from comune import *  # noqa

# Barra sopra il pannello di navigazione quando è aperto; movimento di base
AGGIUNTE = """
.nav.aperta{--sulmenu:1;background:none!important;box-shadow:none!important}
.vid.pieno{aspect-ratio:auto;position:absolute;inset:0}
.vid.pieno video{position:absolute;inset:0}
.btn{white-space:nowrap}
@media (prefers-reduced-motion:reduce){.lento *{animation:none!important}}
.moto{display:none;align-items:center;gap:9px;min-height:44px;padding:0 14px;border:1px solid currentColor;border-radius:99px;background:none;color:inherit;font:inherit;font-size:15px;line-height:1;white-space:nowrap;cursor:pointer}
.calmo .moto{display:inline-flex}.nav.aperta .moto{display:none}
@media (max-width:1240px){.moto{width:44px;padding:0;justify-content:center;flex:none}.moto span{display:none}}
"""

# Chi ha "riduci movimento" sul dispositivo vede la pagina ferma, ma può accendere le animazioni per quella visita
MOTO_JS = """<script>(function(){var h=document.documentElement,q='(prefers-reduced-motion: reduce)',mm=matchMedia.bind(window),si;if(!mm(q).matches)return;try{si=sessionStorage.getItem('moto')}catch(e){}
if(!si){h.classList.add('calmo');return}document.querySelectorAll('style').forEach(function(s){s.textContent=s.textContent.replace(/\\(prefers-reduced-motion: ?reduce\\)/g,'not all')});window.matchMedia=function(s){return mm(s===q?'not all':s)}})()</script>"""
MOTO = """<button type="button" class="moto" aria-label="Attiva le animazioni" onclick="try{sessionStorage.setItem('moto',1)}catch(e){}scrollTo(0,0);location.reload()"><svg width="13" height="13" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9-5.5z" fill="currentColor"/></svg><span>Attiva le animazioni</span></button>"""

_scrivi = write


def write(path, html):
    """Aggiunge a ogni home il pulsante accanto al logo, poi scrive la pagina."""
    testa, resto = html.split('<body>', 1)
    prima, dopo = resto.split('<header class="nav">', 1)
    logo, dopo = dopo.split('</a>', 1)
    _scrivi(path, testa + '<body>' + MOTO_JS + prima + '<header class="nav">' + logo + '</a>' + MOTO + dopo)
