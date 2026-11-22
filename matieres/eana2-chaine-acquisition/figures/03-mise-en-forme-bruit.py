"""EANA2 ch. 3 — DSP du bruit de quantification : CAN de Nyquist, suréchantillonnage seul et
suréchantillonnage avec mise en forme du bruit du 1er ordre (modulateur sigma-delta).
Convention OSR = fs/(2 f0), bande utile [0, f0] (bloc av-osr-definition).
D'après le support [can, p. 127] (allures), recalculée par Claude : bruit blanc de puissance q²/12
réparti sur [0, fs/2] ; mise en forme |1 - z^-1|² = 4 sin²(pi f / fs). OSR = 8."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
OSR = 8
f = np.linspace(1e-4, 0.5, 2000)          # en fs (sur-échantillonné)
dsp_os = np.ones_like(f)                  # niveau de référence : q²/12 / (fs/2)
dsp_sd = 4 * np.sin(np.pi * f)**2
f0s2 = 0.5 / OSR                          # bord de bande f0 = fs / (2 OSR)
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(f, dsp_os, color=BLEU, lw=1.6, label="Suréchantillonnage seul")
ax.plot(f, dsp_sd, color=ROUGE, lw=1.6, label="Suréchantillonnage + mise en forme (1er ordre)")
ax.axvspan(0, f0s2, color=GRIS, alpha=0.2)
ax.axvline(f0s2, color=GRIS, ls="--", lw=1); ax.text(f0s2 + 0.005, 2.6, r"$f_0$ (filtre numérique)", fontsize=8, color="#555")
ax.set_xticks([0, f0s2, 0.25, 0.5]); ax.set_xticklabels(["0", r"$f_0$", r"$f_s/4$", r"$f_s/2 = OSR\cdot f_0$"])
ax.set_ylabel("DSP du bruit de quantification\n(unité : niveau sans mise en forme)", fontsize=8.5)
ax.set_xlabel("Fréquence"); ax.set_xlim(0, 0.5); ax.set_ylim(0, 4.3)
ax.legend(fontsize=8, frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("03-mise-en-forme-bruit.svg")
# puissances dans la bande utile, relatives au bruit total q²/12
p_os = f0s2 / 0.5
ff = np.linspace(0, f0s2, 20001); p_sd = np.trapezoid(4 * np.sin(np.pi * ff)**2, ff) / 0.5
print(f"OSR={OSR}: bruit dans la bande, OS seul = {p_os:.4f} ({10*np.log10(p_os):.1f} dB), SD 1er ordre = {p_sd:.5f} ({10*np.log10(p_sd):.1f} dB)")
