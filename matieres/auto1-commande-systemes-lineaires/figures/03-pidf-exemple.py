"""AUTO1 ch. 3 — Gain des régulateurs PIDF / PIDnF de l'exemple « suite TD 3 » (wu = 20 rad/s,
M_phi = 60°, wi = 2 rad/s, wf = 200 rad/s) : régulateur initial (n = 1) et 1re et 2e solutions
(n = 2 et n = 4), valeurs numériques du support [cours-v03, p. 66, 68, 69].
Régénérer : python 03-pidf-exemple.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
COUL = ["#B23A3A", "#2B4C9B", "#2E7D4F"]
w = np.logspace(-1, 4, 4000); p = 1j * w
wi, wf = 2.0, 200.0
cas = [("initial : $n = 1$, $C_0 = 0{,}87$, $a = 8{,}43$", 0.87, 6.90, 58.82, 1, 8.43),
       ("1re solution : $n = 2$, $C_0 = 0{,}98$, $a = 2{,}56$", 0.98, 12.5, 32.0, 2, 2.56),
       ("2e solution : $n = 4$, $C_0 = 1$, $a = 1{,}58$", 1.0, 15.9, 25.14, 4, 1.58)]
fig, ax = plt.subplots(figsize=(6.8, 3.8))
for c, (lab, C0, wb, wh, n, a) in zip(COUL, cas):
    C = C0 * (1 + p / wi) / (p / wi) * ((1 + p / wb) / (1 + p / wh)) ** n / (1 + p / wf)
    ax.semilogx(w, 20 * np.log10(abs(C)), color=c, lw=1.6, label=lab)
    ax.axhline(20 * np.log10(C0 * a**n), color=c, ls=":", lw=0.9)
    print(f"n = {n} : C0 a^n = {C0 * a**n:.2f} ({20*np.log10(C0*a**n):.1f} dB) ; max |C| entre wh et wf = {abs(C[(w > 60) & (w < 200)]).max():.2f}")
ax.axvline(20, color="#7E889B", ls="--", lw=1); ax.text(21, -8, r"$\omega_u$", fontsize=9)
ax.axvline(wf, color="#7E889B", ls="--", lw=1); ax.text(wf * 1.05, -8, r"$\omega_f$", fontsize=9)
ax.set_xlabel(r"$\omega$ (rad/s)"); ax.set_ylabel(r"$|C(j\omega)|_\mathrm{dB}$"); ax.set_ylim(-12, 30)
ax.grid(True, which="both", lw=0.3, alpha=0.4); ax.spines[["top", "right"]].set_visible(False); ax.legend(fontsize=8, loc="lower left")
fig.tight_layout(); fig.savefig("03-pidf-exemple.svg")
