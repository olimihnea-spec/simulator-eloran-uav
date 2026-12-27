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


def subteran():
    with st.expander("Underground: could eLoran be received in tunnels or mines? (literature check, 27 Dec 2026)"):
        st.dataframe(pd.DataFrame([
            ("Crystalline rock (0.1 mS/m)", 228, 64.5, -3.8, -0.70),
            ("Sediment (3 mS/m)", 29, 3.4, -29.5, -0.11),
            ("Graphitic schist, 100 Ω·m", 16, 0.19, -54.4, -0.058),
            ("Graphitic schist, 10 Ω·m", 5, "≈0", -172.5, -0.018),
            ("Very graphite-rich schist, ~30 S/m", 0.3, "≈0", "<-1000", -0.001)],
            columns=["Rock", "1/e depth at 100 kHz (m)", "Field left at 100 m (%)", "Loss at 100 m (dB)",
                     "Height effect at 1000 m (µs)"]).astype(str), hide_index=True, width="stretch")
        st.markdown("""
- **Physics.** At 100 kHz the field decays with depth more slowly in poorly conducting rock (1/e depth about 230 m in
  crystalline rock) and very fast in conducting rock. The values above are for a plane wave in uniform rock (two methods:
  exact formula and, for conducting rock, the classical skin-depth formula 503·√(ρ/f), which agree; for crystalline rock
  the classical formula does not apply because displacement currents are not negligible). Tunnel geometry, antenna type
  (H-field loop) and underground noise are not modelled.
- **Published evidence (sources checked 27 Dec 2026):**
  - Rusu (2017), *Possible applications of eLoran system for positioning and timing synchronization in underground
    mining*, SGEM 2017 Proceedings, vol. 17, book 2.2, doi:10.5593/sgem2017/22/s09.057 (bibliographic data confirmed;
    full text not yet read, so its measurements are not quoted here);
  - Zank & Buchanan, patent application US 2009/0146864 A1 (BAE Systems; status: abandoned): a handheld Loran-C receiver
    with a two-axis H-field loop antenna, carried 50 to 150 ft (15–45 m) below the surface, still heard the Loran signal;
    in a cavern 50 ft (15 m) deep it obtained fixes with a standard deviation of about 11.9 ft (latitude) and 39.8 ft
    (longitude). These are the inventors' own results, not independently reviewed;
  - NIOSH (CDC) tutorial on mine communication: waves propagate directly through the earth only at very low frequencies
    (below about 10 kHz); at 100–1,000 kHz they couple to and travel along metallic conductors (cables, rails, pipes).
    In a real mine, a 100 kHz signal may therefore arrive partly along such conductors rather than through the rock.
- **Graphite.** The Parâng area contains graphite: the Baia de Fier deposit, on the southern side of the massif, which the
  Romanian government decided in 2026 to reopen (press reports). Graphitic schists conduct far better than ordinary
  crystalline rock: about 10–100 Ω·m in a textbook table based on Telford et al. (1990) (to be checked in the original),
  and about 30 S/m in one very graphite-rich black-schist core (Abdulsamad, Revil et al. 2019, *Complex conductivity
  of graphitic schists and sandstones*, JGR Solid Earth 124(8), 8223–8249, doi:10.1029/2019JB017628; measured at
  10 mHz–45 kHz, so the value at 100 kHz is an extrapolation). Two consequences: (1) inside graphitic rock the signal would be lost
  within metres to tens of metres; (2) above it, the height effect would be locally much smaller. The 1:5M geological map
  (IGME5000) used here does not resolve such lenses, so the ground classes near graphite bodies are uncertain.
- **Status:** plausible in poorly conducting rock and at moderate depth; not shown for graphitic rock. No measurement
  was made by this project.
""")
