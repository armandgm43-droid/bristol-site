"""EANA2 ch. 4 — DSP d'un bruit blanc, d'un bruit en 1/f et de leur somme (échelles logarithmiques).
D'après le support [bruit, p. 23, 28 et 29] (allures), recalculée par Claude : bruit blanc 4kTR pour
R = 10 kΩ à 300 K ; bruit en 1/f de coefficient k_v choisi pour une fréquence de coin de 1 kHz (illustratif)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROSE, NOIR, GRIS = "#2B4C9B", "#C2185B", "#222222", "#7E889B"
f = np.logspace(-1, 6, 600)
blanc = 1.656e-20 * 1e4 * np.ones_like(f)     # 4kTR, V²/Hz
fc = 1e3; kv = blanc[0] * fc
rose = kv / f
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.loglog(f, blanc, color=BLEU, lw=1.5, label=r"Bruit blanc (thermique) : $4kTR$")
ax.loglog(f, rose, color=ROSE, lw=1.5, label=r"Bruit rose : $k_v/f$ ($-10$ dB/déc)")
ax.loglog(f, blanc + rose, color=NOIR, lw=2.2, ls=(0, (6, 2)), label="Somme (sources non corrélées)")
ax.axvline(fc, color=GRIS, ls="--", lw=1); ax.text(fc * 1.2, 2e-14, "fréquence de coin\n(ici 1 kHz)", fontsize=8, color="#555")
ax.set_xlabel("Fréquence (Hz)"); ax.set_ylabel(r"DSP (V$^2$/Hz)")
ax.set_ylim(1e-17, 1e-11); ax.legend(fontsize=8, frameon=False, loc="upper right")
ax.grid(alpha=0.3, which="both"); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("04-types-bruit.svg")
