"""Figure — Exemple QPSK : parties réelle et imaginaire de l'enveloppe complexe avec une porte de largeur Ts/2 (TS227, chapitre 5).
D'après les notes externes [notes-2023, p. 10], redessinée (symboles e^{j3π/4}, e^{jπ/4}, e^{j5π/4}, e^{j7π/4},
bits 01 00 10 11)."""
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
phases = [3, 1, 5, 7]          # en multiples de π/4
cols = [ENCRE, "#C0392B", MAGENTA, ORANGE]
t = np.linspace(-0.3, 4.3, 1841)
def env(part):
    y = np.zeros_like(t)
    for k, p in enumerate(phases):
        s = np.exp(1j * p * np.pi / 4)
        y += np.where((t >= k) & (t < k + 0.5), part(s), 0.0)
    return y
fig, axs = plt.subplots(2, 1, figsize=(6.2, 3.8), sharex=True)
for a, part, lab in ((axs[0], np.real, r"$\mathrm{Re}(s_l(t))$"), (axs[1], np.imag, r"$\mathrm{Im}(s_l(t))$")):
    a.plot(t, env(part), color=BLEU)
    for k, p in enumerate(phases):
        v = part(np.exp(1j * p * np.pi / 4))
        a.annotate("", xy=(k, v), xytext=(k, 0), arrowprops=dict(arrowstyle="->", color=cols[k], lw=1.2))
    a.set_ylabel(lab); a.set_ylim(-0.95, 0.95)
    a.set_yticks([-np.sqrt(2)/2, 0, np.sqrt(2)/2]); a.set_yticklabels([r"$-\frac{\sqrt{2}}{2}$", "0", r"$\frac{\sqrt{2}}{2}$"])
axs[1].set_xticks([0, 1, 2, 3, 4]); axs[1].set_xticklabels(["0", r"$T_s$", r"$2T_s$", r"$3T_s$", r"$4T_s$"])
axs[1].set_xlabel(r"$t$")
sauver(fig)
