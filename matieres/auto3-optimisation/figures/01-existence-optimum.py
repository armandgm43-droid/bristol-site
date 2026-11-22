"""AUTO3 ch. 1 — Exemples 8 et 9 : valeur optimale non atteinte ; minima multiples.
D'après le support [slides, p. 41], recalculée (J(x) = 1/x + 1 et J(x) = (x^2 - 1)^2)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU = "#2B4C9B"
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
x = np.linspace(0.12, 6, 400)
ax[0].plot(x, 1/x + 1, "k"); ax[0].axhline(1, color=BLEU); ax[0].set_ylim(0.5, 5)
ax[0].set_yticks([1]); ax[0].set_yticklabels(["$p^*$"]); ax[0].set_xticks([])
ax[0].set_title("Exemple 8 : valeur optimale non atteinte\n($X_\\mathrm{opt}$ vide)", fontsize=9)
x = np.linspace(-1.6, 1.6, 400)
ax[1].plot(x, (x**2 - 1)**2, "k"); ax[1].axhline(0, color="#999999", lw=0.8)
ax[1].plot([-1, 1], [0, 0], "o", color=BLEU)
ax[1].set_xticks([-1, 1]); ax[1].set_xticklabels(["$x_1^*$", "$x_2^*$"]); ax[1].set_yticks([0]); ax[1].set_yticklabels(["$p^*$"])
ax[1].set_ylim(-0.3, 2.5); ax[1].set_title("Exemple 9 : minima multiples", fontsize=9)
for a in ax:
    a.set_xlabel("$x$"); a.set_ylabel("$J(x)$"); a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("01-existence-optimum.svg")
