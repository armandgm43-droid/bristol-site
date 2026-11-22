"""AUTO1 ch. 2 — Relation boucle ouverte / boucle fermée : |beta(jw)| et |H(jw)|.
D'après le support [cours-v03, p. 29], recalculée sur l'exemple du TD 1 (C0 = 0,023, M_phi = 60°).
Régénérer : python 02-bo-bf-rapidite.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
C0 = 0.023
w = np.logspace(-0.5, 2.7, 4000); p = 1j * w
beta = C0 * 150 * (1 + p / 400) / ((1 + p / 10) * (1 + p / 40) * (1 + p / 60))
H = beta / (1 + beta)
gb, gh = 20 * np.log10(abs(beta)), 20 * np.log10(abs(H))
wu = w[np.argmin(abs(gb))]; k = np.argmax(gh); wr, Q = w[k], gh[k] - gh[0]
w6 = w[np.where(gh < -6)[0][0]]
print(f"wu = {wu:.1f}, wr = {wr:.1f}, Q (rel. au gain statique) = {Q:.2f} dB, |H(0)| = {gh[0]:.2f} dB, |H(jwu)| = {gh[np.argmin(abs(gb))]:.2f} dB, w(-6 dB) = {w6:.1f}")
fig, ax = plt.subplots(figsize=(6.8, 3.6))
ax.semilogx(w, gb, color=GRIS, lw=1.4, label=r"boucle ouverte $|\beta(j\omega)|_\mathrm{dB}$")
ax.semilogx(w, gh, color=BLEU, lw=1.8, label=r"boucle fermée $|H(j\omega)|_\mathrm{dB}$")
ax.axhline(0, color="black", lw=0.7); ax.axhline(-6, color=ROUGE, lw=0.8, ls=":")
ax.axvline(wu, color=GRIS, ls="--", lw=1); ax.axvline(wr, color=BLEU, ls=":", lw=1)
ax.text(wu * 1.05, 8, f"$\\omega_u$ = {wu:.1f}", fontsize=8.5); ax.text(wr * 0.6, 8, f"$\\omega_r$ = {wr:.1f}", fontsize=8.5, color=BLEU)
ax.text(1.0, -5.3, "−6 dB", color=ROUGE, fontsize=8.5)
ax.set_ylim(-30, 15); ax.set_xlabel(r"$\omega$ (rad/s)"); ax.set_ylabel("gain (dB)")
ax.grid(True, which="both", lw=0.3, alpha=0.5); ax.spines[["top", "right"]].set_visible(False); ax.legend(fontsize=8.5, loc="lower left")
fig.tight_layout(); fig.savefig("02-bo-bf-rapidite.svg")
