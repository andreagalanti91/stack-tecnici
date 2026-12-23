"""Apertura ferma per i siti con la scena 3D: la stessa inquadratura, già disegnata, per chi non ha WebGL2, JavaScript o vuole meno movimento."""
CSS = """
.fermo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.js .hero:not(.statico) .fermo{visibility:hidden}
html:not(.js) .vetro>:first-child,html:not(.js) .quadro>:first-child{opacity:1;transform:none}
/* menu aperto sul telefono: la barra prende i colori del pannello e il pulsante diventa una X */
.nav:has([data-menu][aria-expanded=true]){background:none!important;box-shadow:none!important;color:var(--menu)}.nav:has([data-menu][aria-expanded=true]) .logo{color:inherit}
[data-menu][aria-expanded=true] svg{display:none}[data-menu][aria-expanded=true]::before{content:'';width:24px;height:24px;background:linear-gradient(currentColor,currentColor) 50%/20px 1.6px no-repeat,linear-gradient(currentColor,currentColor) 50%/1.6px 20px no-repeat;transform:rotate(45deg)}
@media (max-width:960px){.fermo img{object-position:bottom}}
"""
HTML = '<picture class="fermo"><source media="(max-width:960px)" srcset="img/hero-m.webp" width="780" height="1688"><img src="img/hero.webp" width="1440" height="900" alt=""></picture>'
# Le animazioni le accende o le spegne ../../shared/js/moto.js
JS = "<script>document.documentElement.classList.add('js')</script>"
