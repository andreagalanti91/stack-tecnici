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
"""
