"""EANA2 ch. 4 — Loi normale du bruit : densité de probabilité centrée, écart-type U_eff.
D'après le support [bruit, p. 12], recalculée ; probabilités exactes (68,3 %, 95,4 %, 99,7 %)
conformes au bloc tranché av-probabilites-gaussienne (Complément)."""
import numpy as np
from math import erf, sqrt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, GRIS = "#2B4C9B", "#7E889B"
x = np.linspace(-4, 4, 1000)
p = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(x, p, color=BLEU, lw=1.8)
for k, a in [(3, 0.10), (2, 0.18), (1, 0.30)]:
    m = np.abs(x) <= k
    ax.fill_between(x[m], p[m], color=BLEU, alpha=a, lw=0)
    pr = erf(k / sqrt(2)) * 100
    y = 0.05 + 0.1 * (3 - k)
    ax.annotate("", xy=(-k, y), xytext=(k, y), arrowprops=dict(arrowstyle="<->", color=GRIS, lw=1))
    ax.text(0, y + 0.012, f"$\\pm {k}\\,U_{{eff}}$ : {pr:.1f} %".replace(".", ","), ha="center", fontsize=8,
            bbox=dict(fc="white", ec="none", pad=0.5))
ax.plot([0, 0], [0, 1 / np.sqrt(2 * np.pi)], color=GRIS, ls="--", lw=1)
ax.text(0.15, 0.405, r"maximum de la densité : $\approx 0{,}4/U_{eff}$", fontsize=8)
ax.set_xticks(range(-3, 4)); ax.set_xticklabels([f"${k}\\,U_{{eff}}$" if k not in (0,) else "0" for k in range(-3, 4)])
ax.set_xlabel("Valeur instantanée du bruit $V(t)$"); ax.set_ylabel(r"Densité de probabilité ($\times\, 1/U_{eff}$)")
ax.set_ylim(0, 0.45); ax.set_xlim(-4, 4)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("04-loi-normale.svg")
print([round(erf(k / sqrt(2)) * 100, 2) for k in (1, 2, 3)])
