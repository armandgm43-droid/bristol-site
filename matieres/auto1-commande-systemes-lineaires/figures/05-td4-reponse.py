"""AUTO1 ch. 5 — TD 4 (boucle de commande, G(p) = 2/(p(1 + 0,1 p)), T = 0,1 s) : réponse indicielle de
H(z) = 2(1 - e^-1) z / (z^2 + (1 - 3e^-1) z + e^-1) par l'équation récurrente (points) et valeurs du corrigé
d'un ancien élève [corrige-2023-td4, p. 3] (croix). Calcul de Claude (complément). Régénérer : python 05-td4-reponse.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
e1 = np.exp(-1); b1 = 1 - 3 * e1; N0 = 2 * (1 - e1)
N = 13; y = np.zeros(N)
for k in range(N):
    y[k] = (-b1 * y[k - 1] if k >= 1 else 0) - (e1 * y[k - 2] if k >= 2 else 0) + (N0 if k >= 1 else 0)
print("s[mT] =", np.round(y, 3))
cor = {0: 0, 1: 1.26, 2: 1.37, 3: 0.95, 4: 0.86}
fig, ax = plt.subplots(figsize=(7.6, 3.0))
ax.stem(np.arange(N), y, linefmt=BLEU, markerfmt="o", basefmt=" ", label="équation récurrente (Claude)")
ax.plot(list(cor), list(cor.values()), "x", color=ROUGE, ms=8, label="tableau du corrigé")
ax.axhline(1, color=GRIS, ls="--", lw=1)
ax.set_xlabel("$m$ ($t = m \\times 0{,}1$ s)"); ax.set_ylabel("$s[mT]$"); ax.set_ylim(0, 1.6)
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=9, loc="lower right")
fig.tight_layout(); fig.savefig("05-td4-reponse.svg")
