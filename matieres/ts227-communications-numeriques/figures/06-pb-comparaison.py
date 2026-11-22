"""Figure — Comparaison des probabilités d'erreur binaire pour M = 4 et M = 8 (TS227, chapitre 6).
D'après le support [poly, p. 175-176], redessinée : courbes recalculées (4-PAM et 8-ASK : formule du support ;
4-PSK = 4-QAM : Q(sqrt(2Eb/N0)) ; 8-PSK : approximation de Gray). La courbe 8-QAM du support (constellation
non précisée) n'est pas reproduite."""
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
from math import erfc, sqrt, log2, sin, pi
Q = np.vectorize(lambda x: 0.5 * erfc(x / sqrt(2)))
db = np.linspace(0, 18, 361); r = 10**(db / 10)
def pb_psk(M, r):
    """BPSK et QPSK : Q(sqrt(2Eb/N0)) (exact, Gray) ; M >= 8 : approximation fort RSB, Gray."""
    if M <= 4: return Q(np.sqrt(2 * r))
    n = log2(M); return 2 / n * Q(np.sqrt(2 * n * sin(pi / M)**2 * r))
def pb_qam(M, r):
    """M-QAM carrée (M = 4, 16, 64), Gray, approximation fort RSB (Proakis)."""
    n = log2(M); return 4 / n * (1 - 1 / sqrt(M)) * Q(np.sqrt(3 * n / (M - 1) * r))
def pb_ask(M, r):
    """M-ASK = M-PAM : formule du support (p. 172), identique au chapitre 4."""
    n = log2(M); return 2 * (M - 1) / (M * n) * Q(np.sqrt(6 * n / (M**2 - 1) * r))
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.4), sharey=True)
a.semilogy(db, pb_ask(4, r), color="#17A2B8", label="4-PAM (4-ASK)")
a.semilogy(db, pb_psk(4, r), color=ORANGE, label="4-PSK = 4-QAM")
a.set_title(r"$M = 4$", fontsize=10)
b.semilogy(db, pb_ask(8, r), color="#C0392B", label="8-ASK")
b.semilogy(db, pb_psk(8, r), color=BLEU, label="8-PSK")
b.set_title(r"$M = 8$", fontsize=10)
for ax in (a, b):
    ax.set_xlim(0, 18); ax.set_xticks(range(0, 19, 2)); ax.set_ylim(1e-8, 1); ax.set_xlabel(r"$E_b/N_0$ (dB)"); ax.legend(loc="lower left", fontsize=8)
a.set_ylabel(r"$P_b$")
fig.tight_layout()
sauver(fig)
