"""TP 3 (EANA4) : diagramme de Bode théorique de l'amplificateur source commune
et du cascode, avec les points à -3 dB mesurés par Armand (CR de TP 3).
Régénérer : python tp03-bode-source-commune.py  ->  tp03-bode-source-commune.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})

gm, RD, RS, CS, RG = 0.1, 470.0, 100.0, 1e-3, 1e3
Cgs, Cgd, Cds = 750e-12, 150e-12, 250e-12          # datasheet IRLIB4343 à VDS = 5 V (préparation)
A = -gm * RD
f = np.logspace(0, 7, 2000)
w = 2 * np.pi * f
bf = (1 + 1j * w * RS * CS) / (1 + gm * RS + 1j * w * RS * CS)   # dégénérescence de source par RS // CS

def hf(Ce, Cs):
    return 1 / ((1 + 1j * w * RG * Ce) * (1 + 1j * w * RD * Cs))

sc = A * bf * hf(Cgs + Cgd * (1 - A), Cds + Cgd * (1 - 1 / A))
cas = A * bf * hf(Cgs + 2 * Cgd, Cds + Cgd)        # cascode : gain de M1 ≈ -1, Miller réduit à 2 Cgd

fig, ax = plt.subplots(figsize=(7.2, 3.8))
ax.semilogx(f, 20 * np.log10(abs(sc)), color="#2F54C8", lw=1.8, label="Source commune (théorie)")
ax.semilogx(f, 20 * np.log10(abs(cas)), color="#C2410C", lw=1.8, label="Cascode (théorie)")
# mesures (CR d'Armand) : |Av| et fréquences à -3 dB
for g, fb, fh, c, lab in [(49, 14, 11.2e3, "#2F54C8", "Source commune (mesure)"),
                          (53.5, 14, 165e3, "#C2410C", "Cascode (mesure)")]:
    gdb = 20 * np.log10(g)
    ax.plot([fb, fh], [gdb - 3, gdb - 3], "o", mfc="white", mec=c, mew=1.6, label=lab)
    ax.hlines(gdb, fb, fh, colors=c, linestyles=":", lw=1)
ax.set_xlabel("Fréquence (Hz)")
ax.set_ylabel("Gain (dB)")
ax.set_ylim(0, 40)
ax.set_xlim(1, 1e7)
ax.grid(True, which="both", color="#E4E4E7", lw=0.6)
ax.legend(loc="lower center", fontsize=8.5, ncol=2, frameon=False)
fig.tight_layout()
fig.savefig("tp03-bode-source-commune.svg")
print("ok")
