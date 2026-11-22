"""AUTO3 ch. 4 — Exemples 23 et 24 : contrainte d'inégalité inactive puis active.
Courbes de niveau de J, région admissible h1(x) <= 0 (bleu), minimum et gradients.
D'après le support [slides, p. 121-123], recalculée ; minima et multiplicateur calculés par Claude."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
x = np.linspace(-2.6, 2.6, 300); X1, X2 = np.meshgrid(x, x); t = np.linspace(0, 2*np.pi, 300)
fig, ax = plt.subplots(1, 2, figsize=(8, 3.9))
cas = [(-0.5, 0.5, 2.0, "Exemple 23 : contrainte inactive"), (-1.5, 1.5, 1.0, "Exemple 24 : contrainte active")]
for a, (c1, c2, R2, titre) in zip(ax, cas):
    J = (X1 - c1)**2 + (X2 - c2)**2
    a.fill(np.sqrt(R2)*np.cos(t), np.sqrt(R2)*np.sin(t), color="#C9D3EC", alpha=0.8, label="$h_1(x) \\leq 0$")
    cs = a.contour(X1, X2, J, levels=[0.1, 0.5, 1, 2, 3, 4, 5], cmap="autumn", linewidths=0.9); a.clabel(cs, fontsize=7, fmt="%g")
    c = np.array([c1, c2])
    xs = c if np.sum(c**2) <= R2 else np.sqrt(R2)*c/np.linalg.norm(c)
    a.plot(*xs, "o", color=ROUGE, zorder=5, label=f"$x^* = ({xs[0]:.3f} ; {xs[1]:.3f})$")
    if np.sum(c**2) > R2:
        gJ = 2*(xs - c); gh = 2*xs
        a.annotate("", xy=xs + 0.35*gJ, xytext=xs, arrowprops=dict(arrowstyle="->", color="k", lw=1.3))
        a.annotate("", xy=xs + 0.35*gh, xytext=xs, arrowprops=dict(arrowstyle="->", color=BLEU, lw=1.3))
        a.text(0.15, -2.4, r"noir : $\nabla J(x^*)$ ; bleu : $\nabla h_1(x^*)$", fontsize=8)
    a.set_aspect("equal"); a.set_xlabel("$x_1$"); a.set_ylabel("$x_2$"); a.set_title(titre, fontsize=9.5)
    a.legend(frameon=False, fontsize=7.5, loc="lower left")
fig.tight_layout(); fig.savefig("04-inegalite-disque.svg")
