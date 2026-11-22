"""Figure — Constellations des modulations numériques du cours (TS227, chapitre 6).
D'après le support [poly, p. 166 (4-ASK), 167 (BPSK, QPSK, 8-PSK), 168 (8-APK), 169 (4-QAM, 16-QAM) et 170 (4-FSK)],
redessinée. Étiquettes binaires du support. 8-APK : rayons non donnés par le support, choisis égaux à 1 et 2 (sans étiquettes)."""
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
def plan(ax, titre, lim=1.6):
    ax.set_title(titre, fontsize=9.5)
    ax.axhline(0, color="#777777", lw=0.8); ax.axvline(0, color="#777777", lw=0.8)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(lim * 0.98, -0.12 * lim, "$I$", fontsize=8, ha="right", va="top", color="#555555")
    ax.text(0.06 * lim, lim * 0.98, "$Q$", fontsize=8, va="top", color="#555555")
def points(ax, pts, labels, couleur=BLEU, d=0.22, fs=7.5):
    for (x, y), lab in zip(pts, labels):
        ax.plot(x, y, "o", ms=6, color=couleur, mec=ENCRE, mew=0.6)
        if lab:
            r = np.hypot(x, y) or 1.0
            ax.text(x + d * x / r if r else x, y + d * y / r + (0.25 if y == 0 else 0), lab,
                    ha="center", va="center", fontsize=fs)
def cercle(ax, r):
    a = np.linspace(0, 2 * np.pi, 200); ax.plot(r * np.cos(a), r * np.sin(a), color="#999999", lw=0.7, ls="--")

fig, axs = plt.subplots(2, 4, figsize=(9.6, 5.0))
# 4-ASK (p. 166)
ax = axs[0, 0]; plan(ax, "4-ASK", lim=4)
for x, lab in zip((-3, -1, 1, 3), ("00", "01", "11", "10")):
    ax.plot(x, 0, "o", ms=6, color=BLEU, mec=ENCRE, mew=0.6)
    ax.text(x, 0.55, lab, ha="center", fontsize=7.5); ax.text(x, -0.9, f"{x:+d}".replace("-", "−").replace("+", ""), ha="center", fontsize=7.5)
# BPSK (p. 167)
ax = axs[0, 1]; plan(ax, "BPSK"); cercle(ax, 1)
for x, lab in ((-1, "0"), (1, "1")):
    ax.plot(x, 0, "o", ms=6, color=BLEU, mec=ENCRE, mew=0.6); ax.text(x, 0.25, lab, ha="center", fontsize=7.5)
# QPSK, phi_ini = pi/4 (p. 167)
ax = axs[0, 2]; plan(ax, r"QPSK ($\phi_{ini} = \pi/4$)"); cercle(ax, 1)
q = {1: "11", 3: "01", 5: "00", 7: "10"}
points(ax, [(np.cos(k * np.pi / 4), np.sin(k * np.pi / 4)) for k in q], list(q.values()), d=0.3)
# 8-PSK (p. 167), Gray
ax = axs[0, 3]; plan(ax, "8-PSK (Gray)"); cercle(ax, 1)
e8 = ["111", "110", "010", "011", "001", "000", "100", "101"]
points(ax, [(np.cos(k * np.pi / 4), np.sin(k * np.pi / 4)) for k in range(8)], e8, d=0.33, fs=7)
# 8-APK (p. 168)
ax = axs[1, 0]; plan(ax, "8-APK", lim=2.6); cercle(ax, 1); cercle(ax, 2)
pts = [(np.cos(k * np.pi / 2), np.sin(k * np.pi / 2)) for k in range(4)] + \
      [(2 * np.cos(np.pi / 4 + k * np.pi / 2), 2 * np.sin(np.pi / 4 + k * np.pi / 2)) for k in range(4)]
points(ax, pts, [None] * 8, couleur=ORANGE)
# 4-QAM (p. 169)
ax = axs[1, 1]; plan(ax, "4-QAM")
points(ax, [(1, 1), (-1, 1), (-1, -1), (1, -1)], ["00", "01", "11", "10"], couleur=ORANGE, d=0.35)
for (x, y), s in (((1, 1), "1+j"), ((-1, 1), "−1+j"), ((-1, -1), "−1−j"), ((1, -1), "1−j")):
    ax.text(x, y - 0.32 * np.sign(y) * 1.0 + (0.0), s, ha="center", va="center", fontsize=6.5, color="#555555")
# 16-QAM (p. 169)
ax = axs[1, 2]; plan(ax, "16-QAM", lim=4.3)
gx = {-3: "00", -1: "01", 1: "11", 3: "10"}   # deux premiers bits : voie I
gy = {3: "00", 1: "01", -1: "11", -3: "10"}   # deux derniers bits : voie Q
for x, bx in gx.items():
    for y, by in gy.items():
        ax.plot(x, y, "o", ms=6, color=ORANGE, mec=ENCRE, mew=0.6)
        ax.text(x, y + 0.6, bx + by, ha="center", fontsize=5.8)
# 4-FSK (p. 170) : axe des fréquences f_n
ax = axs[1, 3]; ax.set_title("4-FSK (fréquences $f_n$)", fontsize=9.5)
ax.axhline(0, color="#777777", lw=0.8); ax.grid(False); ax.set_yticks([])
for s in ("left", "right", "top"): ax.spines[s].set_visible(False)
for x, lab in zip((-1.5, -0.5, 0.5, 1.5), ("00", "01", "11", "10")):
    ax.plot(x, 0, "o", ms=6, color=VERT, mec=ENCRE, mew=0.6); ax.text(x, 0.25, lab, ha="center", fontsize=7.5)
ax.set_xticks([-1.5, -0.5, 0.5, 1.5]); ax.set_xticklabels([r"$-\frac{3\Delta f}{2}$", r"$-\frac{\Delta f}{2}$", r"$\frac{\Delta f}{2}$", r"$\frac{3\Delta f}{2}$"])
ax.set_xlim(-2.2, 2.2); ax.set_ylim(-0.6, 0.8)
ax.annotate("", xy=(0.5, 0.55), xytext=(1.5, 0.55), arrowprops=dict(arrowstyle="<->", lw=0.8))
ax.text(1.0, 0.62, r"$\Delta f$", ha="center", fontsize=8)
fig.tight_layout()
sauver(fig)
