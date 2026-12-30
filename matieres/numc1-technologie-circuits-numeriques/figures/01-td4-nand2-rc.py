"""NUMC1, ch. 1, TD 4 : schéma RC équivalent de la NAND2 (modèle d'Elmore), X NAND2 en charge.
Figure reconstruite par Claude. Régénère le .svg voisin."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "svg.fonttype": "none"})
GRIS = "#7E889B"
RES, CAP = "#DCEBE6", "#F6E0D8"


def boite(ax, x, y, titre, sous, couleur, w=1.2):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - 0.25), w, 0.5, boxstyle="round,pad=0.02",
                                fc=couleur, ec="#333333", lw=0.8))
    if sous:
        ax.text(x, y + 0.08, titre, ha="center", va="center", fontweight="bold")
        ax.text(x, y - 0.12, sous, ha="center", va="center", fontsize=9)
    else:
        ax.text(x, y, titre, ha="center", va="center", fontweight="bold")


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
boite(ax, 2.4, 3.7, "R", "PMOS A : 2R/2", RES)
boite(ax, 4.6, 3.7, "R", "PMOS B : 2R/2", RES)
fil(ax, [2.4, 5.9], [3.1, 3.1], 1.6)
ax.text(2.25, 3.1, "S", ha="right", va="center", fontweight="bold")
fil(ax, [5.9, 5.9], [3.1, 2.85])
boite(ax, 5.9, 2.6, "(6 + 4X)C", "vers gnd", CAP)
fil(ax, [3.5, 3.5], [3.1, 2.85])
boite(ax, 3.5, 2.6, "R/2", "NMOS A", RES)
fil(ax, [3.5, 3.5], [2.35, 1.85])
fil(ax, [3.5, 4.2], [2.1, 2.1])
boite(ax, 4.6, 2.1, "4C", None, CAP, w=0.8)
ax.text(3.35, 2.1, "x", ha="right", va="center", fontweight="bold")
boite(ax, 3.5, 1.6, "R/2", "NMOS B", RES)
fil(ax, [3.5, 3.5], [1.35, 1.0])
fil(ax, [3.1, 3.9], [1.0, 1.0], 1.6)
ax.text(3.5, 0.8, "gnd", ha="center", va="center", fontweight="bold")

ax.text(0.15, 0.45, "PMOS de largeur k : 2R/k ; NMOS : R/k. Capacités : nœud S (6C + 4C par NAND2 en charge), nœud x (4C).",
        fontsize=9, color=GRIS)
ax.text(0.15, 0.22, "Elmore : t = Σ (résistance entre le nœud et le rail) × (capacité du nœud), sur les nœuds qui commutent.",
        fontsize=9, color=GRIS)

out = os.path.splitext(os.path.abspath(__file__))[0] + ".svg"
fig.savefig(out, format="svg", bbox_inches="tight", metadata={"Date": None})
