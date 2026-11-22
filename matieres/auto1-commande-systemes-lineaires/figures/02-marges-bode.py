"""AUTO1 ch. 2 — Marges de phase et de gain lues dans le plan de Bode.
D'après le support [cours-v03, p. 27], recalculée sur l'exemple du TD 1 :
beta(p) = C0 G(p), G(p) = 150 (1 + p/400) / ((1 + p/10)(1 + p/40)(1 + p/60)), C0 = 0,023 (TD 1-1, q. 2).
Régénérer : python 02-marges-bode.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
C0 = 0.023
w = np.logspace(-1, 3, 4000)
gain = lambda w: 20 * np.log10(C0 * 150 * np.sqrt(1 + (w / 400) ** 2) / np.sqrt((1 + (w / 10) ** 2) * (1 + (w / 40) ** 2) * (1 + (w / 60) ** 2)))
phase = lambda w: np.degrees(np.arctan(w / 400) - np.arctan(w / 10) - np.arctan(w / 40) - np.arctan(w / 60))
def zero(f, a, b):
    for _ in range(80):
        m = np.sqrt(a * b)
        if f(a) * f(m) <= 0: b = m
        else: a = m
    return np.sqrt(a * b)
wu = zero(gain, 1, 100); w180 = zero(lambda x: phase(x) + 180, 10, 300)
Mphi = phase(wu) + 180; MG = -gain(w180)
print(f"wu = {wu:.2f} rad/s, M_phi = {Mphi:.1f}°, w_-180 = {w180:.2f} rad/s, MG = {MG:.1f} dB")
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.8, 5.4), sharex=True)
a1.semilogx(w, gain(w), color=BLEU, lw=1.6); a2.semilogx(w, phase(w), color=BLEU, lw=1.6)
a1.axhline(0, color="black", lw=0.7); a2.axhline(-180, color="black", lw=0.7)
for a in (a1, a2):
    a.axvline(wu, color=GRIS, ls="--", lw=1); a.axvline(w180, color=GRIS, ls="--", lw=1)
    a.grid(True, which="both", lw=0.3, alpha=0.5); a.spines[["top", "right"]].set_visible(False)
a1.annotate("", (w180, gain(w180)), (w180, 0), arrowprops=dict(arrowstyle="<->", color=ROUGE, lw=1.3))
a1.text(w180 * 1.08, gain(w180) / 2, f"$M_G$ = {MG:.1f} dB", color=ROUGE, fontsize=9)
a2.annotate("", (wu, phase(wu)), (wu, -180), arrowprops=dict(arrowstyle="<->", color=ROUGE, lw=1.3))
a2.text(wu * 0.45, -150, f"$M_\\varphi$ = {Mphi:.0f}°", color=ROUGE, fontsize=9)
a1.text(wu * 0.92, 4, f"$\\omega_u$ = {wu:.1f} rad/s", fontsize=8.5, ha="right")
a2.text(w180 * 1.08, -100, f"$\\omega_{{-180}}$ = {w180:.1f} rad/s", fontsize=8.5)
a1.set_ylabel(r"$|\beta(j\omega)|_\mathrm{dB}$"); a2.set_ylabel(r"$\mathrm{Arg}[\beta(j\omega)]$ (°)")
a2.set_xlabel(r"$\omega$ (rad/s)"); a2.set_ylim(-280, 10); a1.set_ylim(-60, 20)
fig.tight_layout(); fig.savefig("02-marges-bode.svg")
