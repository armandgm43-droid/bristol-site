"""EANA2 ch. 4 — Bande équivalente de bruit d'un filtre RC du 1er ordre (R = 1 kΩ, C = 0,159 µF).
D'après le support [bruit, p. 17-18], recalculée : |G(f)|² = 1/(1 + (f/f_-3dB)²), f_-3dB ≈ 1 kHz ;
rectangle de même aire, B_noise = (pi/2) f_-3dB ≈ 1,57 kHz."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, GRIS = "#2B4C9B", "#7E889B"
R, C = 1e3, 0.159e-6
fc = 1 / (2 * np.pi * R * C); Bn = np.pi / 2 * fc
f = np.linspace(0, 8e3, 3000)
G2 = 1 / (1 + (f / fc)**2)
fig, ax = plt.subplots(figsize=(7, 3.0))
ax.fill_between(f, G2, color=BLEU, alpha=0.25)
ax.plot(f, G2, color=BLEU, lw=1.8, label=r"$|G(f)|^2$ du filtre RC")
ax.plot([0, Bn, Bn], [1, 1, 0], color=GRIS, ls="--", lw=1.5, label=rf"Rectangle de même aire : $B_{{noise}} \approx {Bn/1e3:.2f}$ kHz".replace(".", "{,}"))
ax.axvline(fc, color="#999", lw=0.8, ls=":"); ax.text(fc * 1.03, 0.55, rf"$f_{{-3dB}} \approx {fc:.0f}$ Hz", fontsize=8)
ax.set_xlabel("Fréquence (Hz)"); ax.set_ylabel(r"$|G(f)|^2$")
ax.set_xlim(0, 8e3); ax.set_ylim(0, 1.15); ax.legend(fontsize=8, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("04-bande-equivalente.svg")
print(f"fc={fc:.1f} Hz Bn={Bn:.1f} Hz")
