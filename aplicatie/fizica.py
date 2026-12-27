"""fizica.py - factorul de inaltime DeMinco (NTIA 86-203, ec. 8), fara GRWAVE.

Ce face : calculeaza schimbarea intarzierii (us) a undei de sol la 100 kHz
          cand antena urca de la 1,5 m la h, pentru solul de SUB antena.
Citeste : nimic.  Scrie: nimic.
Apelat de: app.py
Formula : G(Z) = 1 + i*K*Z*Delta, Delta = sqrt(eta-1)/eta,
          eta = eps - i*sigma/(omega*eps0)  (DeMinco 1986, sect. 2.2.2).
Verificare: fata de LFMF (seria de reziduuri) diferente 1-10 % (pasul 11).
"""
import cmath
import math

C = 299792458.0
EPS0 = 8.854187817e-12


def dtau_deminco_us(sigma_s_m, eps, h_m, f_hz=1e5, h_ref_m=1.5):
    """Schimbarea intarzierii (us) intre h_ref_m si h_m; negativ = semnal mai devreme."""
    w = 2 * math.pi * f_hz
    k = w / C
    eta = complex(eps, -sigma_s_m / (w * EPS0))
    delta = cmath.sqrt(eta - 1) / eta
    g = (1 + 1j * k * h_m * delta) / (1 + 1j * k * h_ref_m * delta)
    return -cmath.phase(g) / w * 1e6
