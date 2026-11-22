"""AUTO1 ch. 4 — Choix de la fréquence d'échantillonnage : gain asymptotique d'un procédé (cassures f_c1, f_c2)
et plage 10 x (10 f_c) <= f_e <= 100 x (10 f_c) de la règle des notes.
D'après les notes externes [notes-2023-cours-ancien, p. 75], redessinée ; plages de f_e ajoutées par Claude
(en gris). Régénérer : python 04-choix-te.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
ROUGE, GRIS = "#B23A3A", "#7E889B"
f1, f2 = 1.0, 5.0
f = np.logspace(-1, 4, 600)
G = np.where(f < f1, 20.0, np.where(f < f2, 20 - 20 * np.log10(f / f1), 20 - 20 * np.log10(f2 / f1) - 40 * np.log10(f / f2)))
fig, ax = plt.subplots(figsize=(8.0, 3.2))
ax.semilogx(f, G, color=ROUGE, lw=1.6, label="gain asymptotique (dB)")
ax.axhline(0, color="black", lw=0.8)
for fc, nom in ((f1, "$f_{c1}$"), (f2, "$f_{c2}$")):
    ax.axvline(fc, color=ROUGE, lw=0.8, ls=":"); ax.text(fc, 24, nom, ha="center", color=ROUGE)
ax.axvspan(100 * f1, 1000 * f1, color=GRIS, alpha=0.20, lw=0)
ax.text(np.sqrt(1e5) * f1, -34, "$100\\,f_{c1} \\leq f_e \\leq 1000\\,f_{c1}$", ha="center", color="#5B6170", fontsize=9)
ax.axvspan(100 * f2, 1000 * f2, color=GRIS, alpha=0.10, lw=0, hatch="//", ec=GRIS)
ax.text(np.sqrt(1e5) * f2 * 1.4, 12, "plage à partir\nde $f_{c2}$", ha="center", color="#5B6170", fontsize=8.5)
ax.set_xlabel("fréquence $f$ (échelle relative, $f_{c1} = 1$)"); ax.set_ylabel("gain (dB)")
ax.set_ylim(-45, 30); ax.spines[["top", "right"]].set_visible(False); ax.legend(loc="lower left", fontsize=8.5, frameon=False)
fig.tight_layout(); fig.savefig("04-choix-te.svg")
