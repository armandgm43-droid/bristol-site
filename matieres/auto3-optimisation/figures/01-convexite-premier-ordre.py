"""AUTO3 ch. 1 — Condition de convexité du premier ordre : la tangente est un minorant global.
D'après le support [slides, p. 49], recalculée (f(x) = (x - 1)^2 + 0,5, point x = 1,8)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE = "#2B4C9B", "#B23A3A"
f = lambda x: (x - 1)**2 + 0.5
df = lambda x: 2*(x - 1)
x = np.linspace(-0.6, 2.8, 300); x0 = 1.8
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(x, f(x), color="k", label="$f$")
ax.plot(x, f(x0) + df(x0)*(x - x0), color=BLEU, label=r"$f(x) + \nabla f(x)^T(y - x)$")
ax.plot([x0], [f(x0)], "o", color=ROUGE); ax.annotate("$(x, f(x))$", (x0, f(x0)), xytext=(x0 + 0.15, f(x0) - 0.35))
ax.set_ylim(-1.5, 4); ax.set_xlabel("$y$"); ax.legend(frameon=False, loc="upper center")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("01-convexite-premier-ordre.svg")
