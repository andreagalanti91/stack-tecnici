"""Per chi ha "riduci movimento": la pagina resta ferma, ma un pulsante in apertura accende le animazioni per quella visita.
Usa lo stesso script di fermo.py; qui cambia solo il pulsante, adatto alle pagine con comandi in fondo all'apertura."""
from fermo import JS
CSS = """
.moto{display:none;position:absolute;z-index:20;right:var(--gut);top:96px;align-items:center;gap:10px;min-height:48px;padding:0 20px;border-radius:24px;background:#fff;color:#101517;font-weight:600;font-size:16px;box-shadow:0 2px 14px #0000002e}.calmo .moto{display:inline-flex}
@media (max-width:960px){.moto{z-index:51;top:14px;right:calc(var(--gut) + 52px);width:44px;min-height:44px;padding:0;justify-content:center}.moto span{display:none}html:has([data-menu][aria-expanded=true]) .moto{display:none}}
"""
HTML = JS + '<button type="button" class="moto" aria-label="Attiva le animazioni" onclick="try{sessionStorage.setItem(\'moto\',1)}catch(e){}location.reload()"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9-5.5z" fill="currentColor"/></svg><span>Attiva le animazioni</span></button>'
