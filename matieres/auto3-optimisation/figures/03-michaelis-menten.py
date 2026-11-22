"""AUTO3 ch. 3 — Exemple de mise en oeuvre (modèle y = a u / (b + u)) : courbes iso-critères,
itérés de Gauss-Newton depuis (0,9 ; 0,2) et de Levenberg (lambda = 0,01) depuis (0 ; 0).
Données et niveaux d'après la version antérieure du support [cours-3-4, p. 26-28] ; itérés calculés par Claude."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, ROUGE, ORANGE = "#2B4C9B", "#B23A3A", "#D9822B"
u = np.array([0.038, 0.194, 0.425, 0.626, 1.253, 2.500, 3.740])
y = np.array([0.050, 0.127, 0.094, 0.2122, 0.2729, 0.2665, 0.3317])
e = lambda t: y - t[0]*u/(t[1] + u)
jac = lambda t: np.c_[-u/(t[1] + u), t[0]*u/(t[1] + u)**2]
def descente(t, lam=0.0, n=8):
    out = [t.copy()]
    for _ in range(n):
        Jm = jac(t); t = t - np.linalg.solve(Jm.T@Jm + lam*np.eye(2), Jm.T@e(t)); out.append(t.copy())
    return np.array(out)
A, B = np.meshgrid(np.linspace(0, 1.0, 300), np.linspace(0, 1.0, 300))
Jg = 0.5*sum((yi - A*ui/(B + ui))**2 for ui, yi in zip(u, y))
fig, ax = plt.subplots(figsize=(5.2, 4.4))
cs = ax.contour(A, B, Jg, levels=[0.008, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3], colors="#555555", linewidths=0.8)
ax.clabel(cs, fontsize=7, fmt="%g")
gn = descente(np.array([0.9, 0.2])); ax.plot(gn[:, 0], gn[:, 1], "o-", color=BLEU, ms=3.5, lw=1, label="Gauss-Newton depuis (0,9 ; 0,2)")
lv = descente(np.array([0.0, 0.0]), lam=0.01, n=30); ax.plot(lv[:, 0], lv[:, 1], "s-", color=ORANGE, ms=3, lw=1, label="Levenberg ($\\lambda = 0{,}01$) depuis (0 ; 0)")
ax.plot(*gn[-1], "*", color=ROUGE, ms=11, label=f"optimum ({gn[-1][0]:.3f} ; {gn[-1][1]:.3f})")
ax.set_xlabel("$a$"); ax.set_ylabel("$b$"); ax.legend(frameon=False, fontsize=7.5, loc="upper right")
fig.tight_layout(); fig.savefig("03-michaelis-menten.svg")
