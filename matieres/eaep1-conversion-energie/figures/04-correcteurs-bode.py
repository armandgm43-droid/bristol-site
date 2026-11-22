"""EAEP1 ch. 4 — Bode des trois correcteurs du support (valeurs illustratives choisies par Claude).
D'après le support [cours, p. 89], recalculés :
K1 = (1+R2C2s)(1+R1C1s)/(R1C2s) ; K2 = R2(1+R1C1s)/R1 ; K3 = R2/(R1(1+R2C2s))."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU = "#1F77B4"
w = np.logspace(1, 7, 600); s = 1j * w
R1, R2, C1, C2 = 1e3, 10e3, 10e-9, 100e-9      # 1/R2C2 = 1e3, 1/R1C1 = 1e5 rad/s
K = [(1 + R2 * C2 * s) * (1 + R1 * C1 * s) / (R1 * C2 * s),
     R2 * (1 + R1 * C1 * s) / R1,
     R2 / (R1 * (1 + R2 * C2 * s))]
titres = ["$(1+R_2C_2s)(1+R_1C_1s)/(R_1C_2s)$", "$R_2(1+R_1C_1s)/R_1$", "$R_2/(R_1(1+R_2C_2s))$"]
fig, ax = plt.subplots(2, 3, figsize=(10, 4.6), sharex=True)
for j in range(3):
    ax[0, j].semilogx(w, 20 * np.log10(abs(K[j])), color=BLEU); ax[0, j].set_title(titres[j], fontsize=9)
    ax[1, j].semilogx(w, np.degrees(np.angle(K[j])), color=BLEU)
    ax[0, j].axhline(20, color="#7E889B", ls=":", lw=0.8)
    ax[1, j].set_xlabel(r"$\omega$ (rad/s)")
    for a in ax[:, j]: a.grid(alpha=0.3, which="both")
ax[0, 0].set_ylabel("|K| (dB)"); ax[1, 0].set_ylabel("phase (°)")
fig.text(0.5, 0.005, r"$R_1 = 1$ k$\Omega$, $R_2 = 10$ k$\Omega$ ($20\log(R_2/R_1) = 20$ dB), $1/R_2C_2 = 10^3$ rad/s, $1/R_1C_1 = 10^5$ rad/s",
         ha="center", fontsize=8.5, color="#555555")
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig("04-correcteurs-bode.svg")
