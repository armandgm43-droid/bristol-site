"""EANA2 ch. 1 — Caractéristique de transfert d'un CAN idéal 3 bits, sans puis avec décalage de 1/2 LSB.
D'après le support [can, p. 42 et 46], redessinée (Vref = 1, N = 3)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
ROUGE, BLEU, GRIS = "#B23A3A", "#2B4C9B", "#7E889B"
N = 3; q = 1 / 2**N
v = np.linspace(0, 1, 4001)
code_sans = np.clip(np.floor(v / q), 0, 2**N - 1)          # transitions en k·q
code_avec = np.clip(np.floor(v / q + 0.5), 0, 2**N - 1)    # transitions en (k - 1/2)·q
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
for a, c, col, titre in [(ax[0], code_sans, ROUGE, "Sans décalage (p. 42)"),
                         (ax[1], code_avec, BLEU, "Avec décalage de $V_{LSB}/2$ (p. 46)")]:
    a.plot(v, c, color=col, lw=2, drawstyle="steps-post")
    a.plot(v, v / q - (0.5 if col == ROUGE else 0), color=GRIS, ls="--", lw=1)
    a.set_title(titre, fontsize=10)
    a.set_xticks([k * q for k in range(9)])
    a.set_xticklabels(["0"] + [f"{k}/8" for k in range(1, 8)] + ["1"], fontsize=8)
    a.set_xlabel(r"Entrée analogique $V_{in}$ (en $V_{ref}$)")
    a.set_xlim(0, 1.02); a.set_ylim(-0.3, 7.6); a.grid(alpha=0.3)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_yticks(range(8)); ax[0].set_yticklabels([format(k, "03b") for k in range(8)])
ax[0].set_ylabel(r"Sortie numérique $D_{out}$")
ax[0].annotate("", (3 * q, 2.5), (2 * q, 2.5), arrowprops=dict(arrowstyle="<->", lw=0.9))
ax[0].text(2.5 * q, 2.75, r"$\Delta V = V_{LSB}$", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig("01-caracteristique-ideale.svg")
