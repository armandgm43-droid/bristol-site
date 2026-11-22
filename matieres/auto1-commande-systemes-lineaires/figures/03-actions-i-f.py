"""AUTO1 ch. 3 — Diagrammes de Bode de l'intégrateur tronqué C_I(p) = (1 + p/wi)/(p/wi) et du filtre
C_F(p) = 1/(1 + p/wf), pulsation normalisée par wu, pour wi = wu/10, wu/5, wu/2 et wf = 10 wu, 5 wu, 2 wu.
D'après le support [cours-v03, p. 41-43 et 61-63], recalculée ; valeurs à wu : tableaux des notes
externes [notes-2023-fiche, p. 6-7]. Régénérer : python 03-actions-i-f.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
COUL = ["#2B4C9B", "#2E7D4F", "#B23A3A"]
x = np.logspace(-2.5, 2.5, 3000)          # x = w / wu
fig, ax = plt.subplots(2, 2, figsize=(9.2, 5.4), sharex=True)
for c, r in zip(COUL, (10, 5, 2)):
    CI = (1 + 1j * x * r) / (1j * x * r); CF = 1 / (1 + 1j * x / r)
    ax[0, 0].semilogx(x, 20 * np.log10(abs(CI)), color=c, lw=1.5, label=f"$\\omega_i = \\omega_u/{r}$")
    ax[1, 0].semilogx(x, np.degrees(np.angle(CI)), color=c, lw=1.5)
    ax[0, 1].semilogx(x, 20 * np.log10(abs(CF)), color=c, lw=1.5, label=f"$\\omega_f = {r}\\,\\omega_u$")
    ax[1, 1].semilogx(x, np.degrees(np.angle(CF)), color=c, lw=1.5)
    print(f"r = {r} : C_I(j wu) = {20*np.log10(abs((1+1j*r)/(1j*r))):+.2f} dB, {np.degrees(np.angle((1+1j*r)/(1j*r))):.1f}° ; "
          f"C_F(j wu) = {20*np.log10(abs(1/(1+1j/r))):+.2f} dB, {np.degrees(np.angle(1/(1+1j/r))):.1f}°")
for a in ax.flat:
    a.axvline(1, color="#7E889B", ls="--", lw=1); a.grid(True, which="both", lw=0.3, alpha=0.5)
    a.spines[["top", "right"]].set_visible(False)
ax[0, 0].set_title("action intégrale $C_I$", fontsize=10); ax[0, 1].set_title("action de filtrage $C_F$", fontsize=10)
ax[0, 0].set_ylabel("gain (dB)"); ax[1, 0].set_ylabel("argument (°)")
ax[1, 0].set_xlabel(r"$\omega/\omega_u$"); ax[1, 1].set_xlabel(r"$\omega/\omega_u$")
ax[0, 0].set_ylim(-5, 60); ax[0, 1].set_ylim(-40, 5); ax[1, 0].set_ylim(-95, 5); ax[1, 1].set_ylim(-95, 5)
ax[0, 0].legend(fontsize=8.5); ax[0, 1].legend(fontsize=8.5, loc="lower left")
ax[1, 0].text(1.15, -40, "$\\omega_u$", fontsize=9)
fig.tight_layout(); fig.savefig("03-actions-i-f.svg")
