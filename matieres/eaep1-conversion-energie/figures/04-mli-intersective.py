"""EAEP1 ch. 4 — MLI intersective : commande Uc lentement variable, dent de scie 0-10 V.
D'après le support [cours, p. 83], recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, VERT = "#1F77B4", "#E07B24", "#2E7D32"
t = np.linspace(0, 10, 20001)
dds = 10 * (t % 1)
uc = 5 + 3.5 * np.sin(2 * np.pi * t / 10)
pwm = (uc > dds).astype(float)
fig, ax = plt.subplots(2, 1, figsize=(6.5, 4), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
ax[0].plot(t, dds, color=BLEU, lw=1, label="porteuse $U_{dds}$")
ax[0].plot(t, uc, color=ORANGE, lw=2, label="commande $U_c$")
ax[0].legend(loc="upper right", frameon=False, fontsize=8.5, ncol=2); ax[0].set_ylabel("V"); ax[0].set_ylim(0, 12)
ax[1].plot(t, pwm, color=VERT, lw=1.3); ax[1].set_yticks([0, 1]); ax[1].set_yticklabels(["L", "H"])
ax[1].set_ylabel("PWM"); ax[1].set_xlabel("$t / T_{découpage}$")
for a in ax: a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("04-mli-intersective.svg")
