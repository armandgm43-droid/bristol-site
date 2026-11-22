"""EANA2 ch. 3 — Tension de sortie de l'intégrateur d'un CAN à double rampe pour trois tensions d'entrée.
D'après le support [can, p. 101], recalculée (valeur absolue de la sortie, T_load = 1, V_ref = 1,
V_in = 0,3 ; 0,6 ; 0,9 V_ref ; constante de temps R1 C1 = 1)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
couleurs = ["#2B4C9B", "#2E7D32", "#B23A3A"]
T, vref = 1.0, 1.0
fig, ax = plt.subplots(figsize=(7, 3.2))
for vin, c in zip([0.3, 0.6, 0.9], couleurs):
    dT = vin / vref * T
    ax.plot([0, T, T + dT], [0, vin * T, 0], color=c, lw=1.8, label=rf"$V_{{in}} = {str(vin).replace('.', '{,}')}\,V_{{ref}}$ : $\Delta T = {str(dT).replace('.', '{,}')}\,T_{{load}}$")
ax.axvline(T, color="#7E889B", ls="--", lw=1)
ax.text(T / 2, 0.95, "Phase 1 : pente $\\propto V_{in}$", ha="center", fontsize=9)
ax.text(T + 0.5, 0.95, "Phase 2 : pente constante $\\propto V_{ref}$", ha="center", fontsize=9)
ax.set_xticks([0, T, 2 * T]); ax.set_xticklabels(["0", r"$T_{load}$", r"$2T_{load}$"])
ax.set_yticks([]); ax.set_ylabel(r"$|V_{out}|$ (intégrateur)"); ax.set_xlabel("Temps")
ax.set_ylim(0, 1.05); ax.set_xlim(0, 2.05)
ax.legend(fontsize=8, frameon=False, loc="center right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("03-double-rampe.svg")
