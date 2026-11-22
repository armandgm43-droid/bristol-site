"""AUTO3 ch. 2 — Chiffre d'affaires : modèles ajustés par moindres carrés.
D'après le support [slides, p. 71-84] (données et modèles), recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, VERT, ROUGE, ORANGE, VIOLET = "#2B4C9B", "#2E7D32", "#B23A3A", "#D9822B", "#6A3D9A"
Y = np.arange(2017, 2023.0); R = np.array([18, 20, 32, 26, 33, 48.0]); W = np.arange(1, 7.0)
t = Y - 2017; tt = np.linspace(0, 5, 200); YY = tt + 2017
def lsq(P, r, w=None):
    w = np.ones(len(r)) if w is None else w
    s = np.sqrt(w); return np.linalg.lstsq(P*s[:, None], r*s, rcond=None)[0]
d = lsq(np.c_[t, np.ones(6)], R); dw = lsq(np.c_[t, np.ones(6)], R, W)
p = lsq(np.c_[t**2, t, np.ones(6)], R); pc = lsq(np.c_[t**2, t], R - 30)
e = lsq(np.c_[np.ones(6), t], np.log(R)); ew = lsq(np.c_[np.ones(6), t], np.log(R), R)
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for a in ax: a.plot(Y, R, "o", color="k", ms=5, label="données", zorder=5)
ax[0].plot(YY, d[0]*tt + d[1], color=BLEU, label="droite (J = 117,09)")
ax[0].plot(YY, dw[0]*tt + dw[1], color=VERT, ls="--", label="droite pondérée")
ax[0].plot(YY, p[0]*tt**2 + p[1]*tt + p[2], color=ORANGE, label="parabole (J = 92,98)")
ax[0].plot(YY, 30 + pc[0]*tt**2 + pc[1]*tt, color=VIOLET, ls="-.", label="parabole par (2017, 30)")
ax[0].set_title("Modèles linéaires en les paramètres")
ax[1].plot(YY, np.exp(e[0] + e[1]*tt), color=ROUGE, label="exponentielle, critère en log (J = 95,97)")
ax[1].plot(YY, np.exp(ew[0] + ew[1]*tt), color=BLEU, ls="--", label="critère en log pondéré par $R_i$ (J = 94,72)")
ax[1].set_title(r"Modèle $R = a\,e^{bY}$")
for a in ax:
    a.set_xlabel("Année"); a.legend(frameon=False, fontsize=7.5, loc="upper left"); a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("Chiffre d'affaires (M€)")
fig.tight_layout(); fig.savefig("02-moindres-carres-ca.svg")
