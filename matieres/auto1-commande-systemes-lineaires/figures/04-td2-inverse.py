"""AUTO1 ch. 4 — TD 2, transformée en z inverse, exemple 2 : S(z) = z^2 / ((z - 1)(z^2 - 0,4 z + 0,1)).
Séquence s[mT] par l'équation récurrente (points) et par l'expression du corrigé d'un ancien élève
s[mT] = 1,43 [1 + 1,08 (0,316)^m sin(0,886 m - 1,956)] u[(m-1)T] (croix) [corrige-2023-td2, p. 2-3].
Calcul de Claude (complément). Régénérer : python 04-td2-inverse.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
N = 13
# S(z) = z^2 / (z^3 - 1,4 z^2 + 0,5 z - 0,1)  =>  s[m] = 1,4 s[m-1] - 0,5 s[m-2] + 0,1 s[m-3] + delta[m-1]
s = np.zeros(N)
for k in range(N):
    s[k] = (1.4 * s[k - 1] if k >= 1 else 0) - (0.5 * s[k - 2] if k >= 2 else 0) + (0.1 * s[k - 3] if k >= 3 else 0) + (1.0 if k == 1 else 0)
m = np.arange(N)
c = np.where(m >= 1, 1.43 * (1 + 1.08 * 0.316 ** m * np.sin(0.886 * m - 1.956)), 0)
print("récurrence :", np.round(s, 4)); print("expression :", np.round(c, 4)); print("valeur finale 1/0,7 =", 1 / 0.7)
fig, ax = plt.subplots(figsize=(7.6, 3.0))
ax.stem(m, s, linefmt=BLEU, markerfmt="o", basefmt=" ", label="équation récurrente")
ax.plot(m, c, "x", color=ROUGE, ms=8, label="expression du corrigé")
ax.axhline(1 / 0.7, color=GRIS, ls="--", lw=1); ax.text(N - 0.5, 1 / 0.7 + 0.04, "$1/0{,}7 = 1{,}43$", ha="right", color="#5B6170", fontsize=9)
ax.set_xlabel("$m$"); ax.set_ylabel("$s[mT]$"); ax.set_ylim(0, 1.75)
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=9, loc="lower right")
fig.tight_layout(); fig.savefig("04-td2-inverse.svg")
