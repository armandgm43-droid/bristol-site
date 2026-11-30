"""EANA2 TP bruit — Racine de la DSP de bruit en sortie des trois amplificateurs inverseurs du TP (Complément).
Modèle de l'OPA227 tiré de l'annexe 1 de l'énoncé [tp-bruit, p. 12-13] :
  e_n = 3 nV/√Hz (blanc), coin 1/f ≈ 3 Hz ; i_n = 0,4 pA/√Hz (blanc), coin 1/f ≈ 300 Hz ;
  A_OL = 160 dB, GBW = 8 MHz (un pôle).
Montages : III (R1 = 1 kΩ, R2 = 100 kΩ, R3 = 0) ; IV filtre 1 (C2 = 1,59 nF en parallèle sur R2, R3 = 1 kΩ) ;
IV filtre 2 (pas de C2, R3 = 1 kΩ, R4 = 10 kΩ et C = 15,9 nF en sortie). T = 300 K, analyse de 1 Hz à 1 MHz."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, GRIS, ORANGE = "#2B4C9B", "#7E889B", "#C2410C"

k, T = 1.380649e-23, 300.0
FKT = 4 * k * T
f = np.logspace(0, 6, 4001)
w = 2 * np.pi * f
en2 = (3e-9) ** 2 * (1 + 3.0 / f)
in2 = (0.4e-12) ** 2 * (1 + 300.0 / f)
A = 10 ** 8 / (1 + 1j * f / (8e6 / 10 ** 8))


def sortie(R1, R2, R3, C2=0.0, R4=None, C4=None):
    Zf = 1 / (1 / R2 + 1j * w * C2)
    corr = 1 / (1 + 1 / (A * R1 / (R1 + Zf)))
    NG = (1 + Zf / R1) * corr
    H = 1 / (1 + 1j * w * R4 * C4) if R4 else 1.0
    d = (en2 + FKT * R3 + in2 * R3 ** 2) * abs(NG * H) ** 2
    d += FKT * R1 * abs(Zf / R1 * corr * H) ** 2
    d += (FKT / R2 + in2) * abs(Zf * corr * H) ** 2
    if R4:
        d += FKT * R4 * abs(H) ** 2
    return d


C2 = 1 / (2 * np.pi * 100e3 * 1e3)
C4 = 1 / (2 * np.pi * 10e3 * 1e3)
cas = [
    (sortie(1e3, 100e3, 0), BLEU, "-", "III : inverseur, gain 100 (≈ 176 µV eff.)"),
    (sortie(1e3, 100e3, 1e3, C2=C2), ORANGE, "-", "IV filtre 1 : C2 sur R2 (≈ 26,5 µV eff.)"),
    (sortie(1e3, 100e3, 1e3, R4=10e3, C4=C4), GRIS, "--", "IV filtre 2 : R4-C en sortie (≈ 26,0 µV eff.)"),
]
fig, ax = plt.subplots(figsize=(8, 4.4))
for d, c, ls, nom in cas:
    ax.loglog(f, np.sqrt(d) * 1e9, color=c, ls=ls, lw=1.7, label=nom)
plancher = np.sqrt(9e-18 + FKT * 1e3) * 1e9
ax.axhline(plancher, color="black", lw=0.6, ls=":")
ax.text(1.3, plancher * 1.2, "plancher du filtre 1 : √(e_n² + 4kTR3) ≈ 5,1 nV/√Hz", fontsize=8.5)
ax.set_xlabel("fréquence (Hz)")
ax.set_ylabel("racine de DSP en sortie (nV/√Hz)")
ax.set_xlim(1, 1e6)
ax.set_ylim(0.3, 2000)
ax.grid(alpha=0.3, which="both")
ax.legend(fontsize=9, loc="lower left")
fig.tight_layout()
fig.savefig("tp01-dsp-sortie.svg")
