"""EAEP1 ch. 6 — |Z| du modèle ESR-ESL-C des condensateurs du bureau d'études PSIM [be, p. 2] :
électrolytiques 270 µF (120 mOhm, 4 nH) et 1500 µF (40 mOhm, 5 nH), céramique X7R 1 µF (120 mOhm, 1,9 nH).
Recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
f = np.logspace(2, 8, 1000); w = 2 * np.pi * f
cas = [("Électrolytique 270 µF", 270e-6, 0.120, 4e-9, "#1F77B4"),
       ("Électrolytique 1500 µF", 1500e-6, 0.040, 5e-9, "#E07B24"),
       ("Céramique X7R 1 µF", 1e-6, 0.120, 1.9e-9, "#2E7D32")]
fig, ax = plt.subplots(figsize=(6.5, 4))
for nom, C, esr, esl, c in cas:
    Z = esr + 1j * w * esl + 1 / (1j * w * C)
    f0 = 1 / (2 * np.pi * np.sqrt(esl * C))
    ax.loglog(f, abs(Z), color=c, label=f"{nom} ($F_0$ = {f0/1e3:.0f} kHz)")
ax.axvline(200e3, color="#7E889B", ls=":", lw=1); ax.text(210e3, 30, "200 kHz", color="#7E889B", fontsize=8.5)
ax.set_xlabel("fréquence (Hz)"); ax.set_ylabel(r"$|Z|$ ($\Omega$)"); ax.grid(alpha=0.3, which="both")
ax.legend(fontsize=8, frameon=False, loc="upper center")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("06-impedance-condensateurs.svg")
