"""NUMR1 ch. 3 — Collision entre deux stations A et B (diagramme espace-temps).
D'après le support [tcpip-1, p. 109-110], reconstruite en diagramme espace-temps."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B, R, G = "#2B4C9B", "#B23A3A", "#7E889B"
fig, a = plt.subplots(figsize=(7.5, 4.6)); a.set_xlim(-0.5, 11.5); a.set_ylim(10.8, -1.2); a.axis("off")
xa, xb = 1.0, 10.0
for x, n in ((xa, "A"), (xb, "B")):
    a.plot([x, x], [0, 10.2], color="black", lw=1.2); a.text(x, -0.6, n, ha="center", weight="bold", fontsize=11)
a.annotate("", (11.2, 10.2), (11.2, 0), arrowprops=dict(arrowstyle="->", color="#555")); a.text(11.35, 5, "temps", rotation=-90, va="center", color="#555")
# A émet à t=0, son signal atteint B à t=5 ; B émet à t=4,6 (écoute porteuse encore fausse)
a.plot([xa, xb], [0, 5], color=B, lw=1.5)
a.text(4.4, 1.6, "(1) propagation du signal émis par A", color=B, rotation=-24)
a.plot([xb, xa], [4.6, 9.6], color=R, lw=1.5, ls="--")
tc = 4.8; a.plot(xa + (xb - xa) * tc / 5, tc, "*", color=R, ms=13)
a.text(9.8, 3.2, "(2) émission de B\n(écoute porteuse encore fausse)", color=R, ha="right", fontsize=8.5)
a.text(8.4, 5.9, "(3) collision", color=R, fontsize=8.5)
a.text(3.0, 8.0, "(4) propagation du signal en collision", color=R, rotation=24)
a.plot(xa, 9.6, "o", color=R, ms=5)
a.text(xa + 0.2, 10.3, "(5) A reçoit le signal en collision ; (6) A arrête d'émettre", ha="left", fontsize=8.5, color=R)
a.annotate("", (0.3, 9.6), (0.3, 0), arrowprops=dict(arrowstyle="<->", color=G, ls="--"))
a.text(0.1, 4.8, "aller + retour\nRTD ≈ 50 µs\n≈ 63 octets", ha="right", fontsize=8, color="#333")
fig.tight_layout(); fig.savefig("03-collision.svg")
