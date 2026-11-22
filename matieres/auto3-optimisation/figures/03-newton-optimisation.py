"""AUTO3 ch. 3 — Méthode de Newton sur J(x) = 0,1 (x - 1)^2 + cos(x) (exercice 7) :
itérés depuis x0 = 4, -4, -1, et depuis -1 avec régularisation et règle d'Armijo.
D'après le support [slides, p. 92-97] (fonction, initialisations, algorithmes), itérés recalculés."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, VERT, ROUGE, ORANGE = "#2B4C9B", "#2E7D32", "#B23A3A", "#D9822B"
J = lambda x: 0.1*(x - 1)**2 + np.cos(x)
dJ = lambda x: x/5 - np.sin(x) - 0.2
d2J = lambda x: 0.2 - np.cos(x)
def newton(x, reg=False, armijo=False, beta=1.0, c=0.5, b=0.1):
    it = [x]; k = 0
    while abs(dJ(x)) > 1e-6 and k <= 20:
        k += 1; H = d2J(x)
        if reg:
            while H <= 0: H += beta
        dx = -dJ(x)/H; a = 1.0
        if armijo:
            while J(x + a*dx) > J(x) + b*a*dJ(x)*dx: a *= c
        x = x + a*dx; it.append(x)
    return np.array(it)
x = np.linspace(-5, 5, 500)
fig, ax = plt.subplots(1, 2, figsize=(8.2, 3.3), sharey=True)
ax[0].plot(x, J(x), color="k", lw=1)
for x0, col in ((4, BLEU), (-4, VERT), (-1, ROUGE)):
    it = newton(float(x0)); ax[0].plot(it, J(it), "o-", color=col, ms=3.5, lw=0.8, label=f"$x_0 = {x0}$ → {it[-1]:.3f}")
ax[0].set_title("Newton pur", fontsize=9.5)
ax[1].plot(x, J(x), color="k", lw=1)
it = newton(-1.0, reg=True); ax[1].plot(it, J(it), "o-", color=ORANGE, ms=3.5, lw=0.8, label=f"régularisation → {it[-1]:.3f}")
it = newton(-1.0, reg=True, armijo=True); ax[1].plot(it, J(it), "s--", color=BLEU, ms=3.5, lw=0.8, label=f"régul. + Armijo → {it[-1]:.3f}")
ax[1].set_title("Depuis $x_0 = -1$, avec garde-fous ($\\beta = 1$)", fontsize=9.5)
for a in ax:
    a.set_xlabel("$x$"); a.legend(frameon=False, fontsize=7.5, loc="upper center"); a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("$J(x)$")
fig.tight_layout(); fig.savefig("03-newton-optimisation.svg")
