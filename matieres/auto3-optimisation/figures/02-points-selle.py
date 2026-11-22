"""AUTO3 ch. 2 — Points selles de J(x, y) = x^3 + y^2 et J(x, y) = x^2 - y^2.
D'après le support [slides, p. 64], recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
x = np.linspace(-1, 1, 25)
X, Y = np.meshgrid(x, x)
fig = plt.figure(figsize=(7.6, 3.4))
for k, (Z, titre) in enumerate([(X**3 + Y**2, "$J(x, y) = x^3 + y^2$"), (X**2 - Y**2, "$J(x, y) = x^2 - y^2$")]):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    ax.plot_surface(X, Y, Z, cmap="viridis", linewidth=0, antialiased=True, alpha=0.9)
    ax.scatter([0], [0], [0], color="#B23A3A", s=25, depthshade=False)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_title(titre)
    ax.view_init(elev=25, azim=-60)
fig.tight_layout(); fig.savefig("02-points-selle.svg")
