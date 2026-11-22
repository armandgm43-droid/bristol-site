"""AUTO1 ch. 3 — Diagramme de Bode de l'action dérivée (avance de phase) C_D(p) = (1 + p/wb)/(1 + p/wh),
centrée sur wu : wb = wu/sqrt(a), wh = wu sqrt(a). Exemple : phi_m = 45° (a = 5,83).
D'après le support [cours-v03, p. 49-52] et les notes externes [notes-2023-pd, p. 1], recalculée.
Régénérer : python 03-avance-phase.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
phim = 45.0; s = np.sin(np.radians(phim)); a = (1 + s) / (1 - s)
x = np.logspace(-2, 2, 3000); wb, wh = 1 / np.sqrt(a), np.sqrt(a)
CD = (1 + 1j * x / wb) / (1 + 1j * x / wh)
print(f"a = {a:.3f} ; 10 log a = {10*np.log10(a):.2f} dB ; 20 log a = {20*np.log10(a):.2f} dB ; max phase = {np.degrees(np.angle(CD)).max():.2f}°")
ga = np.where(x < wb, 0, np.where(x < wh, 20 * np.log10(x / wb), 20 * np.log10(a)))
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 5.2), sharex=True)
a1.semilogx(x, 20 * np.log10(abs(CD)), color=BLEU, lw=1.7); a1.semilogx(x, ga, color=GRIS, ls="--", lw=1.2)
a2.semilogx(x, np.degrees(np.angle(CD)), color=BLEU, lw=1.7)
for a_ in (a1, a2):
    for xv, lab in ((wb, r"$\omega_b$"), (1, r"$\omega_u$"), (wh, r"$\omega_h$")):
        a_.axvline(xv, color=GRIS, ls=":", lw=1)
    a_.grid(True, which="both", lw=0.3, alpha=0.4); a_.spines[["top", "right"]].set_visible(False)
for xv, lab in ((wb, r"$\omega_b = \omega_u/\sqrt{a}$"), (1, r"$\omega_u$"), (wh, r"$\omega_h = \omega_u\sqrt{a}$")):
    a2.text(xv * 1.06, 3, lab, fontsize=8.5)
a1.axhline(10 * np.log10(a), color=ROUGE, lw=0.8, ls=":"); a1.axhline(20 * np.log10(a), color=ROUGE, lw=0.8, ls=":")
a1.text(0.012, 10 * np.log10(a) + 0.6, r"$10\log a$ : $|C_D(j\omega_u)| = \sqrt{a}$", fontsize=8.5, color=ROUGE)
a1.text(0.012, 20 * np.log10(a) + 0.6, r"$20\log a$ : gain HF $= a$", fontsize=8.5, color=ROUGE)
a2.annotate("", (1, phim), (1, 0), arrowprops=dict(arrowstyle="<->", color=ROUGE, lw=1.2))
a2.text(1.15, phim / 2, r"$\phi_m$ = 45°", color=ROUGE, fontsize=9)
a1.set_ylabel("gain (dB)"); a2.set_ylabel("argument (°)"); a2.set_xlabel(r"$\omega/\omega_u$")
a1.set_ylim(-2, 19); a2.set_ylim(-3, 55)
fig.tight_layout(); fig.savefig("03-avance-phase.svg")
