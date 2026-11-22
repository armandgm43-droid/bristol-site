"""AUTO3 ch. 4 — Exemples 21-22 : J(x) = x1 + x2 sous g1(x) = x1^2 + x2^2 - 2 = 0.
Courbes de niveau de J, contrainte, gradients de J (noir) et de g1 (bleu) aux points critiques.
D'après le support [slides, p. 111-115], recalculée ; points critiques calculés par Claude."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
x = np.linspace(-2.5, 2.5, 300); X1, X2 = np.meshgrid(x, x)
fig, ax = plt.subplots(figsize=(4.8, 4.6))
cs = ax.contour(X1, X2, X1 + X2, levels=np.arange(-4, 5, 1), cmap="coolwarm", linewidths=0.9)
ax.clabel(cs, fontsize=7, fmt="%d")
t = np.linspace(0, 2*np.pi, 300); r = np.sqrt(2)
ax.plot(r*np.cos(t), r*np.sin(t), color="k", lw=1.6, label="$g_1(x) = 0$")
for p, nom in (((-1, -1), "minimum $(-1, -1)$"), ((1, 1), "maximum $(1, 1)$")):
    p = np.array(p, float)
    ax.annotate("", xy=p + 0.75*np.array([1, 1]), xytext=p, arrowprops=dict(arrowstyle="->", color="k", lw=1.3))
    ax.annotate("", xy=p + 0.25*2*p, xytext=p, arrowprops=dict(arrowstyle="->", color=BLEU, lw=1.3))
    ax.plot(*p, "o", color=ROUGE); ax.text(p[0] + 0.1, p[1] - 0.35, nom, fontsize=8)
ax.text(-2.4, 2.2, r"noir : $\nabla J$ ; bleu : $\nabla g_1$", fontsize=8)
ax.set_aspect("equal"); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.legend(frameon=False, loc="lower right", fontsize=8)
fig.tight_layout(); fig.savefig("04-egalite-cercle.svg")
