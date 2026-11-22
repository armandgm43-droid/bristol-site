"""AUTO1 ch. 2 — TD 2 : lieux de Black (Nichols) de K G(jw) = 16 / (jw (1 + 0,4 jw)) et de
T(jw) = K G(jw) e^(-0,03 jw), tracés à la main sur l'abaque du TD [td2, p. 1], recalculés.
Valeur du retard (0,03 s) lue sur le manuscrit. Marges calculées par Claude (complément).
Régénérer : python 02-td2-black.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS, VERT = "#2B4C9B", "#B23A3A", "#7E889B", "#2E7D4F"
w = np.logspace(-0.5, 1.6, 3000)
g = 20 * np.log10(16 / (w * np.sqrt(1 + (0.4 * w) ** 2)))
ph1 = -90 - np.degrees(np.arctan(0.4 * w)); ph2 = ph1 - np.degrees(0.03 * w)
k = np.argmin(abs(g)); wu = w[k]
print(f"wu = {wu:.2f} rad/s ; M_phi sans retard = {ph1[k] + 180:.1f}° ; avec retard = {ph2[k] + 180:.1f}°")
k2 = np.argmin(abs(ph2 + 180)); print(f"avec retard : w_-180 = {w[k2]:.1f} rad/s, MG = {-g[k2]:.1f} dB")
fig, ax = plt.subplots(figsize=(6.0, 4.6))
ax.plot(ph1, g, color=ROUGE, lw=1.6, label=r"$KG(j\omega) = \frac{16}{j\omega(1 + 0{,}4j\omega)}$")
ax.plot(ph2, g, color=VERT, lw=1.6, label=r"$T(j\omega) = KG(j\omega)\,e^{-0{,}03j\omega}$")
ax.plot([-180], [0], "x", color="black", ms=9, mew=2); ax.text(-178, 1.5, "point critique", fontsize=8.5)
for wm in (1, 2, 4, 6, 10, 20):
    j = np.argmin(abs(w - wm)); ax.plot(ph1[j], g[j], ".", color=ROUGE); ax.text(ph1[j] + 2, g[j], f"{wm}", fontsize=7.5, color=ROUGE)
    ax.plot(ph2[j], g[j], ".", color=VERT)
ax.axhline(0, color="black", lw=0.6); ax.axvline(-180, color="black", lw=0.6)
ax.annotate("", (ph1[k], 0), (-180, 0), arrowprops=dict(arrowstyle="<->", color=GRIS, lw=1.1))
ax.text(-178, -3.5, f"$M_\\varphi$ ≈ {ph1[k] + 180:.0f}° (sans retard)", fontsize=8, color="#444")
ax.set_xlabel(r"argument (°)"); ax.set_ylabel("gain (dB)"); ax.set_xlim(-230, -90); ax.set_ylim(-25, 35)
ax.grid(True, lw=0.3, alpha=0.5); ax.spines[["top", "right"]].set_visible(False); ax.legend(fontsize=8.5, loc="upper right")
fig.tight_layout(); fig.savefig("02-td2-black.svg")
