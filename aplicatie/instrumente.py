"""instrumente.py - simulated measuring instruments for the altitude effect (oscilloscope, time interval counter, phase meter).

Ce face : draws the standard Loran-C/eLoran pulse received on the ground (1.5 m) and on the drone (height h),
          shifted by the DeMinco height-gain delay and scaled by its amplitude ratio; shows the readings
          an operator would take: zero crossing at 30 us, time difference, phase difference, amplitude ratio.
Citeste : fizica.py (DeMinco formula).  Scrie: nothing.
Apelat de: app.py (tab "Instruments (simulated)").
Puls    : i(t) = (t/65)^2 * exp(2 - 2t/65) * sin(0.2*pi*t), t in microseconds (standard Loran-C pulse shape,
          envelope peak at 65 us, tracking point = zero crossing at 30 us). Normalised to peak 1.
Nota    : everything here is COMPUTED from the model, not measured; the absolute arrival time is arbitrary
          (the ground pulse starts at t = 0); only the difference drone - ground is physical.
"""
import cmath
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from fizica import C, EPS0

C_M_US = 299.792458
F_HZ = 1e5
FUNDAL = "#0b1a0f"      # dark phosphor screen
GRILA = "#2f5a3a"
URMA_SOL = "#f2d22e"    # channel 1 (ground)
URMA_DRONA = "#3ad6f0"  # channel 2 (drone)


def factor_inaltime(sigma_s_m, eps, h_m, h_ref_m=1.5, f_hz=F_HZ):
    """Complex ratio G(h)/G(h_ref) of the DeMinco height-gain factor (same formula as fizica.py)."""
    w = 2 * math.pi * f_hz
    k = w / C
    eta = complex(eps, -sigma_s_m / (w * EPS0))
    delta = cmath.sqrt(eta - 1) / eta
    return (1 + 1j * k * h_m * delta) / (1 + 1j * k * h_ref_m * delta)


def puls(t_us):
    """Standard Loran-C pulse, peak envelope 1 at 65 us; zero before t = 0."""
    t = np.asarray(t_us, dtype=float)
    env = np.where(t > 0, (t / 65.0) ** 2 * np.exp(2 - 2 * t / 65.0), 0.0)
    return env * np.sin(0.2 * np.pi * t)


def citiri(sigma_ms, eps, h_m):
    g = factor_inaltime(sigma_ms * 1e-3, eps, h_m)
    dt_us = -cmath.phase(g) / (2 * math.pi * F_HZ) * 1e6
    return {"dt_us": dt_us, "dt_ns": dt_us * 1e3, "dist_m": dt_us * C_M_US,
            "dphi_grd": math.degrees(-cmath.phase(g)), "raport_amp": abs(g), "raport_db": 20 * math.log10(abs(g))}


def _ecran(fig, titlu, x_titlu, y_titlu, x_div):
    fig.update_layout(title=dict(text=titlu, font=dict(size=14)), paper_bgcolor="white", plot_bgcolor=FUNDAL,
                      height=380, margin=dict(l=60, r=20, t=50, b=50), legend=dict(orientation="h", y=-0.22),
                      font=dict(size=12))
    fig.update_xaxes(title=x_titlu, dtick=x_div, gridcolor=GRILA, zeroline=False, showline=True, linecolor="#888")
    fig.update_yaxes(title=y_titlu, dtick=0.25, range=[-1.25, 1.25], gridcolor=GRILA, zeroline=True,
                     zerolinecolor="#5d8a68", showline=True, linecolor="#888")
    fig.add_annotation(text="SIMULATED – model output, not a measurement", xref="paper", yref="paper", x=0.99, y=0.98,
                       showarrow=False, font=dict(color="#ff8c66", size=11), xanchor="right")
    return fig


def osciloscop(r, zgomot_db, interval_us, centru_us):
    t = np.linspace(centru_us - interval_us / 2, centru_us + interval_us / 2, 4000)
    y_sol = puls(t)
    y_dr = r["raport_amp"] * puls(t - r["dt_us"])
    if zgomot_db is not None:
        rng = np.random.default_rng(12345)
        s = 10 ** (-zgomot_db / 20) / math.sqrt(2)
        y_sol = y_sol + rng.normal(0, s, t.size)
        y_dr = y_dr + rng.normal(0, s, t.size)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=y_sol, name="CH1 – receiver on the ground (1.5 m)", line=dict(color=URMA_SOL, width=2)))
    fig.add_trace(go.Scatter(x=t, y=y_dr, name="CH2 – receiver on the drone", line=dict(color=URMA_DRONA, width=2)))
    if centru_us - interval_us / 2 <= 30 <= centru_us + interval_us / 2:
        fig.add_vline(x=30, line=dict(color=URMA_SOL, dash="dot", width=1))
        fig.add_vline(x=30 + r["dt_us"], line=dict(color=URMA_DRONA, dash="dot", width=1))
    div = interval_us / 10
    titlu = f"Oscilloscope – {div:g} µs/div, 0.25/div (normalised amplitude)"
    return _ecran(fig, titlu, "time from the start of the ground pulse (µs)", "amplitude", div)


