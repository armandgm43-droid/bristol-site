"""EAEP1 ch. 3 — Recouvrement inverse d'une diode PiN (allure idéalisée, grandeurs normalisées).
D'après le support [cours, p. 57], reconstruite : pente diF/dt constante, pic -IRM, retour exponentiel."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, GRIS = "#1F77B4", "#E07B24", "#7E889B"
IF, IRM, Ec, VRM = 1.0, 0.45, -1.0, -1.35
t = np.linspace(-0.5, 3.0, 3000)
pente = 1.0                       # diF/dt (normalisé)
t0 = IF / pente                   # passage par zéro
tRM = t0 + IRM / pente            # pic de courant inverse
tau = 0.35
i = np.where(t < 0, IF, IF - pente * t)
i = np.where(t > tRM, -IRM * np.exp(-(t - tRM) / tau), i)
v = np.where(t < tRM, 0.05, 0.0)
v = np.where(t >= tRM, Ec + (VRM - Ec) * np.exp(-(t - tRM) / 0.25) * ((t - tRM) / 0.25) * np.e, v)
fig, ax = plt.subplots(2, 1, figsize=(6.5, 4.6), sharex=True)
ax[0].plot(t, i, color=ORANGE, lw=1.8)
m = (t > t0) & (t < tRM + 1.2)
ax[0].fill_between(t[m], i[m], 0, color=ORANGE, alpha=0.2, hatch="//")
ax[0].axhline(0, color="k", lw=0.6)
ax[0].text(-0.45, IF + 0.05, "$I_F$"); ax[0].text(tRM + 0.05, -IRM - 0.08, "$-I_{RM}$")
ax[0].text(0.3, 0.75, r"$\mathrm{d}i_F/\mathrm{d}t$ imposé", color=GRIS)
ax[0].text(tRM + 0.25, -0.15, "$Q_{rr}$", color=ORANGE)
ax[0].annotate("", xy=(t0, 0.25), xytext=(tRM + 1.2, 0.25), arrowprops=dict(arrowstyle="<->", color=GRIS))
ax[0].text(t0 + 0.6, 0.3, "$t_{rr}$", color=GRIS)
ax[0].set_ylabel("$i_D$")
ax[1].plot(t, v, color=BLEU, lw=1.8); ax[1].axhline(0, color="k", lw=0.6)
ax[1].axhline(Ec, color=GRIS, ls="--", lw=1); ax[1].text(2.6, Ec + 0.07, "$-E_c$", color=GRIS)
ax[1].text(tRM + 0.3, VRM - 0.05, "$V_{RM}$")
ax[1].set_ylabel("$v_D$"); ax[1].set_xlabel("$t$ (unités arbitraires)")
for a in ax: a.spines[["top", "right"]].set_visible(False); a.set_yticks([])
fig.tight_layout(); fig.savefig("03-recouvrement-diode.svg")
