"""Pulsante "Attiva le animazioni" per i siti con palco.js: chi ha "riduci movimento" vede la pagina ferma e può accenderle per quella visita."""
from fermo import JS
CSS = """
.moto{display:none;position:fixed;z-index:45;left:50%;bottom:22px;transform:translateX(-50%);align-items:center;gap:12px;min-height:54px;padding:0 26px;border:0;border-radius:27px;background:#fff;color:#111;box-shadow:0 0 0 2px #111;font-family:inherit;font-weight:600;font-size:17px;line-height:1;white-space:nowrap;cursor:pointer}.calmo .moto{display:inline-flex}
/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
"""
INIZIO = JS + '<button type="button" class="moto" onclick="try{sessionStorage.setItem(\'moto\',1)}catch(e){}location.reload()"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9-5.5z" fill="currentColor"/></svg>Attiva le animazioni</button>'
