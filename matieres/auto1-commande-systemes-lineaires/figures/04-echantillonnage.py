"""AUTO1 ch. 4 — Signal continu s(t), peigne de Dirac et signal échantillonné s*(t) = somme s(mT) delta(t - mT).
D'après les notes externes [notes-2023-cours-ancien, p. 71], redessinée ; signal s(t) choisi par Claude.
Régénérer : python 04-echantillonnage.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
T = 1.0
t = np.linspace(0, 10.5, 1000)
s = lambda t: 1 + 0.6 * np.sin(0.7 * t) * np.exp(-0.08 * t) + 0.25 * np.cos(1.9 * t)
m = np.arange(0, 11)
fig, ax = plt.subplots(1, 3, figsize=(10.5, 2.9))
ax[0].plot(t, s(t), color=BLEU, lw=1.6); ax[0].set_title("signal continu $s(t)$")
for k in m:
    ax[1].annotate("", (k * T, 1.0), (k * T, 0), arrowprops=dict(arrowstyle="-|>", color="black", lw=1.1))
ax[1].set_ylim(0, 1.3); ax[1].set_title(r"peigne $\delta_T(t) = \sum_m \delta(t - mT)$")
ax[2].plot(t, s(t), color=GRIS, lw=1.0, ls="--")
for k in m:
    ax[2].annotate("", (k * T, s(k * T)), (k * T, 0), arrowprops=dict(arrowstyle="-|>", color=ROUGE, lw=1.3))
ax[2].set_title(r"$s^*(t) = \sum_m s(mT)\,\delta(t - mT)$")
for a in ax:
    a.set_xlabel("$t$ (en multiples de $T$)"); a.set_xlim(-0.3, 10.7); a.set_xticks(range(0, 11, 2))
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylim(0, 2.1); ax[2].set_ylim(0, 2.1)
fig.tight_layout(); fig.savefig("04-echantillonnage.svg", bbox_inches="tight")
