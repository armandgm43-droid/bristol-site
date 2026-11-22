"""EANA2 ch. 1 — Repliement (aliasing) par sous-échantillonnage.
D'après le support [can, p. 53], recalculée : f_in = 1, f_samp = 1,2 f_in (< 2 f_in) ; signal reconstruit à |f_in - f_samp| = 0,2 f_in."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
GRIS_SIG, BLEU = "#9A9A9A", "#2B4C9B"
fin, fs = 1.0, 1.2
t = np.linspace(0, 10, 4000)
ts = np.arange(0, 10.001, 1 / fs)
fig, ax = plt.subplots(figsize=(8, 2.8))
ax.plot(t, np.sin(2 * np.pi * fin * t + 0.3), color=GRIS_SIG, lw=1.2, label=r"Signal d'entrée ($f_{in}$)")
ax.plot(t, np.sin(-2 * np.pi * (fs - fin) * t + 0.3), color=BLEU, lw=1.6, label=r"Signal reconstruit ($f_{samp} - f_{in}$)")
ax.plot(ts, np.sin(2 * np.pi * fin * ts + 0.3), "o", color=BLEU, ms=5, label=r"Échantillons ($f_{samp} = 1{,}2\,f_{in}$)")
ax.set_xlabel(r"Temps (en périodes $1/f_{in}$)"); ax.set_ylabel("Amplitude")
ax.set_ylim(-1.3, 1.8); ax.set_xlim(0, 10)
ax.legend(loc="upper center", ncol=3, fontsize=8, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("01-repliement.svg")
