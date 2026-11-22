"""EAEP1 ch. 1 — Alimentation à découpage de l'exemple (Ue = 20 V, R = 1 ohm, alpha = 0,5).
D'après le support [cours, p. 11], redessinée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, VERT, GRIS = "#1F77B4", "#E07B24", "#2E7D32", "#7E889B"
a, Ue, R = 0.5, 20.0, 1.0
t = np.linspace(0, 2, 4001)
k = ((t % 1) < a).astype(float)
us = Ue * k; i = us / R; p = us * i
fig, ax = plt.subplots(4, 1, figsize=(6.5, 5.6), sharex=True)
data = [(k, "commande", VERT, None), (us, "$u_s$ (V)", BLEU, us.mean()),
        (i, "$i_s$ (A)", ORANGE, i.mean()), (p, "$p_s = u_s i_s$ (W)", BLEU, p.mean())]
for a_, (y, lab, c, m) in zip(ax, data):
    a_.plot(t, y, color=c, lw=1.6)
    if m is not None:
        a_.axhline(m, color=GRIS, ls="--", lw=1.2)
        a_.text(2.02, m, f"moy. {m:.0f}", color=GRIS, va="center", fontsize=8.5)
    a_.set_ylabel(lab); a_.spines[["top", "right"]].set_visible(False)
ax[0].set_yticks([0, 1]); ax[0].set_yticklabels(["bloqué", "saturé"])
ax[-1].set_xticks([0, a, 1, 1 + a, 2]); ax[-1].set_xticklabels(["0", r"$\alpha T$", "$T$", r"$T+\alpha T$", "$2T$"])
fig.tight_layout(); fig.savefig("01-lineaire-decoupage.svg")
