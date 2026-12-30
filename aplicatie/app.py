"""app.py - eLoran UAV Simulator: altitude effect on the ground wave (English interface).

Ce face : orchestrates 12 tabs (3D view, instruments (simulated), AI daily simulation, about, calculator, homogeneous ground, chain 7990, Parang terrain,
          research and rights, legislation, references, GDPR).
Citeste : via incarca.py (precomputed JSON) and fizica.py (DeMinco formula).
Scrie   : nothing.
Pornire : streamlit run aplicatie/app.py
Apelat de: Streamlit (entry point).
Nota    : the GRWAVE code is NOT part of the app (licence unclear); only its precomputed results are shown.
"""
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from pathlib import Path

import incarca
import texte
import vedere3d
import ai_fila
import sezon_dif
import instrumente
from fizica import dtau_deminco_us

C_M_US = 299.792458  # metres per microsecond

st.set_page_config(page_title="eLoran UAV Simulator", layout="wide")
st.image(str(Path(__file__).parent / "imagini" / "eloran_interfata_en.webp"), width="stretch")
st.title("eLoran simulator for drones – the altitude effect")
st.caption(f"Working version 1.x; results last updated {incarca.ai_recomandari()['data']} (daily AI simulation). "
           "Research results, not yet confirmed by measurements. "
           "© 2026 Oliviu-Mihnea Gămulescu, “Constantin Brâncuși” University of Târgu Jiu.")

with st.sidebar:
    st.markdown("### Author")
    st.markdown(texte.AUTOR)
    st.caption("© 2026 Oliviu-Mihnea Gămulescu. Scientific content: all rights reserved. Code: MIT.")

file = st.tabs(["3D view", "Instruments (simulated)", "AI daily simulation", "About", "Calculator", "Homogeneous ground", "Chain 7990 (hypothetical)", "Parang terrain",
                "Research and rights", "Legislation", "References", "Privacy (GDPR)"])

# ---------------------------------------------------------------- 3D view
with file[0]:
    vedere3d.afiseaza()
    sezon_dif.afiseaza()
    sezon_dif.subteran()

# ---------------------------------------------------------------- Instruments (simulated)
with file[1]:
    instrumente.afiseaza()

# ---------------------------------------------------------------- AI daily simulation
with file[2]:
    ai_fila.afiseaza()

# ---------------------------------------------------------------- About
with file[3]:
    st.markdown(
        """
**The question:** how much does the eLoran (100 kHz) signal delay change when the receiver
rises from the ground to drone altitude over poorly conducting mountainous terrain?

**Methods:** ITU-R P.368 LFMF (NTIA, residue series), GRWAVE (CCIR 1990) and the DeMinco
height-gain formula (NTIA 86-203). On mixed paths: Millington at ground level, then the
height-gain factor with the ground under the receiver (DeMinco 1986 procedure).

**Stated limits:**
- the stations of chain 7990 are the former Loran-C stations, used only as a **hypothetical geometry**;
- ground classes come from the **IGME5000 1:5M geological map** (crystalline / consolidated / unconsolidated), with
  conductivity ranges per class from literature; Romania has no map in ITU-R P.832; the chain-7990 and Parang-terrain
  tabs keep the earlier illustrative altitude rule as a historical step;
- smooth Earth (terrain enters only through the ground under the receiver), no sky wave, no noise.
"""
    )

# ---------------------------------------------------------------- Calculator
with file[4]:
    st.subheader("Height-gain factor (DeMinco formula), computed live")
    c1, c2, c3 = st.columns(3)
    sigma_ms = c1.select_slider("Ground conductivity (mS/m)", [0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0], value=0.3)
    eps = c2.slider("Relative permittivity", 3, 40, 15)
    h = c3.slider("Antenna height above ground (m)", 2, 1500, 500, step=10)
    dt = dtau_deminco_us(sigma_ms * 1e-3, eps, h)
    m1, m2 = st.columns(2)
    m1.metric("Change in delay", f"{dt:.3f} µs")
    m2.metric("Equivalent distance", f"{dt * C_M_US:.0f} m")

    hs = np.arange(2, 1501, 10)
    fig = go.Figure()
    for s in (0.1, 0.3, 1.0, 3.0):
        fig.add_scatter(x=hs, y=[dtau_deminco_us(s * 1e-3, eps, x) for x in hs], mode="lines", name=f"{s} mS/m")
    ref = incarca.omogen()
    ref = ref[ref.d_km == 500]
    fig.add_scatter(x=ref.h_m, y=ref.dtau_us_lfmf, mode="markers", name="LFMF, 500 km (eps 15)",
                    marker=dict(size=9, symbol="circle-open", color="black"))
    fig.update_layout(xaxis_title="Altitude (m)", yaxis_title="Change in delay (µs)",
                      title=f"DeMinco formula (lines, eps={eps}) and LFMF (points, eps=15)", height=420)
    st.plotly_chart(fig, width="stretch")
    st.caption("DeMinco – LFMF difference: 1–10 %. On very poorly conducting ground the permittivity also matters.")

