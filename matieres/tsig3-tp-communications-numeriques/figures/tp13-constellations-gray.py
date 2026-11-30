"""TSIG3 TP « Codage de Gray » — constellations M-PSK avec étiquetage de Gray (M = 4, 8, 16) (Complément).
Construction par miroir : L_{i+1} = [L_i, 2^i + renverse(L_i)] ; l'étiquette L[k] est portée par exp(j2πk/M)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE = "#2B4C9B", "#C2410C"


def gray(M):
    L = [0]
    for i in range(int(np.log2(M))):
        L = L + [2 ** i + x for x in reversed(L)]
    return L


fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
for ax, M in zip(axes, [4, 8, 16]):
    nb = int(np.log2(M))
    L = gray(M)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#D4D4D8", lw=0.8)
    for k in range(M):
        s = np.exp(2j * np.pi * k / M)
        ax.plot(s.real, s.imag, "o", color=ORANGE)
        ax.text(1.25 * s.real, 1.25 * s.imag, format(L[k], f"0{nb}b"), ha="center", va="center",
                fontsize=9 if M < 16 else 7.5, color=BLEU, family="monospace")
    ax.set_title(f"{M}-PSK Gray")
    ax.set_aspect("equal")
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.axhline(0, color="#A1A1AA", lw=0.5)
    ax.axvline(0, color="#A1A1AA", lw=0.5)
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
fig.savefig("tp13-constellations-gray.svg")
