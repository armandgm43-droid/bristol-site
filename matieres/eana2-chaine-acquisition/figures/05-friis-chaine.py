"""EANA2 ch. 5 — Chaîne de 3 étages adaptés (formule de Friis) : gains G_i, bruits ajoutés N_i
(ramenés en sortie de chaque étage). D'après le support [bruit, p. 43], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU = "#2B4C9B"
fig, ax = plt.subplots(figsize=(7.5, 2.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
xs = [2.0, 4.6, 7.2]
for i, x0 in enumerate(xs, 1):
    ax.add_patch(Polygon([[x0, 0.9], [x0, 2.1], [x0 + 1.2, 1.5]], closed=True, fc="#E8EDF7", ec=BLEU, lw=1.5))
    ax.text(x0 + 0.45, 1.5, f"$G_{i}$", ha="center", va="center", fontsize=11)
    ax.text(x0 + 0.45, 0.55, f"$F_{i}$, $N_{i}$", ha="center", va="center", fontsize=9)
ends = [0.6] + [x + 1.2 for x in xs]
starts = xs + [9.3]
for a, b in zip(ends, starts):
    ax.annotate("", xy=(b, 1.5), xytext=(a, 1.5), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(0.5, 2.15, "$S_{in}$\n$N_{in}$", ha="center", fontsize=9)
ax.text(9.4, 2.15, "$S_{out} = G_1G_2G_3\\,S_{in}$", ha="right", fontsize=9)
ax.text(9.4, 0.25, "$N_{out} = G_1G_2G_3\\,N_{in} + G_2G_3\\,N_1 + G_3\\,N_2 + N_3$", ha="right", fontsize=9)
fig.tight_layout(); fig.savefig("05-friis-chaine.svg")
