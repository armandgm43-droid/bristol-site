"""TSIG3 TP « Codage de Gray » — 16-PSK bruitée (σ² = 0,02, même bruit), étiquetage naturel et de Gray (Complément).
Les deux nuages ont la même forme ; seules les étiquettes changent. 2 000 symboles affichés."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, GRIS = "#2B4C9B", "#C2410C", "#7E889B"

M, nb, sigma2, Ns = 16, 4, 0.02, 2000
rng = np.random.default_rng(1)
L = [0]
for i in range(nb):
    L = L + [2 ** i + x for x in reversed(L)]
pos = np.arange(M)
s = np.exp(2j * np.pi * rng.integers(0, M, Ns) / M)
y = s + np.sqrt(sigma2 / 2) * (rng.standard_normal(Ns) + 1j * rng.standard_normal(Ns))

fig, axes = plt.subplots(1, 2, figsize=(9, 4.6))
for ax, (nom, lab) in zip(axes, [("Naturel", list(range(M))), ("Gray", L)]):
    ax.plot(y.real, y.imag, ".", color=GRIS, ms=2, alpha=0.6)
    for k in pos:
        c = np.exp(2j * np.pi * k / M)
        ax.plot(c.real, c.imag, "o", color=ORANGE, ms=5)
        ax.text(1.3 * c.real, 1.3 * c.imag, format(lab[k], "04b"), ha="center", va="center",
                fontsize=8, color=BLEU, family="monospace")
    ax.set_title(f"{nom} : voisins à " + ("1 à 4 bits d'écart" if nom == "Naturel" else "1 bit d'écart"))
    ax.set_aspect("equal")
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.55, 1.55)
    ax.set_xlabel("Re")
    ax.grid(alpha=0.3)
axes[0].set_ylabel("Im")
fig.tight_layout()
fig.savefig("tp13-nuages-16psk.svg")
