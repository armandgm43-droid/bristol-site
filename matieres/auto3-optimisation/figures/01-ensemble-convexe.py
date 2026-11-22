"""AUTO3 ch. 1 — Ensemble convexe et ensemble non convexe.
D'après les notes externes [notes-2023-c12, p. 9], redessinée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
fig, ax = plt.subplots(1, 2, figsize=(7, 3.2))
t = np.linspace(0, 2*np.pi, 400)
ax[0].fill(np.cos(t), np.sin(t), color="#DDE3F0", ec=BLEU)
p1, p2 = np.array([0.3, 0.6]), np.array([-0.4, -0.3])
ax[0].plot(*zip(p1, p2), "k-", marker="x"); ax[0].text(*(p1 + 0.08), "$x_1$"); ax[0].text(*(p2 - [0.1, 0.22]), "$x_2$")
ax[0].set_title("Convexe")
# ensemble en forme de C (couronne ouverte) : non convexe
a = np.linspace(np.radians(40), np.radians(320), 200)
xc = np.r_[np.cos(a), 0.55*np.cos(a[::-1])]; yc = np.r_[np.sin(a), 0.55*np.sin(a[::-1])]
ax[1].fill(xc, yc, color="#F3F4F6", ec="k")
q1 = 0.78*np.array([np.cos(np.radians(55)), np.sin(np.radians(55))]); q2 = q1*[1, -1]
ax[1].plot(*zip(q1, q2), color=ROUGE, marker="x"); ax[1].text(*(q1 + [0.06, 0.04]), "$x_1$"); ax[1].text(*(q2 + [0.06, -0.14]), "$x_2$")
ax[1].set_title("Non convexe : une partie du segment sort de l'ensemble", fontsize=9)
for a in ax:
    a.set_aspect("equal"); a.axis("off")
fig.tight_layout(); fig.savefig("01-ensemble-convexe.svg")
