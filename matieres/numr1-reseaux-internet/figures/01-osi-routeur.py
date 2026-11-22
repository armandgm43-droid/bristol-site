"""NUMR1 ch. 1 — Modèle OSI : deux systèmes d'extrémité reliés par un routeur.
D'après le support [tcpip-1, p. 26-27], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B = "#2B4C9B"
COUCHES = ["Application", "Présentation", "Session", "Transport", "Réseau", "Liaison", "Physique"]
fig, a = plt.subplots(figsize=(8.5, 4.2)); a.set_xlim(0, 10); a.set_ylim(-0.9, 8.3); a.axis("off")
h = 0.9
def pile(x, titre, couches):
    a.text(x + 0.9, 7.6, titre, ha="center", weight="bold")
    for i, c in enumerate(couches):
        n = 7 - COUCHES.index(c); y = (n - 1) * 1.0 + 0.2
        a.add_patch(plt.Rectangle((x, y), 1.8, h, fc="white", ec=B, lw=1.2))
        a.text(x + 0.9, y + h / 2, f"{n}  {c}", ha="center", va="center", fontsize=8.5)
pile(0.3, "Système A", COUCHES)
pile(4.1, "Routeur", COUCHES[4:])
pile(7.9, "Système C", COUCHES)
a.plot([0.3, 9.7], [-0.1, -0.1], color="black", lw=2.5)
a.text(5.0, -0.6, "Support de transmission", ha="center", fontsize=8.5)
for x in (1.2, 5.0, 8.8): a.plot([x, x], [-0.1, 0.2], color="black", lw=1)
for y, n in ((2.65, 3), (1.65, 2), (0.65, 1)):
    for x0, x1 in ((2.1, 4.1), (5.9, 7.9)):
        a.annotate("", (x1, y), (x0, y), arrowprops=dict(arrowstyle="<->", color="#7E889B", ls="--", lw=1))
a.annotate("", (7.9, 3.65), (2.1, 3.65), arrowprops=dict(arrowstyle="<->", color="#7E889B", ls="--", lw=1))
a.text(5.0, 3.8, "dialogue de bout en bout (couches 4 à 7)", ha="center", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("01-osi-routeur.svg")
