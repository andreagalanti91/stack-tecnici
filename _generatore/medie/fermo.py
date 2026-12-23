"""Apertura ferma per i siti con la scena 3D: la stessa inquadratura, già disegnata, per chi non ha WebGL2, JavaScript o vuole meno movimento."""
CSS = """
.fermo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.js .hero:not(.statico) .fermo{visibility:hidden}
html:not(.js) .vetro>:first-child,html:not(.js) .quadro>:first-child{opacity:1;transform:none}
/* menu aperto sul telefono: la barra prende i colori del pannello e il pulsante diventa una X */
.nav:has([data-menu][aria-expanded=true]){background:none!important;box-shadow:none!important;color:var(--menu)}.nav:has([data-menu][aria-expanded=true]) .logo{color:inherit}
[data-menu][aria-expanded=true] svg{display:none}[data-menu][aria-expanded=true]::before{content:'';width:24px;height:24px;background:linear-gradient(currentColor,currentColor) 50%/20px 1.6px no-repeat,linear-gradient(currentColor,currentColor) 50%/1.6px 20px no-repeat;transform:rotate(45deg)}
.moto{display:none;position:absolute;z-index:3;right:var(--gut);bottom:clamp(20px,3.4vw,48px);align-items:center;gap:10px;min-height:52px;padding:0 22px;border:0;border-radius:26px;background:#fff;color:var(--ink);font:600 17px/1 var(--font);cursor:pointer}.calmo .moto{display:inline-flex}
@media (max-width:960px){.moto{z-index:60;top:18px;bottom:auto;right:calc(var(--gut) + 50px);width:44px;min-height:44px;padding:0;justify-content:center}.moto span{display:none}html:has([data-menu][aria-expanded=true]) .moto{display:none}}
@media (max-width:960px){.fermo img{object-position:bottom}}
"""
HTML = '<picture class="fermo"><source media="(max-width:960px)" srcset="img/hero-m.webp" width="780" height="1688"><img src="img/hero.webp" width="1440" height="900" alt=""></picture><button type="button" class="moto" aria-label="Attiva le animazioni" onclick="try{sessionStorage.setItem(\'moto\',1)}catch(e){}location.reload()"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9-5.5z" fill="currentColor"/></svg><span>Attiva le animazioni</span></button>'
# Chi ha "riduci movimento" sul dispositivo vede la pagina ferma, ma può accendere le animazioni per quella visita
JS = """<script>(function(){var h=document.documentElement,q='(prefers-reduced-motion: reduce)',mm=matchMedia.bind(window),si;h.classList.add('js');if(!mm(q).matches)return;try{si=sessionStorage.getItem('moto')}catch(e){}
if(!si){h.classList.add('calmo');return}document.querySelectorAll('style').forEach(function(s){s.textContent=s.textContent.replace('(prefers-reduced-motion:reduce)','not all')});window.matchMedia=function(s){return s===q?mm('not all'):mm(s)}})()</script>"""
