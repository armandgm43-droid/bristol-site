"""AUTO1 ch. 5 — Modèle du CNA : sortie maintenue constante entre mT et (m+1)T (gauche) et réponse impulsionnelle
du bloqueur d'ordre zéro b0(t) = u(t) - u(t - T), où u est l'échelon unité (droite).
D'après les notes externes [notes-2023-cours-ancien, p. 77], redessinée ; échantillons choisis par Claude.
Régénérer : python 05-bloqueur.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.0))
v = np.array([0.4, 0.9, 1.1, 1.6, 1.1, 0.7, 0.3])
m = np.arange(len(v))
ax[0].step(np.append(m, len(v)), np.append(v, v[-1]), where="post", color=ROUGE, lw=1.6, label="sortie du CNA")
ax[0].plot(m, v, "o", color=BLEU, ms=5, label="échantillons $u[mT]$")
ax[0].set_xlabel("$t$ (en multiples de $T$)"); ax[0].set_title("bloqueur d'ordre zéro : maintien entre $mT$ et $(m+1)T$", fontsize=9.5)
ax[0].legend(frameon=False, fontsize=8.5); ax[0].set_ylim(0, 1.9)
t = np.linspace(-0.5, 2.5, 600)
ax[1].plot(t, np.where(t >= 0, 1, 0), color=GRIS, ls="--", lw=1.1, label="$u(t)$")
ax[1].plot(t, np.where(t >= 1, -1, 0), color=GRIS, ls=":", lw=1.1, label="$-u(t - T)$")
ax[1].plot(t, np.where((t >= 0) & (t < 1), 1, 0), color=ROUGE, lw=1.8, label="$b_0(t)$")
ax[1].axhline(0, color="black", lw=0.7); ax[1].set_xticks([0, 1, 2]); ax[1].set_xticklabels(["0", "$T$", "$2T$"])
ax[1].set_ylim(-1.3, 1.4); ax[1].set_title(r"$b_0(t) = u(t) - u(t-T)$, $B_0(p) = \dfrac{1 - e^{-Tp}}{p}$", fontsize=9.5)
ax[1].legend(frameon=False, fontsize=8.5, loc="lower right"); ax[1].set_xlabel("$t$")
for a in ax: a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("05-bloqueur.svg")
