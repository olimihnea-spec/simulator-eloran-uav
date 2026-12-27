"""app.py - Simulator eLoran pentru drone: efectul altitudinii asupra undei de sol.

Ce face : orchestreaza 10 file (vedere 3D, despre, calculator, sol omogen, lant 7990, DEM Parang,
          cercetare si drepturi, legislatie, bibliografie, GDPR).
Citeste : prin incarca.py (JSON precalculate) si fizica.py (formula DeMinco).
Scrie   : nimic.
Pornire : streamlit run aplicatie/app.py
Apelat de: Streamlit (punct de intrare).
Nota    : codul GRWAVE NU face parte din aplicatie (licenta neclarificata);
          aplicatia arata doar rezultatele lui precalculate.
"""
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from pathlib import Path

import incarca
import texte
import vedere3d
from fizica import dtau_deminco_us

C_M_US = 299.792458  # metri pe microsecunda

st.set_page_config(page_title="Simulator eLoran UAV", layout="wide")
st.image(str(Path(__file__).parent / "imagini" / "eloran_interfata.webp"), width="stretch")
st.title("Simulator eLoran pentru drone - efectul altitudinii")
st.caption("Versiune de lucru, 27 decembrie 2026. Rezultate de cercetare, neconfirmate prin masuratori. "
           "© 2026 Oliviu-Mihnea Gămulescu, Universitatea „Constantin Brâncuși” din Târgu Jiu.")

with st.sidebar:
    st.markdown("### Autor")
    st.markdown(texte.AUTOR)
    st.caption("© 2026 Oliviu-Mihnea Gămulescu. Conținut științific: toate drepturile rezervate. Cod: MIT.")

file = st.tabs(["Vedere 3D", "Despre", "Calculator", "Sol omogen", "Lantul 7990 (ipotetic)", "Relief Parang",
                "Cercetarea și drepturile", "Legislație", "Bibliografie", "Confidențialitate (GDPR)"])

# ---------------------------------------------------------------- Vedere 3D
with file[0]:
    vedere3d.afiseaza()

# ---------------------------------------------------------------- Despre
with file[1]:
    st.markdown(
        """
**Intrebarea:** cu cat se schimba intarzierea semnalului eLoran (100 kHz) cand receptorul
urca de la sol la altitudinea unei drone, peste relief muntos slab conductor?

**Metode:** ITU-R P.368 LFMF (NTIA, serie de reziduuri), GRWAVE (CCIR 1990) si formula
factorului de inaltime DeMinco (NTIA 86-203). Pe trasee mixte: Millington la sol, apoi
factorul de inaltime cu solul de sub receptor (procedura DeMinco 1986).

**Limite declarate:**
- statiile lantului 7990 sunt fostele statii Loran-C, folosite doar ca **geometrie ipotetica**;
- regula altitudine -> conductivitate este **ilustrativa**; Romania nu are harta in ITU-R P.832;
- Pamant neted (relieful intra doar prin solul de sub receptor), fara unda ionosferica, fara zgomot.
"""
    )

# ---------------------------------------------------------------- Calculator
with file[2]:
    st.subheader("Factorul de inaltime (formula DeMinco), calculat in direct")
    c1, c2, c3 = st.columns(3)
    sigma_ms = c1.select_slider("Conductivitate sol (mS/m)", [0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0], value=0.3)
    eps = c2.slider("Permitivitate relativa", 3, 40, 15)
    h = c3.slider("Altitudinea antenei fata de sol (m)", 2, 1500, 500, step=10)
    dt = dtau_deminco_us(sigma_ms * 1e-3, eps, h)
    m1, m2 = st.columns(2)
    m1.metric("Schimbarea intarzierii", f"{dt:.3f} us")
    m2.metric("Echivalent in distanta", f"{dt * C_M_US:.0f} m")

    hs = np.arange(2, 1501, 10)
    fig = go.Figure()
    for s in (0.1, 0.3, 1.0, 3.0):
        fig.add_scatter(x=hs, y=[dtau_deminco_us(s * 1e-3, eps, x) for x in hs], mode="lines", name=f"{s} mS/m")
    ref = incarca.omogen()
    ref = ref[ref.d_km == 500]
    fig.add_scatter(x=ref.h_m, y=ref.dtau_us_lfmf, mode="markers", name="LFMF, 500 km (eps 15)",
                    marker=dict(size=9, symbol="circle-open", color="black"))
    fig.update_layout(xaxis_title="Altitudine (m)", yaxis_title="Schimbarea intarzierii (us)",
                      title=f"Formula DeMinco (linii, eps={eps}) si LFMF (puncte, eps=15)", height=420)
    st.plotly_chart(fig, width="stretch")
    st.caption("Diferenta DeMinco - LFMF: 1-10 % (nota pasului 11). La sol foarte slab conductor conteaza si permitivitatea.")

