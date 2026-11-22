"""EAEP1 ch. 5 — Cellule de commutation idéalisée : v_K, i_K et puissance instantanée.
D'après le support [cours, p. 98], recalculée (commutations linéaires sur charge inductive, grandeurs normalisées ;
temps de commutation exagérés pour la lisibilité)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, ROUGE, GRIS = "#1F77B4", "#E07B24", "#C0392B", "#7E889B"
U, I, von, ton, toff, aT, T = 1.0, 1.0, 0.06, 0.06, 0.08, 0.45, 1.0
t = np.linspace(0, 2 * T, 8001); x = t % T
# charge inductive : à la fermeture, i monte d'abord sous v = U, puis v chute à i = I0 ;
# à l'ouverture, v remonte d'abord à i = I0, puis i chute sous v = U (pic de puissance U I0).
v = np.interp(x, [0, ton / 2, ton, aT, aT + toff / 2, aT + toff, T], [U, U, von, von, U, U, U])
i = np.interp(x, [0, ton / 2, ton, aT, aT + toff / 2, aT + toff, T], [0, I, I, I, I, 0, 0])
p = v * i
fig, ax = plt.subplots(2, 1, figsize=(6.5, 4.4), sharex=True)
ax[0].plot(t, v, color=BLEU, label="$v_K$"); ax[0].plot(t, i, color=ORANGE, label="$i_K$")
ax[0].legend(frameon=False, ncol=2, loc="upper right"); ax[0].set_yticks([0, 1]); ax[0].set_yticklabels(["0", "$U_{dc}$, $I_0$"])
ax[1].plot(t, p, color=ROUGE); ax[1].fill_between(t, p, color=ROUGE, alpha=0.15)
ax[1].text(0.07, 0.75, "$E_{swON}$", fontsize=9); ax[1].text(aT + 0.09, 0.75, "$E_{swOFF}$", fontsize=9)
ax[1].text(0.15, von + 0.04, r"$v_{KON} I_0$ pendant $t_{ON} \cong \alpha T$", fontsize=9, color=GRIS)
ax[1].set_yticks([0, U * I]); ax[1].set_yticklabels(["0", "$U_{dc}I_0$"]); ax[1].set_ylabel("$p_K = v_K i_K$")
ax[1].set_xticks([0, aT, T, 2 * T]); ax[1].set_xticklabels(["0", r"$\alpha T$", "$T$", "$2T$"])
for a in ax: a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("05-pertes-commutation.svg")
