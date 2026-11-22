"""AUTO3 ch. 3 — Principe de la méthode de la section dorée.
D'après la version antérieure du support [cours-3-4, p. 5], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
fig, ax = plt.subplots(figsize=(4.6, 3.6))
X = {"x_1": 0.0, "x_2": 1.0, "x_4": 1.618*1.0 - 1.0 + 1.0, "x_3": 2.618}
X["x_4"] = 1.0 + 0.618
for k, v in X.items():
    ax.plot([v, v], [0, 3], color="k", ls="--" if k == "x_4" else "-", lw=1)
    ax.text(v, -0.25, f"${k}$", ha="center")
pts = {"f_1": (0, 2.5), "f_2": (1.0, 1.0), "f_3": (2.618, 1.9)}
for k, (u, v) in pts.items():
    ax.plot(u, v, "ko"); ax.text(u + (-0.28 if u == 0 else 0.07), v, f"${k}$")
for k, v in (("f_{4a}", 1.9 - 0.3), ("f_{4b}", 0.6)):
    ax.plot(X["x_4"], v, "o", mfc="white", mec="k"); ax.text(X["x_4"] + 0.07, v, f"${k}$")
ax.annotate("", xy=(0, -0.6), xytext=(1.0, -0.6), arrowprops=dict(arrowstyle="<->")); ax.text(0.5, -0.85, "$a$", ha="center")
ax.annotate("", xy=(1.0, -0.6), xytext=(2.618, -0.6), arrowprops=dict(arrowstyle="<->")); ax.text(1.8, -0.85, "$b$", ha="center")
ax.annotate("", xy=(1.0, 0.25), xytext=(X["x_4"], 0.25), arrowprops=dict(arrowstyle="<->")); ax.text((1 + X["x_4"])/2, 0.33, "$c$", ha="center")
ax.plot([0, 2.618], [0, 0], color="k", lw=1)
ax.set_xlim(-0.4, 3.0); ax.set_ylim(-1.0, 3.1); ax.axis("off")
fig.tight_layout(); fig.savefig("03-section-doree.svg")