def fazmetru(r):
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=[0, 1], theta=[0, 0], mode="lines+markers", name="ground (reference, 0°)",
                                  line=dict(color=URMA_SOL, width=4), marker=dict(size=[0, 10])))
    fig.add_trace(go.Scatterpolar(r=[0, r["raport_amp"]], theta=[0, r["dphi_grd"]], mode="lines+markers",
                                  name=f"drone ({r['dphi_grd']:+.2f}°)", line=dict(color=URMA_DRONA, width=4),
                                  marker=dict(size=[0, 10])))
    lim = max(5.0, abs(r["dphi_grd"]) * 1.6)
    fig.update_layout(title=dict(text="Phase meter at 100 kHz (1 µs = 36°)", font=dict(size=14)), height=380,
                      margin=dict(l=30, r=30, t=50, b=40), legend=dict(orientation="h", y=-0.12),
                      polar=dict(bgcolor=FUNDAL, sector=[-lim, lim], radialaxis=dict(range=[0, 1.3], gridcolor=GRILA),
                                 angularaxis=dict(gridcolor=GRILA, direction="counterclockwise", rotation=0)))
    fig.add_annotation(text="SIMULATED", xref="paper", yref="paper", x=0.99, y=1.0, showarrow=False,
                       font=dict(color="#ff8c66", size=11), xanchor="right")
    return fig


def numarator(r):
    semn = "earlier" if r["dt_ns"] < 0 else "later"
    st.markdown(
        f"""<div style="background:{FUNDAL};border:3px solid #444;border-radius:8px;padding:14px 18px;font-family:'Courier New',monospace;color:#7CFC8A">
<div style="font-size:12px;color:#9fc7a8">TIME INTERVAL COUNTER · CH2 − CH1 · zero crossing 30 µs · <span style="color:#ff8c66">SIMULATED</span></div>
<div style="font-size:40px;letter-spacing:2px">{r['dt_ns']:+9.1f} ns</div>
<div style="font-size:16px">≈ {r['dist_m']:+8.1f} m in range &nbsp;·&nbsp; Δφ {r['dphi_grd']:+6.2f}° &nbsp;·&nbsp; amplitude ×{r['raport_amp']:.3f} ({r['raport_db']:+.2f} dB)</div>
<div style="font-size:12px;color:#9fc7a8">The drone receives the pulse {abs(r['dt_ns']):.1f} ns {semn} than the receiver on the ground.</div>
</div>""", unsafe_allow_html=True)


def afiseaza():
    st.subheader("Measuring instruments (simulated)")
    st.markdown("How the altitude effect would be **read** on real instruments: an oscilloscope with two channels "
                "(receiver on the ground and receiver on the drone), a time interval counter at the standard tracking point "
                "(the zero crossing 30 µs after the pulse start) and a phase meter. All readings are computed with the "
                "DeMinco height-gain formula for the ground under the antenna; they are not measurements.")
    c1, c2, c3, c4 = st.columns(4)
    sigma = c1.select_slider("Ground conductivity (mS/m)", [0.1, 0.3, 1.0, 3.0, 10.0], value=0.3, key="ins_sig")
    eps = c2.select_slider("Relative permittivity", [5, 10, 15, 22, 30], value=15, key="ins_eps")
    h = c3.select_slider("Drone height above ground (m)", [10, 30, 60, 120, 250, 500, 750, 1000], value=120, key="ins_h")
    baza = c4.selectbox("Time base", ["Whole pulse (10 µs/div)", "Around 30 µs (1 µs/div)", "Zoom on 30 µs (0.1 µs/div)"],
                        index=2, key="ins_baza")
    zg = st.toggle("Add receiver noise (SNR 20 dB, fixed seed)", value=False, key="ins_zg")
    r = citiri(sigma, eps, h)
    interval, centru = {"Whole pulse (10 µs/div)": (100, 50), "Around 30 µs (1 µs/div)": (10, 30),
                        "Zoom on 30 µs (0.1 µs/div)": (1, 30 + r["dt_us"] / 2)}[baza]
    numarator(r)
    a, b = st.columns([3, 2])
    a.plotly_chart(osciloscop(r, 20 if zg else None, interval, centru), width="stretch", key="ins_osc")
    b.plotly_chart(fazmetru(r), width="stretch", key="ins_faz")
    st.caption("Pulse shape: standard Loran-C pulse (envelope t² · e^(−2t/65 µs), carrier 100 kHz), as used by eLoran; "
               "single pulse, phase code and pulse group not shown. The dotted lines mark the 30 µs zero crossing of each channel. "
               "Absolute arrival time is arbitrary (ground pulse starts at 0); only the drone − ground difference comes from the model. "
               "A real measurement would need two synchronised receivers (common GPS-disciplined clock) and averaging over many pulses.")
