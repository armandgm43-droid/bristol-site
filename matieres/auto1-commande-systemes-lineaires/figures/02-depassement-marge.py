"""AUTO1 ch. 2 — Premier dépassement D1 en fonction de la marge de phase, pour une boucle ouverte
canonique beta(p) = wn² / (p (p + 2 z wn)) (boucle fermée du 2e ordre de facteur d'amortissement z).
Complément (formules classiques), comparé au tableau d'ordres de grandeur du support [cours-v03, p. 28].
Régénérer : python 02-depassement-marge.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
z = np.linspace(0.05, 0.95, 500)
Mphi = np.degrees(np.arctan(2 * z / np.sqrt(np.sqrt(1 + 4 * z**4) - 2 * z**2)))
D1 = 100 * np.exp(-np.pi * z / np.sqrt(1 - z**2))
for M in (45, 60):
    k = np.argmin(abs(Mphi - M)); print(f"M_phi = {M}° : z = {z[k]:.3f}, D1 = {D1[k]:.1f} %")
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.plot(Mphi, D1, color=GRIS, lw=1.6, ls="--", label="2e ordre canonique (complément)")
ax.plot([45, 60], [25, 10], "o", color=ROUGE, ms=7, label="tableau du support (p. 28)")
for M, D in ((45, 25), (60, 10)):
    ax.annotate(f"{M}° ; {D} %", (M, D), (M + 3, D + 6), fontsize=8.5, color=ROUGE)
ax.set_xlabel(r"marge de phase $M_\varphi$ (°)"); ax.set_ylabel(r"1er dépassement $D_1$ (%)")
ax.set_xlim(10, 80); ax.set_ylim(0, 80); ax.grid(True, lw=0.3, alpha=0.5)
ax.spines[["top", "right"]].set_visible(False); ax.legend(fontsize=8.5)
fig.tight_layout(); fig.savefig("02-depassement-marge.svg")
