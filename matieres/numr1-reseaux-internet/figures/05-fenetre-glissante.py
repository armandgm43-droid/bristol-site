"""NUMR1 ch. 5 — Fenêtre glissante de TCP sur les octets (fenêtre de 7 octets, 3 pointeurs).
D'après le support [tcpip-1, p. 206, 208], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B, V, O, R, G = "#2B4C9B", "#3C8D5A", "#D9822B", "#B23A3A", "#7E889B"
fig, a = plt.subplots(figsize=(8.5, 2.9)); a.set_xlim(0, 12.5); a.set_ylim(-1.8, 1.6); a.axis("off")
for k in range(1, 13):
    c = G if k <= 2 else (B if k <= 5 else (O if k <= 9 else R))
    a.add_patch(plt.Rectangle((k - 0.5, 0), 0.9, 0.7, fc="white", ec=c, lw=1.3))
    a.text(k - 0.05, 0.35, str(k) if k < 12 else "…", ha="center", va="center", color=c, fontsize=10)
a.add_patch(plt.Rectangle((2.45, -0.1), 7.0, 0.9, fc="none", ec=V, lw=2))
a.text(5.95, 1.0, "fenêtre de 7 octets", ha="center", color=V)
for x, t, c in ((1.0, "émis et\nacquittés", G), (3.95, "p1 : émis et\nnon acquittés", B), (7.45, "p2 : pouvant\nêtre émis", O), (10.9, "p3 : ne pouvant pas\nêtre émis tout de suite", R)):
    a.text(x, -0.35, t, ha="center", va="top", color=c, fontsize=8.5)
for x in (2.45, 5.45, 9.45):
    a.annotate("", (x, -0.05), (x, -0.3), arrowprops=dict(arrowstyle="->", color="black", lw=0.8))
a.text(0.5, -1.6, "À l'arrivée d'un acquittement, la fenêtre glisse vers la droite ; sa taille varie au cours de la connexion.", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("05-fenetre-glissante.svg")
