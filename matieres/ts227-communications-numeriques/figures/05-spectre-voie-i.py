"""Figure — Allure du spectre de la voie I du démodulateur avant filtrage passe-bas (TS227, chapitre 5).
D'après les notes externes [notes-2023, p. 12], redessinée ; gabarit du filtre passe-bas ajouté (pointillés gris)."""
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from pathlib import Path

# --- Style commun des figures Bristol (recopié dans chaque script) ---
plt.rcParams.update({
    "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "font.size": 10,
    "axes.grid": True, "grid.color": "#DADADA", "grid.linewidth": 0.6,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "lines.linewidth": 1.8, "legend.frameon": False,
    "svg.hashsalt": "bristol",  # rendu SVG reproductible
})
BLEU, VERT, MAGENTA, ORANGE = "#2B59C3", "#1B9E77", "#A23B72", "#E08A1E"
GRIS = "#7E889B"   # éléments ajoutés par rapport à la source (conventions.md § 9)
ENCRE = "#222222"

def virgule(ax, axes="xy"):
    """Virgule décimale et vrai signe moins sur les graduations."""
    f = mticker.FuncFormatter(lambda x, _: f"{x:g}".replace(".", ",").replace("-", "−"))
    if "x" in axes: ax.xaxis.set_major_formatter(f)
    if "y" in axes: ax.yaxis.set_major_formatter(f)

def sauver(fig):
    fig.savefig(Path(__file__).with_suffix(".svg"), bbox_inches="tight", metadata={"Date": None})
# --- Fin du style commun ---
B, fc = 1.0, 4.0
def trapeze(f, c, h):
    u = np.abs(f - c)
    return h * np.clip((B - u) / (0.5 * B), 0, 1)
f = np.linspace(-1.5, 2 * fc + 2, 1101)
fig, ax = plt.subplots(figsize=(6.2, 2.8))
ax.fill_between(f, trapeze(f, 0, 1.0), color="#C0392B", alpha=0.18)
ax.plot(f, trapeze(f, 0, 1.0), color="#C0392B", label="terme en bande de base (porte l'information)")
ax.fill_between(f, trapeze(f, 2 * fc, 1.25), color=VERT, alpha=0.18)
ax.plot(f, trapeze(f, 2 * fc, 1.25), color=VERT, label=r"somme des deux termes autour de $2f_c$")
ax.plot([-1.5, 1.6, 2.6, 2.6], [1.5, 1.5, 0.0, 0.0], color=GRIS, ls="--", lw=1.2, label="gabarit d'un filtre passe-bas (ajouté)")
ax.set_xticks([0, fc, 2 * fc]); ax.set_xticklabels(["0", r"$f_c$", r"$2f_c$"])
ax.set_yticks([]); ax.set_ylim(0, 1.9); ax.set_xlabel(r"$f$")
ax.legend(loc="upper right", fontsize=7.5)
sauver(fig)
