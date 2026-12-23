"""Apertura ferma per i siti con la scena 3D: la stessa inquadratura, già disegnata, per chi non ha WebGL2, JavaScript o vuole meno movimento."""
CSS = """
.fermo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.js .hero:not(.statico) .fermo{visibility:hidden}
html:not(.js) .vetro>:first-child,html:not(.js) .quadro>:first-child{opacity:1;transform:none}
@media (max-width:960px){.fermo img{object-position:bottom}}
"""
HTML = '<picture class="fermo"><source media="(max-width:960px)" srcset="img/hero-m.webp" width="780" height="1688"><img src="img/hero.webp" width="1440" height="900" alt=""></picture>'
JS = "<script>document.documentElement.classList.add('js')</script>"
