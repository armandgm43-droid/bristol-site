"""EANA2 ch. 5 — Contributions au bruit de sortie (DSP) de l'amplificateur inverseur du TD (exercice 3)
en fonction du gain |A_v1| = R2/R1, avec R1 = 1 kΩ, T = 300 K. Calcul de Claude (Complément) ;
e_n = 3 nV/√Hz pris comme ordre de grandeur (OPA227, [bruit, p. 37] : e_n² ≈ 9e-18 V²/Hz)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, VERT, ROUGE, NOIR = "#2B4C9B", "#2E7D32", "#B23A3A", "#222222"
k4T, R1, en2 = 1.656e-20, 1e3, 9e-18
G = np.logspace(0, 3, 300); R2 = G * R1
c_R1 = k4T * R1 * G**2
c_R2 = k4T * R2
c_en = en2 * (1 + G)**2
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.loglog(G, c_R1, color=BLEU, lw=1.6, label=r"$R_1$ : $4kTR_1\,(R_2/R_1)^2$")
ax.loglog(G, c_R2, color=VERT, lw=1.6, label=r"$R_2$ : $4kTR_2$")
ax.loglog(G, c_en, color=ROUGE, lw=1.6, label=r"AOP : $e_n^2\,(1 + R_2/R_1)^2$")
ax.loglog(G, c_R1 + c_R2 + c_en, color=NOIR, lw=2, ls="--", label="Total")
ax.set_xlabel(r"Gain $|A_{v1}| = R_2/R_1$ ($R_1 = 1$ k$\Omega$)"); ax.set_ylabel(r"DSP en sortie (V$^2$/Hz)")
ax.legend(fontsize=8, frameon=False); ax.grid(alpha=0.3, which="both")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("05-td-ao-contributions.svg")
