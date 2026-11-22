"""EAEP1 ch. 7 — Onduleur triphasé, commande 180° : v_AM, v_BM, v_NM, v_AN, u_AB (en unités de U_dc).
D'après le support [cours, p. 140], recalculée (charge résistive équilibrée)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, CLAIR = "#1F4E9E", "#29A3DA"
th = np.linspace(0, 360, 3601, endpoint=False)
vAM = (th % 360 < 180).astype(float)
vBM = ((th - 120) % 360 < 180).astype(float)
vCM = ((th - 240) % 360 < 180).astype(float)
vNM = (vAM + vBM + vCM) / 3
vAN = vAM - vNM; uAB = vAM - vBM
fig, ax = plt.subplots(5, 1, figsize=(6.5, 6.4), sharex=True)
for a, y, lab, c in [(ax[0], vAM, "$v_{AM}$", BLEU), (ax[1], vBM, "$v_{BM}$", BLEU), (ax[2], vNM, "$v_{NM}$", BLEU),
                     (ax[3], vAN, "$v_{AN}$", CLAIR), (ax[4], uAB, "$u_{AB}$", CLAIR)]:
    a.plot(th, y, color=c, lw=1.8); a.set_ylabel(lab); a.axhline(0, color="k", lw=0.5)
    a.spines[["top", "right"]].set_visible(False)
ax[2].set_yticks([0, 1/3, 2/3]); ax[2].set_yticklabels(["0", "$U_{dc}/3$", "$2U_{dc}/3$"])
ax[3].set_yticks([-2/3, -1/3, 1/3, 2/3]); ax[3].set_yticklabels(["$-2U_{dc}/3$", "", "", "$2U_{dc}/3$"])
ax[4].set_yticks([-1, 0, 1]); ax[4].set_yticklabels(["$-U_{dc}$", "0", "$U_{dc}$"])
for a in ax[:2]: a.set_yticks([0, 1]); a.set_yticklabels(["0", "$U_{dc}$"])
ax[4].set_xticks(range(0, 361, 60)); ax[4].set_xlabel(r"$\theta$ (°)")
fig.tight_layout(); fig.savefig("07-triphase-180.svg")
