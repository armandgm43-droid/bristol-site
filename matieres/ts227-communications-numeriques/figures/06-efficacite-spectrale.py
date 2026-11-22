"""Figure — Efficacité spectrale en fonction de Eb/N0 : capacité de Shannon et modulations à Pb = 1e-3 (TS227, chapitre 6).
D'après le support [poly, p. 177], redessinée : courbe de Shannon tracée avec Eb/N0 = (2^eta - 1)/eta (complément) ;
points recalculés (eta = log2 M, Eb/N0 tel que Pb = 1e-3 sans codage) ; la seconde courbe en tirets du support,
non légendée, n'est pas reproduite."""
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
from math import erfc, sqrt, log2, sin, pi, log10
Qs = lambda x: 0.5 * erfc(x / sqrt(2))
def pb(nom, M, r):
    n = log2(M)
    if nom == "PSK":
        return Qs(sqrt(2 * r)) if M <= 4 else 2 / n * Qs(sqrt(2 * n * sin(pi / M)**2 * r))
    return 4 / n * (1 - 1 / sqrt(M)) * Qs(sqrt(3 * n / (M - 1) * r))
def eb_n0_db(nom, M, cible=1e-3):
    lo, hi = 0.0, 30.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if pb(nom, M, 10**(mid / 10)) > cible: lo = mid
        else: hi = mid
    return (lo + hi) / 2
eta = np.linspace(1e-3, 8.3, 800); x_sh = 10 * np.log10((2**eta - 1) / eta)
fig, ax = plt.subplots(figsize=(5.6, 4.0))
ax.plot(x_sh, eta, color=BLEU, label="Capacité de Shannon")
ax.fill_betweenx(eta, x_sh, 17, color=BLEU, alpha=0.06)
ax.text(11.0, 0.6, "Région atteignable", fontsize=8.5, color=BLEU,
        bbox=dict(boxstyle="square", fc="white", ec=BLEU, lw=0.8))
for nom, M, lab, c in (("PSK", 2, "BPSK", BLEU), ("QAM", 4, "4-QAM", "#C0392B"), ("PSK", 8, "8-PSK", BLEU),
                       ("QAM", 16, "16-QAM", "#C0392B"), ("QAM", 64, "64-QAM", "#C0392B")):
    x = eb_n0_db(nom, M); y = log2(M)
    ax.plot(x, y, "o", color=c, ms=4)
    ax.annotate(f"{lab}\n{x:.1f} dB".replace(".", ","), (x, y), textcoords="offset points", xytext=(-6, 6),
                ha="right", fontsize=7.5, color=c)
ax.set_xlim(-2, 17); ax.set_ylim(0, 8)
ax.set_xlabel(r"$E_b/N_0$ (dB)"); ax.set_ylabel(r"Efficacité spectrale $\eta$ (bit·s$^{-1}$·Hz$^{-1}$)")
ax.legend(loc="upper left", fontsize=8)
virgule(ax, "x")
sauver(fig)
