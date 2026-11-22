"""AUTO3 ch. 3 — Méthode de Newton-Raphson pour f(x) = x + 0,9 sin(x) - 2,5, x0 = 5 (exemple 19).
D'après le support [slides, p. 87], recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
f = lambda x: x + 0.9*np.sin(x) - 2.5
df = lambda x: 1 + 0.9*np.cos(x)
xs = [5.0]
for k in range(3): xs.append(xs[-1] - f(xs[-1])/df(xs[-1]))
x = np.linspace(-0.3, 5.6, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.axhline(0, color="k", lw=0.7); ax.plot(x, f(x), color=BLEU, label="$f(x)$")
for k in range(3):
    xk, xn = xs[k], xs[k + 1]
    ax.plot([xk, xk], [0, f(xk)], color=GRIS, ls=":", lw=1)
    ax.plot([xk, xn], [f(xk), 0], color=ROUGE, lw=1)
    ax.plot([xk], [f(xk)], "o", color=ROUGE, ms=4)
for k, xk in enumerate(xs):
    ax.annotate(f"$x_{k}$", (xk, 0), xytext=(xk - 0.05, -0.55 if k % 2 == 0 else 0.25), fontsize=9)
ax.set_xlabel("$x$"); ax.set_ylim(-2.3, 3.4)
ax.set_title("Tangentes successives (rouge) : $x_{k+1} = x_k - f(x_k)/f'(x_k)$", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("03-newton-raphson.svg")
