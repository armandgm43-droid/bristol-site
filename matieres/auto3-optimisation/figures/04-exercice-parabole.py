"""AUTO3 ch. 4 — Exercice 8 : J = x1 + x2 sous g1 = 2 x1^2 - x2 - 1 = 0.
Courbes de niveau de J, contrainte (parabole) et solution. Tracé demandé par l'énoncé [slides, p. 118] ;
solution calculée par Claude."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
x = np.linspace(-2, 2, 300); X1, X2 = np.meshgrid(x, np.linspace(-1.5, 3, 300))
fig, ax = plt.subplots(figsize=(4.8, 4.4))
cs = ax.contour(X1, X2, X1 + X2, levels=np.arange(-3, 5, 1), cmap="coolwarm", linewidths=0.9); ax.clabel(cs, fontsize=7, fmt="%d")
ax.contour(X1, X2, X1 + X2, levels=[-9/8], colors=ROUGE, linewidths=1, linestyles="--")
ax.plot(x, 2*x**2 - 1, color="k", lw=1.6, label="$g_1(x) = 0$ : $x_2 = 2x_1^2 - 1$")
p = np.array([-0.25, -0.875]); ax.plot(*p, "o", color=ROUGE, zorder=5, label="$x^* = (-1/4 ; -7/8)$, $J = -9/8$")
ax.annotate("", xy=p + 0.4*np.array([1, 1]), xytext=p, arrowprops=dict(arrowstyle="->", color="k", lw=1.3))
ax.annotate("", xy=p + 0.4*np.array([-1, -1]), xytext=p, arrowprops=dict(arrowstyle="->", color=BLEU, lw=1.3))
ax.text(0.25, -1.4, r"noir : $\nabla J$ ; bleu : $\nabla g_1$", fontsize=8)
ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.set_ylim(-1.5, 3); ax.legend(frameon=False, fontsize=7.5, loc="upper center")
fig.tight_layout(); fig.savefig("04-exercice-parabole.svg")
