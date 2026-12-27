"""incarca.py - citeste rezultatele precalculate (JSON) pentru aplicatie.

Ce face : intoarce tabele pandas din rezultate/e02, e05, e06, e08, e10, ai/ si statiile.
Citeste : ../rezultate/*.json, ../date/statii_lant_7990_mediterana.json
Scrie   : nimic.
Apelat de: app.py
"""
import json
from pathlib import Path

import pandas as pd

# English labels for the Romanian values stored in the result files
EN = {"acelasi_sol_campie_3": "same ground, plain 3 mS/m", "acelasi_sol_munte_0.3": "same ground, mountain 0.3 mS/m",
      "vest_munte_0.1_rest_campie_3": "west mountain 0.1, rest plain 3", "vest_munte_0.3_rest_campie_3": "west mountain 0.3, rest plain 3",
      "Papusa": "Papusa Peak", "punct_masina_v02": "car point", "aproape": "near-weighted", "uniform": "uniform",
      "apropiat": "nearest", "biliniar": "bilinear"}


def en(df, *cols):
    """Replace Romanian category values with English labels."""
    for c in cols:
        df[c] = df[c].map(lambda v: EN.get(v, v))
    return df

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


def ai_recomandari():
    """Daily AI recommendations (ai_s02_invata)."""
    return _json(REZ / "ai" / "recomandari.json")


def ai_jurnal():
    """Daily AI learning log."""
    return _json(REZ / "ai" / "jurnal_invatare.json")


def ai_sensibilitate():
    """Sobol sensitivity indices (ai_s04_sensibilitate)."""
    return _json(REZ / "ai" / "sensibilitate.json")


def ai_raport_en():
    """Automatic daily report, English summary (ai_s05_raport)."""
    p = REZ / "ai" / "raport_zilnic_en.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


def sezon():
    """Pasul 19: iarna fata de vara (s01_sezon_iarna_vara)."""
    return _json(REZ / "s01_sezon_iarna_vara.json")


def diferential():
    """Pasul 20: eLoran diferential (s02_eloran_diferential)."""
    return _json(REZ / "s02_eloran_diferential.json")
