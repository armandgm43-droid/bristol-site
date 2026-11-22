"""EANA1 ch. 1 — Équivalences du schéma aux variations, d'après les notes externes [notes-2023, p. 1], redessinée.
Ligne 1-2 : condensateur et inductance en régime impulsionnel (RI) et en régime permanent (RP).
Ligne 3 : sources invariantes (tension -> court-circuit, courant -> circuit ouvert) ; source commutée -> son saut.
Régénérer : python3 01-equivalences-variations.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
K = dict(color="k", lw=1.4)

def fil(ax, x, y, l=1.2):
    ax.plot([x, x + l], [y, y], **K); ax.plot([x + 0.15, x + l - 0.15], [y, y], "o", mfc="white", mec="k", ms=4)

def ouvert(ax, x, y, l=1.2):
    ax.plot([x, x + 0.35], [y, y], **K); ax.plot([x + 0.35, x + 0.8], [y, y + 0.25], **K)
    ax.plot([x + 0.85, x + l], [y, y], **K)
    ax.plot([x + 0.35, x + 0.85], [y, y], "o", mfc="white", mec="k", ms=4)

def capa(ax, x, y):
    ax.plot([x, x + 0.5], [y, y], **K); ax.plot([x + 0.5] * 2, [y - 0.2, y + 0.2], **K)
    ax.plot([x + 0.7] * 2, [y - 0.2, y + 0.2], **K); ax.plot([x + 0.7, x + 1.2], [y, y], **K)

def self_(ax, x, y):
    import numpy as np
    ax.plot([x, x + 0.25], [y, y], **K)
    for i in range(4):
        th = np.linspace(np.pi, 0, 30); ax.plot(x + 0.25 + 0.0875 + i * 0.175 + 0.0875 * np.cos(th), y + 0.12 * np.sin(th), **K)
    ax.plot([x + 0.95, x + 1.2], [y, y], **K)

fig, ax = plt.subplots(figsize=(8.6, 4.4))
ax.set_xlim(0, 11); ax.set_ylim(-0.6, 5.2); ax.axis("off"); ax.set_aspect("equal")
ax.text(3.0, 4.9, "Régime impulsionnel ($t=0^+$)", ha="center", weight="bold")
ax.text(8.2, 4.9, "Régime permanent (repos, $t\\to\\infty$)", ha="center", weight="bold")
for y, comp, nom, ri, rp in ((4.0, capa, "$C$", fil, ouvert), (3.0, self_, "$L$", ouvert, fil)):
    comp(ax, 1.0, y); ax.text(0.7, y, nom, ha="right", va="center")
    ax.text(2.75, y, "$\\Leftrightarrow$", ha="center", va="center"); ri(ax, 3.4, y)
    comp(ax, 6.2, y); ax.text(7.75, y, "$\\Leftrightarrow$", ha="center", va="center"); rp(ax, 8.3, y)
ax.text(5.5, 2.2, "Sources (dans les deux cas)", ha="center", weight="bold")
# source de tension U
x0, y0 = 1.2, 0.7
ax.plot([x0, x0], [y0 - 0.7, y0 - 0.1], **K); ax.plot([x0, x0], [y0 + 0.1, y0 + 0.7], **K)
ax.plot([x0 - 0.3, x0 + 0.3], [y0 + 0.1, y0 + 0.1], **K); ax.plot([x0 - 0.15, x0 + 0.15], [y0 - 0.1, y0 - 0.1], **K)
ax.annotate("", xy=(x0 - 0.55, y0 + 0.6), xytext=(x0 - 0.55, y0 - 0.6), arrowprops=dict(arrowstyle="->"))
ax.text(x0 - 0.7, y0, "$U$", ha="right", va="center")
ax.text(2.1, y0, "$\\Leftrightarrow$", va="center")
ax.plot([2.9, 2.9], [y0 - 0.7, y0 + 0.7], **K); ax.plot([2.9, 2.9], [y0 - 0.3, y0 + 0.3], "o", mfc="white", mec="k", ms=4)
ax.annotate("", xy=(3.2, y0 + 0.6), xytext=(3.2, y0 - 0.6), arrowprops=dict(arrowstyle="->"))
ax.text(3.35, y0, "$\\delta U = U(0^+)-U(0^-)$\n($\\delta U = 0$ : court-circuit)", va="center", fontsize=9)
# source de courant I
x1 = 6.6
circ = plt.Circle((x1, y0), 0.3, fill=False, ec="k", lw=1.4); ax.add_patch(circ)
ax.plot([x1 - 0.3, x1 + 0.3], [y0, y0], **K)
ax.plot([x1, x1], [y0 + 0.3, y0 + 0.7], **K); ax.plot([x1, x1], [y0 - 0.3, y0 - 0.7], **K)
ax.annotate("", xy=(x1 + 0.15, y0 + 0.4), xytext=(x1 + 0.15, y0 + 0.75), arrowprops=dict(arrowstyle="->"))
ax.text(x1 + 0.25, y0 + 0.6, "$I$", va="center")
ax.text(7.25, y0, "$\\Leftrightarrow$", va="center")
xs = 8.1
ax.plot([xs, xs], [y0 + 0.3, y0 + 0.7], **K); ax.plot([xs, xs + 0.25], [y0 + 0.3, y0 - 0.1], **K)
ax.plot([xs, xs], [y0 - 0.3, y0 - 0.7], **K)
ax.plot([xs, xs], [y0 + 0.3, y0 - 0.3], "o", mfc="white", mec="k", ms=4)
ax.text(xs + 0.4, y0, "$\\delta I = I(0^+)-I(0^-)$\n($\\delta I = 0$ : circuit ouvert)", va="center", fontsize=9)
fig.tight_layout()
fig.savefig("01-equivalences-variations.svg")
