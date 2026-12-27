"""vedere3d.py - 3D tab: the mountain (DEM), the drone and the car, with coordinates, heights and eLoran error.

Ce face : draws the terrain with Plotly and both vehicles; each label shows lat/lon WGS84,
          altitude above sea level, height above ground and the estimated horizontal error.
Citeste : prin incarca.py (rezultate/e10_dem_papusa_3d.json, rezultate/e08_pondere_radiala.json).
Scrie   : nimic.
Apelat de: app.py (fila "Vedere 3D").
"""
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

import incarca

MARIRE = 20  # the error arrow is magnified, otherwise invisible on a 24 km map


def _eticheta(nume, lat, lon, teren, agl, eroare):
    return (f"<b>{nume}</b><br>lat {lat:.5f}°  lon {lon:.5f}° (WGS84)<br>"
            f"altitude {teren + agl:.0f} m (above sea level)<br>height above ground {agl:g} m<br>eLoran error: {eroare}")


def afiseaza():
    dem, poz = incarca.dem_3d(), incarca.pondere()
    st.subheader("3D view: drone above Papusa Peak and car on the ground")
    agl = st.select_slider("Drone height above ground (m)", [120, 500, 1000], value=1000)
    d, m = dem["puncte"]["drona_Papusa"], dem["puncte"]["masina_v02"]
    rez = {(r["receptor"], r["h_m"]): r for r in poz["rezultate"]}
    r = rez.get(("Papusa", float(agl)))
    if r:
        txt_d = f"~{r['eroare_oriz_m_neliniar']:.1f} m (east {r['est_m']:+.1f}, north {r['nord_m']:+.1f})"
    else:
        txt_d = "not determined at 120 m (the method is not reliable here)"
    fig = go.Figure()
    fig.add_surface(x=dem["lon"], y=dem["lat"], z=dem["z_m"], showscale=False, opacity=0.95,
                    colorscale=[[0, "#eef3e8"], [1, "#3f5f3c"]], hoverinfo="skip")
    zd = d["teren_m"] + agl
    fig.add_scatter3d(x=[d["lon"], d["lon"]], y=[d["lat"], d["lat"]], z=[d["teren_m"], zd], mode="lines",
                      line=dict(color="#555", width=3, dash="dash"), showlegend=False, hoverinfo="skip")
    fig.add_scatter3d(x=[d["lon"]], y=[d["lat"]], z=[zd], mode="markers+text", name="drone",
                      marker=dict(size=7, color="#1f4e8c", symbol="diamond"), text=["drone"], textposition="top center",
                      hovertext=[_eticheta("Drone", d["lat"], d["lon"], d["teren_m"], agl, txt_d)], hoverinfo="text")
    if r:
        dlat = r["nord_m"] * MARIRE / 111320
        dlon = r["est_m"] * MARIRE / (111320 * math.cos(math.radians(d["lat"])))
        fig.add_scatter3d(x=[d["lon"], d["lon"] + dlon], y=[d["lat"], d["lat"] + dlat], z=[zd, zd], mode="lines",
                          line=dict(color="#b2182b", width=6), name=f"error (magnified x{MARIRE})", hoverinfo="skip")
    fig.add_scatter3d(x=[m["lon"]], y=[m["lat"]], z=[m["teren_m"] + 1.5], mode="markers+text", name="car",
                      marker=dict(size=7, color="#e08214", symbol="square"), text=["car"], textposition="top center",
                      hovertext=[_eticheta("Car", m["lat"], m["lon"], m["teren_m"], 1.5,
                                           "~0 m (the ASF map is made at ground level)")], hoverinfo="text")
    fig.update_layout(height=620, margin=dict(l=0, r=0, t=10, b=0), legend=dict(orientation="h", y=1.02),
                      scene=dict(xaxis_title="longitude", yaxis_title="latitude", zaxis_title="altitude (m)",
                                 aspectmode="manual", aspectratio=dict(x=1, y=1.04, z=0.25),
                                 camera=dict(eye=dict(x=0.9, y=-1.5, z=1.2))))
    st.plotly_chart(fig, width="stretch")
    c1, c2 = st.columns(2)
    c1.markdown(_eticheta("Drone", d["lat"], d["lon"], d["teren_m"], agl, txt_d).replace("<br>", "  \n").replace("<b>", "**").replace("</b>", "**"))
    c2.markdown(_eticheta("Car", m["lat"], m["lon"], m["teren_m"], 1.5, "~0 m (the ASF map is made at ground level)").replace("<br>", "  \n").replace("<b>", "**").replace("</b>", "**"))
    st.caption(f"Vertical exaggeration about x3. The red arrow shows the error direction, magnified x{MARIRE}. "
               "Errors estimated with radial weighting, hypothetical stations (chain 7990), ground classes from geology "
               "(IGME5000, nominal 0.1 / 1 / 3 mS/m; data source: IGME5000 © BGR, Hannover, 2005). "
               "Terrain: Copernicus DEM GLO-30 (c) DLR e.V. / Airbus, resampled.")
