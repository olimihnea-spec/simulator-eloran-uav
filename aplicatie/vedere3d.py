"""vedere3d.py - fila 3D: muntele (DEM), drona si masina, cu coordonate, inaltimi si eroarea eLoran.

Ce face : deseneaza relieful cu Plotly si cele doua vehicule; eticheta fiecaruia arata lat/lon WGS84,
          altitudinea fata de nivelul marii, inaltimea fata de sol si eroarea orizontala estimata.
Citeste : prin incarca.py (rezultate/e10_dem_papusa_3d.json, rezultate/e08_pondere_radiala.json).
Scrie   : nimic.
Apelat de: app.py (fila "Vedere 3D").
"""
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

import incarca

MARIRE = 20  # sageata erorii e marita, altfel nu s-ar vedea pe o harta de 24 km


def _eticheta(nume, lat, lon, teren, agl, eroare):
    return (f"<b>{nume}</b><br>lat {lat:.5f}°  lon {lon:.5f}° (WGS84)<br>"
            f"altitudine {teren + agl:.0f} m (fata de mare)<br>inaltime fata de sol {agl:g} m<br>eroare eLoran: {eroare}")


def afiseaza():
    dem, poz = incarca.dem_3d(), incarca.pondere()
    st.subheader("Vedere 3D: drona deasupra Varfului Papusa si masina la sol")
    agl = st.select_slider("Inaltimea dronei fata de sol (m)", [120, 500, 1000], value=1000)
    d, m = dem["puncte"]["drona_Papusa"], dem["puncte"]["masina_v02"]
    rez = {(r["receptor"], r["h_m"]): r for r in poz["rezultate"]}
    r = rez.get(("Papusa", float(agl)))
    if r:
        txt_d = f"~{r['eroare_oriz_m_neliniar']:.1f} m (est {r['est_m']:+.1f}, nord {r['nord_m']:+.1f})"
    else:
        txt_d = "nedeterminata la 120 m (metoda nu e de incredere aici)"
    fig = go.Figure()
    fig.add_surface(x=dem["lon"], y=dem["lat"], z=dem["z_m"], showscale=False, opacity=0.95,
                    colorscale=[[0, "#eef3e8"], [1, "#3f5f3c"]], hoverinfo="skip")
    zd = d["teren_m"] + agl
    fig.add_scatter3d(x=[d["lon"], d["lon"]], y=[d["lat"], d["lat"]], z=[d["teren_m"], zd], mode="lines",
                      line=dict(color="#555", width=3, dash="dash"), showlegend=False, hoverinfo="skip")
    fig.add_scatter3d(x=[d["lon"]], y=[d["lat"]], z=[zd], mode="markers+text", name="drona",
                      marker=dict(size=7, color="#1f4e8c", symbol="diamond"), text=["drona"], textposition="top center",
                      hovertext=[_eticheta("Drona", d["lat"], d["lon"], d["teren_m"], agl, txt_d)], hoverinfo="text")
    if r:
        dlat = r["nord_m"] * MARIRE / 111320
        dlon = r["est_m"] * MARIRE / (111320 * math.cos(math.radians(d["lat"])))
        fig.add_scatter3d(x=[d["lon"], d["lon"] + dlon], y=[d["lat"], d["lat"] + dlat], z=[zd, zd], mode="lines",
                          line=dict(color="#b2182b", width=6), name=f"eroare (marita x{MARIRE})", hoverinfo="skip")
    fig.add_scatter3d(x=[m["lon"]], y=[m["lat"]], z=[m["teren_m"] + 1.5], mode="markers+text", name="masina",
                      marker=dict(size=7, color="#e08214", symbol="square"), text=["masina"], textposition="top center",
                      hovertext=[_eticheta("Masina", m["lat"], m["lon"], m["teren_m"], 1.5,
                                           "~0 m (harta ASF e facuta la sol)")], hoverinfo="text")
    fig.update_layout(height=620, margin=dict(l=0, r=0, t=10, b=0), legend=dict(orientation="h", y=1.02),
                      scene=dict(xaxis_title="longitudine", yaxis_title="latitudine", zaxis_title="altitudine (m)",
                                 aspectmode="manual", aspectratio=dict(x=1, y=1.04, z=0.25),
                                 camera=dict(eye=dict(x=0.9, y=-1.5, z=1.2))))
    st.plotly_chart(fig, width="stretch")
    c1, c2 = st.columns(2)
    c1.markdown(_eticheta("Drona", d["lat"], d["lon"], d["teren_m"], agl, txt_d).replace("<br>", "  \n").replace("<b>", "**").replace("</b>", "**"))
    c2.markdown(_eticheta("Masina", m["lat"], m["lon"], m["teren_m"], 1.5, "~0 m (harta ASF e facuta la sol)").replace("<br>", "  \n").replace("<b>", "**").replace("</b>", "**"))
    st.caption(f"Relief exagerat vertical (~x3). Sageata rosie arata directia erorii, marita x{MARIRE}. "
               "Erori estimate cu ponderea radiala (pasul 14), statii ipotetice (lantul 7990), regula de sol ilustrativa. "
               "Relief: Copernicus DEM GLO-30 (c) DLR e.V. / Airbus, esantionat.")
