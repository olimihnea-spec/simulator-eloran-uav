"""incarca.py - citeste rezultatele precalculate (JSON) pentru aplicatie.

Ce face : intoarce tabele pandas din rezultate/e02, e05, e06, e08, e10 si statiile.
Citeste : ../rezultate/*.json, ../date/statii_lant_7990_mediterana.json
Scrie   : nimic.
Apelat de: app.py
"""
import json
from pathlib import Path

import pandas as pd

RADACINA = Path(__file__).resolve().parent.parent
REZ = RADACINA / "rezultate"
DATE = RADACINA / "date"


def _json(cale):
    with open(cale, encoding="utf-8") as f:
        return json.load(f)


def omogen():
    """Pasul 5: sol omogen, GRWAVE si LFMF."""
    return pd.DataFrame(_json(REZ / "e02_faza_inaltime.json")["rezultate"])


def pozitie_lant():
    """Pasul 8: eroare orizontala pe lantul 7990 (ipotetic)."""
    d = _json(REZ / "e05_pozitie_lant_7990_mediterana.json")
    return d, pd.DataFrame(d["rezultate"])


def raza_dem():
    """Pasul 9: DEM + raza locala."""
    d = _json(REZ / "e06_raza_locala_dem.json")
    return d, pd.DataFrame(d["rezultate"])


def statii():
    return _json(DATE / "statii_lant_7990_mediterana.json")


def dem_3d():
    """Grila de relief simplificata (e10)."""
    return _json(REZ / "e10_dem_papusa_3d.json")


def pondere():
    """Eroarea cu ponderea radiala (e08)."""
    return _json(REZ / "e08_pondere_radiala.json")
