"""ai_fila.py - tab "AI daily simulation": recommended altitudes, 95 % error map, learning log.

Ce face : shows the results of the daily simulation + emulator (scripturi/ai_zilnic.py, note of step 16).
Citeste : via incarca.py (rezultate/ai/recomandari.json, rezultate/ai/jurnal_invatare.json).
Scrie   : nothing.
Apelat de: app.py (tab "AI daily simulation").
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import incarca

PUNCTE = {"Papusa Peak": (45.32484, 23.68621), "car point": (45.28, 23.62)}


def _harta(z, lat, lon, titlu, unitate, zmax):
    fig = go.Figure(go.Heatmap(z=z, x=lon, y=lat, colorscale="Blues", zmin=0, zmax=zmax,
                               colorbar=dict(title=unitate), hoverongaps=False,
                               hovertemplate="lat %{y:.2f}° lon %{x:.2f}°<br>%{z:.0f} " + unitate + "<extra></extra>"))
    for n, (a, b) in PUNCTE.items():
        fig.add_scatter(x=[b], y=[a], mode="markers+text", text=[n], textposition="top center", showlegend=False,
                        marker=dict(size=9, color="#e08214", symbol="diamond", line=dict(color="white", width=2)))
    fig.update_layout(title=titlu, height=460, margin=dict(l=0, r=0, t=40, b=0),
                      xaxis_title="longitude", yaxis_title="latitude", yaxis_scaleanchor="x", yaxis_scaleratio=1.42,
                      plot_bgcolor="#d9d9d9")
    return fig


def afiseaza():
    rec, jur = incarca.ai_recomandari(), incarca.ai_jurnal()
    st.subheader("AI daily simulation: where and how high the drone keeps a small eLoran error")
    st.write(f"Every day the simulator generates new random situations (drone position, height 500–1000 m above ground, "
             f"uncertain conductivity of each rock class and permittivity; rock classes from the IGME5000 geological map: "
             f"crystalline, consolidated sedimentary, unconsolidated); a machine-learning emulator (gradient boosting) learns "
             f"from all days. Last update: **{rec['data']}**, **{rec['scenarii_folosite']}** simulated situations.")
    rap = incarca.ai_raport_en()
    if rap:
        st.info(rap)
    lat, lon = rec["lat"], rec["lon"]
    c1, c2 = st.columns(2)
    prag = c1.radio("Error limit (95 % of ground cases)", rec["praguri_m"], format_func=lambda v: f"{v} m", horizontal=True)
    hmax = np.array([[np.nan if v is None else v for v in r] for r in rec[f"h_max_sub_{prag}m"]])
    c1.plotly_chart(_harta(hmax, lat, lon, f"Highest recommended height above ground (error ≤ {prag} m)", "m", 1000),
                    width="stretch")
    h = c2.select_slider("Height above ground (m)", rec["h_m"], value=750)
    p95 = np.clip(np.array(rec["p95_m"][rec["h_m"].index(h)]), 0, None)
    c2.plotly_chart(_harta(p95, lat, lon, f"95 % horizontal error at {h} m above ground", "m", 60), width="stretch")
    st.caption("Grey cells: the limit is exceeded already at 500 m. Darker blue = higher allowed height (left) "
               "or larger error (right). Grid 0.01°.")
    sens = incarca.ai_sensibilitate()
    st.markdown("**Which input drives the error? Sobol sensitivity indices**")
    et = {"lat": "latitude (place)", "lon": "longitude (place)", "h_m": "height above ground",
          "sig_munte": "crystalline rock conductivity", "sig_deal": "consolidated sediment conductivity",
          "sig_campie": "unconsolidated sediment conductivity",
          "eps": "permittivity"}
    fig = go.Figure()
    for k, (nume, sursa) in enumerate((("total (direct simulator)", "direct"), ("first order (direct simulator)", "direct"),
                                       ("total (AI emulator)", "emulator"))):
        ind = "ST" if "total" in nume else "S1"
        fig.add_bar(y=[et[n] for n in et], x=[sens[sursa][n][ind] for n in et], orientation="h", name=nume,
                    marker_color=["#1f4e8c", "#8fb3de", "#bdbdbd"][k])
    fig.update_layout(barmode="group", height=420, margin=dict(l=0, r=0, t=10, b=0), xaxis_title="share of error variance",
                      yaxis_autorange="reversed", legend=dict(orientation="h", y=-0.2))
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Direct simulator: N = {sens['N_direct']} (x 9 runs); AI emulator: N = {sens['N_emulator']}. "
               "First-order indices agree between the two methods; the emulator underestimates the longitude interactions "
               "(it smooths fine terrain detail), so the direct values are the reference. Inputs varied over the ranges of "
               "the daily simulation (Saltelli 2010 / Jansen 1999 estimators).")
    st.markdown("**Is the AI learning? Test on each new day (data the model had not seen)**")
    rows = []
    for j in jur:
        e = j.get("test_zi_noua_emulator") or j.get("test_20pc_emulator")
        b = j.get("test_zi_noua_reper_media") or j.get("test_20pc_reper_media")
        rows.append({"date": j["data"], "situations (total)": j["scenarii_total"],
                     "test": "new day" if "test_zi_noua_emulator" in j else "20 % held out (day 1)",
                     "AI mean error (m)": e["MAE_m"], "naive baseline (m)": b["MAE_m"],
                     "95 % limit covers (share)": j.get("acoperire_p95_zi_noua")})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.caption("Limits: the AI imitates the simulator, it does not learn from measurements. Recommendations inherit all "
               "simulator assumptions (hypothetical stations of chain 7990, ground classes from the IGME5000 1:5M geological map, "
               "conductivity ranges per class from literature, smooth Earth, "
               "DeMinco height-gain formula, which gives an effect up to about 10 % larger than LFMF on poorly conducting "
               "ground and up to about 16 % (below 0.01 µs, about 3 m) on well-conducting ground at the station distances; "
               "radial weighting). Heights below 500 m are excluded (method not reliable there). "
               "Since 27 Dec 2026 the ground classes come from geology (IGME5000) instead of the earlier altitude rule; "
               "the learning series restarted then. Data source: IGME5000 © BGR, Hannover, 2005. "
               "The geological map itself is not redistributed here.")
