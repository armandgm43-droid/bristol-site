"""EAEP1 ch. 3 — Mise en conduction d'un MOSFET sur charge inductive, courant de grille constant.
D'après le support [cours, p. 72], reconstruite (allures idéalisées, grandeurs normalisées) :
phase 1 : v_GS monte jusqu'à V_T ; phase 2 : i_D monte jusqu'à I_0 ; phase 3 : plateau, v_DS chute ;
phase 4 : v_GS monte jusqu'à V_GM."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, VERT, GRIS = "#1F3C99", "#2E9E3E", "#7E889B"
VT, Vp, VGM, I0, UDC = 0.30, 0.45, 1.0, 1.0, 1.0
t1, t2, t3, t4 = 1.0, 1.5, 3.0, 4.6
t = np.linspace(0, 5.5, 3000)
vgs = np.interp(t, [0, t1, t2, t3, t4, 5.5], [0, VT, Vp, Vp, VGM, VGM])
iD = np.interp(t, [0, t1, t2, 5.5], [0, 0, I0, I0])
vds = np.interp(t, [0, t2, t3, 5.5], [UDC, UDC, 0.05, 0.03])
fig, ax = plt.subplots(2, 1, figsize=(6.5, 4.8), sharex=True)
ax[0].plot(t, vds, color=BLEU, lw=2, label="$v_{DS}$"); ax[0].plot(t, iD, color="#555555", lw=1.4, label="$i_D$")
ax[0].legend(frameon=False, loc="center right"); ax[0].set_yticks([0, 1]); ax[0].set_yticklabels(["0", "$U_{DC}$ / $I_0$"])
ax[1].plot(t, vgs, color=VERT, lw=2)
for y, s in [(VT, "$V_T$"), (Vp, "$V_{plateau}$"), (VGM, "$V_{GM}$")]:
    ax[1].axhline(y, color=GRIS, ls=":", lw=0.9); ax[1].text(5.55, y, s, va="center", fontsize=9)
for k, (a, b) in enumerate([(0, t1), (t1, t2), (t2, t3), (t3, t4)], 1):
    ax[1].text((a + b) / 2, -0.17, str(k), ha="center", fontsize=10,
               bbox=dict(boxstyle="circle", fc="white", ec="k", lw=0.6))
    for x in (a, b):
        for a_ in ax: a_.axvline(x, color=GRIS, lw=0.5, ls="--")
ax[1].set_ylim(-0.3, 1.15); ax[1].set_ylabel("$v_{GS}$"); ax[1].set_yticks([])
ax[1].set_xlabel("$t$ (courant de grille $I_{GM}$ constant)"); ax[1].set_xticks([])
for a_ in ax: a_.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("03-commutation-mosfet.svg")