# ---------------------------------------------------------------- Sol omogen
with file[3]:
    st.subheader("Sol omogen: GRWAVE si LFMF (precalculat)")
    df = incarca.omogen()
    d = st.select_slider("Distanta pana la statie (km)", sorted(df.d_km.unique()), value=500)
    sub = df[df.d_km == d].copy()
    sub["sigma (mS/m)"] = (sub.sigma_S_m * 1e3).map(lambda v: f"{v:g}")
    fig = px.line(sub, x="h_m", y="dtau_us_lfmf", color="sigma (mS/m)", markers=True,
                  labels={"h_m": "Altitudine (m)", "dtau_us_lfmf": "Schimbarea intarzierii (us)"},
                  title=f"LFMF la {d} km")
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Diferenta maxima GRWAVE - LFMF in tot tabelul: {df.dif_us.abs().max():.4f} us.")
    st.dataframe(sub[["sigma (mS/m)", "h_m", "dtau_us_lfmf", "dtau_us_grwave", "dif_us", "dtau_m_lfmf"]],
                 hide_index=True, width="stretch")

# ---------------------------------------------------------------- Lant 7990
with file[4]:
    st.subheader("Eroarea de pozitie cu geometria fostului lant 7990 (ipotetic)")
    meta, df = incarca.pozitie_lant()
    st_ = incarca.statii()["statii"]
    rec = meta["receptor"]
    harta = go.Figure()
    harta.add_scattergeo(lat=[s["lat"] for s in st_], lon=[s["lon"] for s in st_],
                         text=[s["nume"] for s in st_], mode="markers+text", textposition="top center",
                         marker=dict(size=9), name="statii (ipotetic)")
    harta.add_scattergeo(lat=[rec[1]], lon=[rec[2]], text=[rec[0]], mode="markers+text",
                         textposition="bottom center", marker=dict(size=11, symbol="star"), name="receptor")
    harta.update_geos(projection_type="mercator", lataxis_range=[33, 48], lonaxis_range=[0, 32],
                      showcountries=True, showland=True)
    harta.update_layout(height=420, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(harta, width="stretch")
    st.write(f"HDOP = {meta['HDOP']:.2f}. Ipoteza: {meta['ipoteza']}")
    fig = px.bar(df, x="h_m", y="eroare_oriz_m_neliniar", color="scenariu", barmode="group",
                 labels={"h_m": "Altitudine (m)", "eroare_oriz_m_neliniar": "Eroare orizontala (m)"})
    st.plotly_chart(fig, width="stretch")
    st.caption("Cand solul e acelasi spre toate statiile, efectul e comun si il preia ceasul receptorului.")

# ---------------------------------------------------------------- DEM Parang
with file[5]:
    st.subheader("Relief real (Copernicus DEM) si raza pe care conteaza solul")
    meta, df = incarca.raza_dem()
    st.write(meta["regula_sol"])
    c1, c2, c3 = st.columns(3)
    r = c1.selectbox("Receptor", sorted(df.receptor.unique()))
    pond = c2.selectbox("Ponderare", sorted(df.ponderare.unique()))
    dem = c3.selectbox("Citire DEM", sorted(df.dem.unique()))
    sub = df[(df.receptor == r) & (df.ponderare == pond) & (df.dem == dem)].copy()
    sub["altitudine (m)"] = sub.h_m.map(lambda v: f"{v:g}")
    fig = px.line(sub, x="raza_km", y="eroare_oriz_m_neliniar", color="altitudine (m)", markers=True,
                  labels={"raza_km": "Raza locala (km)", "eroare_oriz_m_neliniar": "Eroare orizontala (m)"})
    st.plotly_chart(fig, width="stretch")
    st.caption("Raza fixa de mai sus e ilustrativa. Verificarea numerica (teorema compensatiei, pasii 13-14) arata ca "
               "la 1000 m ~1/2 din efect vine din primul km si ~3/4 din primii 5 km; cu aceasta pondere, la Papusa "
               "eroarea este ~1 m la 500 m si ~35 m la 1000 m.")

# ---------------------------------------------------------------- texte statice
with file[6]:
    st.markdown(texte.CERCETARE)
    st.markdown(texte.DREPTURI)
with file[7]:
    st.markdown(texte.LEGISLATIE)
with file[8]:
    st.markdown(texte.BIBLIOGRAFIE)
with file[9]:
    st.markdown(texte.GDPR)
