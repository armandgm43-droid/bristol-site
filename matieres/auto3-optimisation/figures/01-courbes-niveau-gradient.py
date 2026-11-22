"""AUTO3 ch. 1 — Courbes de niveau et gradients de f(x) = x1^2 + x2^2 (théorème 1).
D'après le support [slides, p. 34], recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
x = np.linspace(-2.2, 2.2, 400)
X1, X2 = np.meshgrid(x, x)
F = X1**2 + X2**2
fig, ax = plt.subplots(figsize=(4.6, 4.4))
cs = ax.contour(X1, X2, F, levels=[0.5, 1, 2, 3, 4], colors=BLEU, linewidths=1)
ax.clabel(cs, fontsize=8, fmt="%g")
for r in (1.0, np.sqrt(2), 2.0):
    for th in np.linspace(0, 2*np.pi, 9)[:-1]:
        p = np.array([r*np.cos(th), r*np.sin(th)])
        g = 2*p  # gradient
        ax.annotate("", xy=p + 0.18*g, xytext=p, arrowprops=dict(arrowstyle="->", color=ROUGE, lw=1))
ax.set_aspect("equal"); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$")
ax.set_title(r"Courbes de niveau (bleu) et $\nabla f$ (rouge), $f = x_1^2 + x_2^2$", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("01-courbes-niveau-gradient.svg")