# ---------------------------------------------------------------- Homogeneous ground
with file[5]:
    st.subheader("Homogeneous ground: GRWAVE and LFMF (precomputed)")
    df = incarca.omogen()
    d = st.select_slider("Distance to station (km)", sorted(df.d_km.unique()), value=500)
    sub = df[df.d_km == d].copy()
    sub["sigma (mS/m)"] = (sub.sigma_S_m * 1e3).map(lambda v: f"{v:g}")
    fig = px.line(sub, x="h_m", y="dtau_us_lfmf", color="sigma (mS/m)", markers=True,
                  labels={"h_m": "Altitude (m)", "dtau_us_lfmf": "Change in delay (µs)"},
                  title=f"LFMF at {d} km")
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Largest GRWAVE – LFMF difference in the whole table: {df.dif_us.abs().max():.4f} µs.")
    tab = sub[["sigma (mS/m)", "h_m", "dtau_us_lfmf", "dtau_us_grwave", "dif_us", "dtau_m_lfmf"]].rename(columns={
        "h_m": "altitude (m)", "dtau_us_lfmf": "LFMF (µs)", "dtau_us_grwave": "GRWAVE (µs)",
        "dif_us": "difference (µs)", "dtau_m_lfmf": "LFMF (m)"})
    st.dataframe(tab, hide_index=True, width="stretch")

# ---------------------------------------------------------------- Chain 7990
with file[6]:
    st.subheader("Position error with the geometry of the former chain 7990 (hypothetical)")
    meta, df = incarca.pozitie_lant()
    df = incarca.en(df, "scenariu")
    st_ = incarca.statii()["statii"]
    rec = meta["receptor"]
    harta = go.Figure()
    harta.add_scattergeo(lat=[s["lat"] for s in st_], lon=[s["lon"] for s in st_],
                         text=[s["nume"] for s in st_], mode="markers+text", textposition="top center",
                         marker=dict(size=9), name="stations (hypothetical)")
    harta.add_scattergeo(lat=[rec[1]], lon=[rec[2]], text=["Papusa Peak (Parang)"], mode="markers+text",
                         textposition="bottom center", marker=dict(size=11, symbol="star"), name="receiver")
    harta.update_geos(projection_type="mercator", lataxis_range=[33, 48], lonaxis_range=[0, 32],
                      showcountries=True, showland=True)
    harta.update_layout(height=420, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(harta, width="stretch")
    st.write(f"HDOP = {meta['HDOP']:.2f}. Assumptions: DeMinco procedure (variant B); illustrative 'west' sector "
             "240–300°; smooth Earth; no noise.")
    fig = px.bar(df, x="h_m", y="eroare_oriz_m_neliniar", color="scenariu", barmode="group",
                 labels={"h_m": "Altitude (m)", "eroare_oriz_m_neliniar": "Horizontal error (m)", "scenariu": "scenario"})
    st.plotly_chart(fig, width="stretch")
    st.caption("When the ground is the same towards all stations, the effect is common and the receiver clock absorbs it.")

# ---------------------------------------------------------------- Parang terrain
with file[7]:
    st.subheader("Real terrain (Copernicus DEM) and the radius within which the ground matters")
    st.warning("Historical step (fixed radius, earlier illustrative altitude rule). Current results use radial "
               "weighting and ground classes from geology (IGME5000): see the 3D view and AI tabs.")
    meta, df = incarca.raza_dem()
    df = incarca.en(df, "receptor", "ponderare", "dem")
    st.write("ILLUSTRATIVE ground rule: ≥1000 m → 0.1 mS/m; 500–1000 m → 1 mS/m; <500 m → 3 mS/m.")
    c1, c2, c3 = st.columns(3)
    r = c1.selectbox("Receiver", sorted(df.receptor.unique()))
    pond = c2.selectbox("Weighting", sorted(df.ponderare.unique()))
    dem = c3.selectbox("DEM sampling", sorted(df.dem.unique()))
    sub = df[(df.receptor == r) & (df.ponderare == pond) & (df.dem == dem)].copy()
    sub["altitude (m)"] = sub.h_m.map(lambda v: f"{v:g}")
    fig = px.line(sub, x="raza_km", y="eroare_oriz_m_neliniar", color="altitude (m)", markers=True,
                  labels={"raza_km": "Local radius (km)", "eroare_oriz_m_neliniar": "Horizontal error (m)"})
    st.plotly_chart(fig, width="stretch")
    st.caption("The fixed radius above is illustrative. The numerical check (compensation theorem) shows that at 1000 m "
               "about 1/2 of the effect comes from the first km and about 3/4 from the first 5 km; with this weighting and "
               "ground classes from geology, the error at Papusa Peak is below 1 m at 500 m and about 30 m at 1000 m.")

# ---------------------------------------------------------------- static texts
with file[8]:
    st.markdown(texte.CERCETARE)
    st.markdown(texte.DREPTURI)
with file[9]:
    st.markdown(texte.LEGISLATIE)
with file[10]:
    st.markdown(texte.BIBLIOGRAFIE)
with file[11]:
    st.markdown(texte.GDPR)
