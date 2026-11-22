"""EAEP1 ch. 2 — Buck en conduction continue (alpha = 0,4), valeurs normalisées.
D'après le support [cours, p. 20], recalculée : Ue = 1, Us = alpha Ue, L F = 1, Is = 0,4."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, GRIS = "#1F77B4", "#E07B24", "#7E889B"
a, Ue, LF, Is = 0.4, 1.0, 1.0, 0.4
Us = a * Ue; dI = a * (1 - a) * Ue / LF
Imin, Imax = Is - dI / 2, Is + dI / 2
t = np.linspace(0, 2, 4001); x = t % 1; on = x < a
iL = np.where(on, Imin + (Ue - Us) / LF * x, Imax - Us / LF * (x - a))
u = np.where(on, Ue, 0.0)
fig, ax = plt.subplots(4, 1, figsize=(6.5, 6), sharex=True)
ax[0].plot(t, u, color=BLEU); ax[0].axhline(Us, color=GRIS, ls="--"); ax[0].set_ylabel("$u$")
ax[0].text(2.02, Us, r"$U_s=\alpha U_e$", color=GRIS, va="center", fontsize=8.5)
ax[1].plot(t, iL, color=ORANGE); ax[1].set_ylabel("$i_L = i_s$")
ax[1].axhline(Is, color=GRIS, ls="--", lw=1)
ax[1].annotate("", xy=(1 + a, Imax), xytext=(1 + a, Imin), arrowprops=dict(arrowstyle="<->", color=GRIS))
ax[1].text(1 + a + 0.03, Is, r"$\Delta I$", color=GRIS)
ax[2].plot(t, np.where(on, iL, 0), color=ORANGE, label="$i_{Tr} = i_e$")
ax[2].plot(t, np.where(on, 0, iL), color=BLEU, ls="--", label="$i_D$")
ax[2].legend(loc="upper right", fontsize=8, ncol=2, frameon=False); ax[2].set_ylabel("courants")
ax[3].plot(t, np.where(on, 0, Ue), color=BLEU); ax[3].set_ylabel("$v_{Tr}$")
for a_ in ax: a_.spines[["top", "right"]].set_visible(False)
ax[-1].set_xticks([0, a, 1, 1 + a, 2]); ax[-1].set_xticklabels(["0", r"$\alpha T$", "$T$", "", "$2T$"])
fig.tight_layout(); fig.savefig("02-buck-chronogrammes.svg")
