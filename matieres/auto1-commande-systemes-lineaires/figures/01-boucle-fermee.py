"""AUTO1 ch. 1 — Schéma de principe d'une commande en boucle fermée.
D'après le support [cours-v03, p. 5 et 14], redessiné. Régénérer : python 01-boucle-fermee.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU = "#2B4C9B"
fig, ax = plt.subplots(figsize=(8.2, 2.9))
ax.set_xlim(0, 10.4); ax.set_ylim(0.2, 3.6); ax.axis("off")
def bloc(x, y, w, h, txt, sous):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc="white", ec=BLEU, lw=1.4))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=12)
    ax.text(x + w / 2, y - 0.25, sous, ha="center", va="top", fontsize=8.5, color="#444")
def som(x, y, signes):
    ax.add_patch(Circle((x, y), 0.18, fc="white", ec="black", lw=1.1))
    for (dx, dy, s) in signes:
        ax.text(x + dx, y + dy, s, ha="center", va="center", fontsize=9)
def fleche(x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=1.1, color="black"))
y = 1.6
som(1.3, y, [(-0.32, 0.22, "+"), (0.22, -0.34, "−")])
bloc(2.2, y - 0.35, 1.3, 0.7, "$C(p)$", "régulateur")
som(4.5, y, [(-0.32, 0.22, "+"), (0.24, 0.3, "+")])
bloc(5.3, y - 0.35, 1.3, 0.7, "$G(p)$", "procédé")
som(7.6, y, [(-0.32, 0.22, "+"), (0.24, 0.3, "+")])
fleche(0.2, y, 1.12, y); ax.text(0.25, y + 0.15, "$e$ (consigne)", fontsize=9)
fleche(1.48, y, 2.2, y); ax.text(1.6, y + 0.12, r"$\varepsilon$", fontsize=10)
fleche(3.5, y, 4.32, y); ax.text(3.7, y + 0.12, "$u$", fontsize=10)
fleche(4.68, y, 5.3, y); ax.text(4.75, y + 0.12, "$u'$", fontsize=10)
fleche(6.6, y, 7.42, y)
fleche(7.78, y, 9.9, y); ax.text(9.0, y + 0.12, "$s$ (mesure)", fontsize=9)
fleche(4.5, 3.0, 4.5, y + 0.18); ax.text(4.5, 3.1, "$p_u$ (perturbation de commande)", ha="center", fontsize=8.5)
fleche(7.6, 3.0, 7.6, y + 0.18); ax.text(7.6, 3.1, "$p_s$ (perturbation de sortie)", ha="center", fontsize=8.5)
ax.plot([8.6, 8.6, 1.3], [y, 0.55, 0.55], color="black", lw=1.1); fleche(1.3, 0.55, 1.3, y - 0.18)
fig.tight_layout(); fig.savefig("01-boucle-fermee.svg")
