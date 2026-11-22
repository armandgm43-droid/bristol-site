"""NUMR1 ch. 1 — Topologies point à point et multipoint.
D'après le support [tcpip-1, p. 9-10], redessinée."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
B = "#2B4C9B"
fig, axs = plt.subplots(2, 3, figsize=(9, 5.4))
def noeud(a, x, y, r=0.07):
    a.add_patch(plt.Circle((x, y), r, fc="white", ec=B, lw=1.3, zorder=3))
def lien(a, p, q, **kw):
    a.plot([p[0], q[0]], [p[1], q[1]], color=kw.get("c", "black"), lw=1, ls=kw.get("ls", "-"), zorder=1)
for a in axs.flat:
    a.set_xlim(-1.2, 1.2); a.set_ylim(-1.2, 1.2); a.set_aspect("equal"); a.axis("off")
# Étoile
a = axs[0, 0]; a.set_title("Étoile", color=B)
pts = [(math.cos(2 * math.pi * k / 6), math.sin(2 * math.pi * k / 6)) for k in range(6)]
for p in pts: lien(a, (0, 0), p); noeud(a, *p)
noeud(a, 0, 0)
# Maillage régulier
a = axs[0, 1]; a.set_title("Maillage régulier", color=B)
for i, p in enumerate(pts):
    for q in pts[i + 1:]: lien(a, p, q)
for p in pts: noeud(a, *p)
# Arbre
a = axs[0, 2]; a.set_title("Arbre", color=B)
racine = (0, 0.9); n1 = [(-0.6, 0.3), (0.6, 0.3)]
for p in n1: lien(a, racine, p)
feuilles = []
for p in n1:
    for dx in (-0.35, 0, 0.35):
        f = (p[0] + dx, -0.4); feuilles.append(f); lien(a, p, f)
for p in [racine] + n1 + feuilles: noeud(a, *p)
# Bus
a = axs[1, 0]; a.set_title("Bus", color=B)
a.plot([-1.1, 1.1], [-0.2, -0.2], color="black", lw=2.5)
for x in (-0.9, -0.45, 0, 0.45, 0.9): lien(a, (x, -0.2), (x, 0.35)); noeud(a, x, 0.35)
# Anneau
a = axs[1, 1]; a.set_title("Anneau", color=B)
a.add_patch(plt.Circle((0, 0), 0.55, fc="none", ec="black", lw=2))
for k in range(8):
    t = 2 * math.pi * k / 8; p = (0.55 * math.cos(t), 0.55 * math.sin(t)); q = (0.95 * math.cos(t), 0.95 * math.sin(t))
    lien(a, p, q); noeud(a, *q)
# Satellite
a = axs[1, 2]; a.set_title("Satellite", color=B)
a.add_patch(plt.Rectangle((-0.15, 0.65), 0.3, 0.2, fc="white", ec=B, lw=1.3, zorder=3))
a.text(0, 1.0, "satellite", ha="center", fontsize=8)
for x in (-0.9, -0.45, 0.45, 0.9):
    lien(a, (0, 0.65), (x, -0.6), ls="--"); a.add_patch(plt.Rectangle((x - 0.12, -0.8), 0.24, 0.18, fc="white", ec=B, lw=1.2, zorder=3))
a.text(0, -1.05, "stations au sol", ha="center", fontsize=8)
fig.text(0.5, 0.955, "Réseaux point à point", ha="center", fontsize=11, weight="bold")
fig.text(0.5, 0.48, "Réseaux multipoint (diffusion)", ha="center", fontsize=11, weight="bold")
fig.subplots_adjust(hspace=0.45, top=0.9, bottom=0.02, left=0.02, right=0.98)
fig.savefig("01-topologies.svg")
