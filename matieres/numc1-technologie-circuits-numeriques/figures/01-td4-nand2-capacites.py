"""NUMC1, ch. 1, TD 4 : NAND2 CMOS (k = 2) et capacités du modèle d'Elmore.
Figure reconstruite par Claude (pas de figure dans l'énoncé). Régénère le .svg voisin."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "svg.fonttype": "none"})
GRIS = "#7E889B"
PMOS, NMOS = "#DCEBE6", "#E4E2F6"


def boite(ax, x, y, titre, sous, couleur):
    ax.add_patch(FancyBboxPatch((x - 0.6, y - 0.25), 1.2, 0.5, boxstyle="round,pad=0.02",
                                fc=couleur, ec="#333333", lw=0.8))
    ax.text(x, y + 0.08, titre, ha="center", va="center", fontweight="bold")
    ax.text(x, y - 0.12, sous, ha="center", va="center", fontsize=9)


def fil(ax, xs, ys, lw=1.0):
    ax.plot(xs, ys, color="#333333", lw=lw, solid_capstyle="round")


fig, ax = plt.subplots(figsize=(7.2, 4.6))
ax.set_xlim(0, 7.2)
ax.set_ylim(0, 4.6)
ax.axis("off")

fil(ax, [1.8, 5.2], [4.3, 4.3], 1.6)
ax.text(1.65, 4.3, "$V_{DD}$", ha="right", va="center", fontweight="bold")
for x in (2.4, 4.6):
    fil(ax, [x, x], [4.3, 3.95])
    fil(ax, [x, x], [3.45, 3.1])
boite(ax, 2.4, 3.7, "PMOS A", "k = 2", PMOS)
boite(ax, 4.6, 3.7, "PMOS B", "k = 2", PMOS)
fil(ax, [2.4, 5.5], [3.1, 3.1], 1.6)
ax.plot([3.5], [3.1], "o", color="#333333", ms=4)
ax.text(5.65, 3.1, "S", va="center", fontweight="bold")
fil(ax, [3.5, 3.5], [3.1, 2.85])
boite(ax, 3.5, 2.6, "NMOS A", "k = 2", NMOS)
fil(ax, [3.5, 3.5], [2.35, 1.85])
ax.plot([3.5], [2.1], "o", color="#333333", ms=4)
ax.text(3.35, 2.1, "x", ha="right", va="center", fontweight="bold")
boite(ax, 3.5, 1.6, "NMOS B", "k = 2", NMOS)
fil(ax, [3.5, 3.5], [1.35, 1.0])
fil(ax, [3.1, 3.9], [1.0, 1.0], 1.6)
ax.text(3.5, 0.8, "gnd", ha="center", va="center", fontweight="bold")

ax.text(4.4, 2.75, "Nœud S : 6C", fontweight="bold", va="center")
ax.text(4.4, 2.52, "drains des PMOS A et B (2C + 2C)", fontsize=9, va="center")
ax.text(4.4, 2.32, "+ drain du NMOS A (2C)", fontsize=9, va="center")
ax.text(4.4, 2.0, "Nœud x : 4C", fontweight="bold", va="center")
ax.text(4.4, 1.78, "source du NMOS A + drain du NMOS B", fontsize=9, va="center")
ax.text(0.15, 2.65, "Entrée A ou B : 4C", fontsize=9, va="center")
ax.text(0.15, 2.45, "(grille PMOS + grille NMOS)", fontsize=9, va="center")
ax.text(0.15, 1.7, "Sources à $V_{DD}$ ou à gnd :", fontsize=9, va="center", color=GRIS)
ax.text(0.15, 1.5, "ne commutent pas, ignorées", fontsize=9, va="center", color=GRIS)
ax.text(0.15, 0.3, "Chaque transistor de largeur k porte kC sur sa grille, son drain et sa source.",
        fontsize=9, color=GRIS)

out = os.path.splitext(os.path.abspath(__file__))[0] + ".svg"
fig.savefig(out, format="svg", bbox_inches="tight", metadata={"Date": None})
