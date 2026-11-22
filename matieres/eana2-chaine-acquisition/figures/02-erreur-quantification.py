"""EANA2 ch. 2 — Erreur de quantification d'un CAN idéal 3 bits pour une rampe d'entrée.
D'après le support [can, p. 55-56], recalculée (Vref = 1). Erreur tracée comme sur le support :
valeur analogique du code moins entrée (en V_LSB)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
ROUGE, BLEU, GRIS = "#B23A3A", "#2B4C9B", "#7E889B"
N = 3; q = 1 / 2**N
v = np.linspace(0, 7.5 * q, 4001)
c1 = np.floor(v / q); c2 = np.floor(v / q + 0.5)
fig, ax = plt.subplots(2, 2, figsize=(9, 4.6), sharex=True, gridspec_kw={"height_ratios": [2.2, 1]})
for j, (c, col, titre) in enumerate([(c1, ROUGE, r"Sans décalage : $0 \leq |\varepsilon| < V_{LSB}$ (p. 55)"),
                                      (c2, BLEU, r"Décalage de $V_{LSB}/2$ : $|\varepsilon| \leq V_{LSB}/2$ (p. 56)")]):
    a = ax[0, j]
    a.plot(v, c, color=col, lw=2, drawstyle="steps-post")
    a.plot(v, v / q, color=GRIS, ls="--", lw=1)
    a.set_title(titre, fontsize=9.5)
    a.set_yticks(range(8)); a.set_yticklabels([format(k, "03b") for k in range(8)], fontsize=8)
    a.grid(alpha=0.3); a.spines[["top", "right"]].set_visible(False)
    e = ax[1, j]
    e.plot(v, c - v / q, color=col, lw=1.4)
    e.axhline(0, color="k", lw=0.6)
    e.set_yticks([-1, -0.5, 0, 0.5]); e.set_yticklabels([r"$-V_{LSB}$", r"$-V_{LSB}/2$", "0", r"$V_{LSB}/2$"], fontsize=8)
    e.set_ylim(-1.15, 0.7); e.grid(alpha=0.3); e.spines[["top", "right"]].set_visible(False)
    e.set_xticks([k * q for k in range(8)]); e.set_xticklabels(["0"] + [f"{k}/8" for k in range(1, 8)], fontsize=8)
    e.set_xlabel(r"$V_{in}$ (en $V_{ref}$)")
ax[0, 0].set_ylabel(r"$D_{out}$"); ax[1, 0].set_ylabel(r"$\varepsilon$")
fig.tight_layout(); fig.savefig("02-erreur-quantification.svg")
