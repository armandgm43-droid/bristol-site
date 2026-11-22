"""Figure — Spectre d'un signal passe-bande et de son enveloppe complexe (TS227, chapitre 5).
D'après le support [poly, p. 148], redessinée : modules seuls (les phases du support ne sont pas reproduites) ;
hauteurs relatives (facteur 1/2) ajoutées d'après S(f) = [S_l(f - fc) + S_l*(-f - fc)] / 2 (complément)."""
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
def rampe(f, centre, sens=+1):
    """Module en rampe (spectre non hermitien) sur [centre - B/2, centre + B/2]."""
    u = sens * (f - centre) / B + 0.5
    return np.where((u >= 0) & (u <= 1), 0.25 + 0.75 * u, 0.0)
f = np.linspace(-6, 6, 1201)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.2, 3.8), sharex=True)
a1.fill_between(f, rampe(f, 0), color=BLEU, alpha=0.15); a1.plot(f, rampe(f, 0), color=BLEU)
a1.set_ylabel(r"$|S_l(f)|$"); a1.set_ylim(0, 1.15)
s = 0.5 * (rampe(f, fc) + rampe(f, -fc, sens=-1))
a2.fill_between(f, s, color=VERT, alpha=0.15); a2.plot(f, s, color=VERT)
a2.plot(f, rampe(f, fc), color=GRIS, ls=":", lw=1.2)
a2.text(fc + 0.75, 0.95, r"$|S_l(f - f_c)|$", color=GRIS, fontsize=8)
a2.set_ylabel(r"$|S(f)|$"); a2.set_ylim(0, 1.15)
for a in (a1, a2):
    a.set_yticks([]); a.axvline(0, color="#999999", lw=0.8)
a2.set_xticks([-fc, 0, fc]); a2.set_xticklabels([r"$-f_c$", "0", r"$f_c$"])
a2.set_xlabel(r"$f$")
a1.annotate("", xy=(-B/2, 1.05), xytext=(B/2, 1.05), arrowprops=dict(arrowstyle="<->", color=ENCRE, lw=0.8))
a1.text(0, 1.08, r"$B$", ha="center", va="bottom", fontsize=9)
sauver(fig)
