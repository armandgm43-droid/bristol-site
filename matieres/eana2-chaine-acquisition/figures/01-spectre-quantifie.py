"""EANA2 ch. 1 — Spectre d'une sinusoïde quantifiée par un CAN idéal N bits (simulation Claude, Complément).
Illustre SNR, SNDR, SFDR et ENOB [can, p. 48-52]. N = 6 bits, sinusoïde pleine échelle, f_in cohérente
(nombre entier et premier de périodes dans la fenêtre FFT), pas de fenêtrage."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
VERT, ROUGE = "#2E7D32", "#B23A3A"
N, M, cycles = 6, 4096, 131           # bits, points FFT, périodes du signal dans la fenêtre
n = np.arange(M)
x = np.sin(2 * np.pi * cycles * n / M)                 # pleine échelle [-1, 1]
q = 2 / 2**N
xq = q * (np.floor(x / q) + 0.5)                      # quantificateur idéal à mi-marche
xq = np.clip(xq, -1 + q / 2, 1 - q / 2)
X = np.fft.rfft(xq) / (M / 2)
P = np.abs(X)**2 / 2; P[0] = 0                        # puissances (composante continue retirée)
Ps = P[cycles]
Pnd = P.sum() - Ps
sndr = 10 * np.log10(Ps / Pnd)
enob = (sndr - 1.76) / 6.02
spur = np.max(np.delete(P, cycles)[1:])
sfdr = 10 * np.log10(Ps / spur)
f = np.arange(len(P)) / M
PdB = 10 * np.log10(np.maximum(P, 1e-30) / Ps)
fig, ax = plt.subplots(figsize=(8, 3.2))
ax.vlines(f, -140, PdB, color=VERT, lw=0.6)
ax.plot(f[cycles], 0, "o", color=ROUGE, ms=5)
ax.set_ylim(-110, 5); ax.set_xlim(0, 0.5)
ax.set_xlabel(r"Fréquence (en $f_{sampling}$)"); ax.set_ylabel("Puissance relative (dB)")
ax.axhline(-sfdr, color="#7E889B", ls="--", lw=0.9)
ax.annotate("", (0.42, -sfdr), (0.42, 0), arrowprops=dict(arrowstyle="<->", lw=0.9))
ax.text(0.425, -sfdr / 2, f"SFDR ≈ {sfdr:.0f} dB", fontsize=8, va="center")
fr = lambda x, d: f"{x:.{d}f}".replace(".", ",")
ax.text(0.20, -8, f"N = {N} bits : SNDR ≈ {fr(sndr, 1)} dB ; ENOB ≈ {fr(enob, 2)}\n(théorie : 6,02N + 1,76 = {fr(6.02*N+1.76, 1)} dB)", fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("01-spectre-quantifie.svg")
print(f"SNDR={sndr:.2f} dB ENOB={enob:.3f} SFDR={sfdr:.1f} dB")
