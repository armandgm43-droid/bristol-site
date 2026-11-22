"""EAEP1 ch. 7 — Onduleur monophasé, charge R-L : v(t) et i(t) en commande bipolaire et unipolaire décalée de 60°.
Valeurs de l'exercice du TD [td, p. 32] : U = 150 V, R = 12 ohm, L = 5 mH, f = 400 Hz.
D'après le support [cours, p. 135], recalculée (régime permanent obtenu par simulation sur 20 périodes)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE = "#29A3DA", "#E07B24"
U, R, L, f = 150.0, 12.0, 5e-3, 400.0
T = 1 / f; N = 20000; dt = T / N

def v_bip(th): return np.where(th % 360 < 180, U, -U)
def v_dec(th):
    th = th % 360
    return np.where(th < 60, 0, np.where(th < 180, U, np.where(th < 240, 0, -U)))

def regime(vfun):
    th = np.arange(20 * N) * 360 / N
    v = vfun(th); i = np.zeros_like(v); a = np.exp(-R * dt / L)
    for k in range(1, len(v)):          # solution exacte par pas (v constant sur dt)
        i[k] = v[k - 1] / R + (i[k - 1] - v[k - 1] / R) * a
    return th[-N:] - th[-N], v[-N:], i[-N:]

fig, ax = plt.subplots(2, 1, figsize=(6.5, 5.2), sharex=True)
for a_, fun, titre in [(ax[0], v_bip, "Commande bipolaire (+U, −U)"), (ax[1], v_dec, "Commande unipolaire décalée de 60° (+U, 0, −U)")]:
    th, v, i = regime(fun)
    a_.plot(th, v, color=BLEU, lw=1.8); a_.set_ylabel("$v$ (V)", color=BLEU); a_.set_ylim(-180, 180)
    b = a_.twinx(); b.plot(th, i, color=ORANGE, lw=1.8); b.set_ylabel("$i$ (A)", color=ORANGE); b.set_ylim(-14.4, 14.4)
    a_.axhline(0, color="k", lw=0.5); a_.set_title(titre, fontsize=10)
    print(titre, "i(0) =", round(i[0], 2), "max =", round(i.max(), 2))
ax[1].set_xticks([0, 60, 120, 180, 240, 300, 360]); ax[1].set_xlabel(r"$\theta$ (°)")
fig.tight_layout(); fig.savefig("07-onduleur-commandes.svg")
