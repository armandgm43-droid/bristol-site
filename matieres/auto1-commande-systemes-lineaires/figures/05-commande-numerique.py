"""AUTO1 ch. 5 — Schéma de principe (haut) et schéma d'étude (bas) d'une commande numérique.
D'après le support [synthese-freq, p. 1, figures 1 et 2] et les notes externes [notes-2023-cours-ancien, p. 76-78],
redessinés ; notations harmonisées (e, s, T). Régénérer : python 05-commande-numerique.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, GRIS = "#2B4C9B", "#7E889B"
fig, ax = plt.subplots(figsize=(9.0, 5.4))
ax.set_xlim(0, 11); ax.set_ylim(0, 6.6); ax.axis("off")
def bloc(x, y, w, h, txt, sous=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc="white", ec=BLEU, lw=1.4))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=10.5)
    if sous: ax.text(x + w / 2, y + h + 0.08, sous, ha="center", va="bottom", fontsize=8.5, color="#444")
def som(x, y):
    ax.add_patch(Circle((x, y), 0.17, fc="white", ec="black", lw=1.1))
    ax.text(x - 0.3, y + 0.2, "+", fontsize=9); ax.text(x + 0.08, y - 0.42, "−", fontsize=10)
def fl(x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=1.1, color="black"))
def lab(x, y, t): ax.text(x, y + 0.1, t, ha="center", va="bottom", fontsize=9.5)
# --- schéma de principe ---
y = 5.0
ax.text(0.1, 6.35, "Schéma de principe", fontsize=10, weight="bold")
ax.add_patch(Rectangle((0.35, 3.55), 4.6, 2.55, fill=False, ls="--", ec=GRIS, lw=1))
ax.text(0.45, 5.85, "calculateur", fontsize=8.5, color="#5B6170")
som(1.3, y); fl(0.2, y, 1.13, y); lab(0.6, y, "$e[mT]$")
bloc(2.2, y - 0.35, 1.6, 0.7, "$C(z^{-1})$", "régulateur numérique"); fl(1.47, y, 2.2, y); lab(1.85, y, r"$\varepsilon[mT]$")
bloc(5.4, y - 0.35, 1.1, 0.7, "CNA\n$T$"); fl(3.8, y, 5.4, y); lab(4.55, y, "$u[mT]$")
bloc(7.5, y - 0.35, 1.3, 0.7, "$G(p)$", "procédé"); fl(6.5, y, 7.5, y); lab(7.0, y, "$u(t)$")
fl(8.8, y, 10.8, y); lab(10.2, y, "$s(t)$")
bloc(5.4, 3.65, 1.1, 0.7, "CAN\n$T$"); ax.plot([9.6, 9.6, 6.5], [y, 4.0, 4.0], color="black", lw=1.1)
ax.plot([5.4, 1.3], [4.0, 4.0], color="black", lw=1.1); fl(1.3, 4.0, 1.3, y - 0.17); lab(3.2, 4.0, "$s[mT]$")
# --- schéma d'étude ---
y = 2.0
ax.text(0.1, 3.35, "Schéma d'étude", fontsize=10, weight="bold")
som(1.0, y); fl(0.1, y, 0.83, y); lab(0.4, y, "$e(t)$")
ax.plot([1.17, 1.6], [y, y], color="black", lw=1.1); lab(1.4, y, r"$\varepsilon(t)$")
ax.plot([1.6, 2.1], [y, y + 0.28], color="black", lw=1.3); ax.text(1.85, y - 0.45, "$T$", ha="center", fontsize=9)
bloc(3.0, y - 0.35, 1.6, 0.7, "$C(z^{-1})$"); fl(2.15, y, 3.0, y); lab(2.55, y + 0.2, r"$\varepsilon[mT]$")
bloc(5.4, y - 0.35, 1.2, 0.7, "$B_0(p)$"); fl(4.6, y, 5.4, y); lab(5.0, y, "$u[mT]$")
bloc(7.5, y - 0.35, 1.3, 0.7, "$G(p)$"); fl(6.6, y, 7.5, y); lab(7.05, y, "$u(t)$")
fl(8.8, y, 10.8, y); lab(10.2, y, "$s(t)$")
ax.plot([9.6, 9.6, 1.0], [y, 0.9, 0.9], color="black", lw=1.1); fl(1.0, 0.9, 1.0, y - 0.17)
ax.annotate("", (8.85, 1.45), (5.35, 1.45), arrowprops=dict(arrowstyle="-", color=GRIS, ls="--"))
ax.text(7.1, 1.15, "$G_0(p) = B_0(p)\\,G(p)$ : procédé vu du calculateur", ha="center", fontsize=8.5, color="#5B6170")
fig.tight_layout(); fig.savefig("05-commande-numerique.svg")
