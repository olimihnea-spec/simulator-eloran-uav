"""sezon_dif.py - tabelele „Season” si „Differential eLoran” din fila 3D view.

Ce face : afiseaza rezultatele pasilor 19 (iarna/vara) si 20 (eLoran diferential) in engleza.
Citeste : incarca.sezon(), incarca.diferential().
Scrie   : nimic.
Apelat de: app.py (fila 3D view).
"""
import pandas as pd
import streamlit as st

import incarca

SC = {"vara (referinta)": "summer (reference)", "vara uscata (3 m, sigma/3)": "dry summer (top 3 m, σ/3)",
      "iarna: zapada 1 m": "winter: 1 m snow", "iarna: sol inghetat 1 m": "winter: 1 m frozen soil",
      "iarna: zapada 1 m + inghet 1 m": "winter: 1 m snow + 1 m frozen soil",
      "iarna extrema: zapada 2 m + inghet 2 m (sigma/100)": "extreme winter: 2 m snow + 2 m frozen (σ/100)",
      "iarna doar pe munte (cristalin): zapada 1 m + inghet 1 m": "winter on crystalline rock only",
      "permafrost 15 m pe cristalin + zapada 1 m (limita superioara)": "15 m permafrost on all crystalline rock (upper bound)"}


def afiseaza():
    with st.expander("Season: does winter change the error? (step 19)"):
        rows = []
        for r in incarca.sezon()["rezultate"]:
            row = {"Scenario": SC.get(r["scenariu"], r["scenariu"])}
            for h in ("750", "1000"):
                row[f"Papusa {h} m (m)"] = r["h"][h]["Papusa"]["eroare_m"]
                row[f"Car point {h} m (m)"] = r["h"][h]["masina"]["eroare_m"]
            rows.append(row)
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
        st.caption("Layered ground (snow / frozen soil / rock), surface impedance by two independent methods "
                   "(transmission line and numerical Riccati integration, agreement better than 1e-12). At 100 kHz the "
                   "field penetrates about 230 m into crystalline rock and about 30 m into sediments, so 1–2 m of snow "
                   "or frozen soil changes the error by less than 1 %. Snow and frozen-soil parameters are typical "
                   "values, not yet tied to published measurements; spring thaw is not modelled.")
    with st.expander("Differential eLoran: can a reference station remove the height error? (step 20)"):
        d = incarca.diferential()["rezultate"]
        rows = []
        for k, r in d.items():
            n, h = k.rsplit("_", 1)
            row = {"Drone": ("Papusa" if n == "Papusa" else "Car point") + f", {h} m",
                   "No correction (m)": r["fara_corectie_m"], "Ground reference (m)": r["A_referinta_sol_masina_m"]}
            for km in ("1", "5", "10", "20"):
                b = r["B_referinta_aceeasi_h_m"][km]
                row[f"Reference at same height, {km} km (mean / max, m)"] = f"{b['mediu']} / {b['maxim']}"
            rows.append(row)
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
        st.caption("A reference on the ground does not see the height effect, so it cannot correct it (identical by "
                   "construction). A reference at the same height corrects it only nearby: the residual grows with "
                   "distance and, 10–20 km away, can exceed the uncorrected error (different ground under the two "
                   "receivers). Mean / max over 4 directions. Only the height effect is modelled; ground ASF and its "
                   "time variation, which differential eLoran is designed to correct, are not.")
