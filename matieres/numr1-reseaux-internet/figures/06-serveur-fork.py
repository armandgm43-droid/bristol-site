"""NUMR1 ch. 6 — Serveur TCP parallèle : un processus enfant par connexion (fork).
D'après le support [tcpip-2, p. 60], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B = "#2B4C9B"
fig, a = plt.subplots(figsize=(6.5, 3.8)); a.set_xlim(0, 8); a.set_ylim(0, 6); a.axis("off")
def boite(x, y, t, w=1.6):
    a.add_patch(plt.Rectangle((x - w / 2, y - 0.25), w, 0.5, fc="white", ec=B, lw=1.2)); a.text(x, y, t, ha="center", va="center", fontsize=8.5)
def fl(p, q): a.annotate("", q, p, arrowprops=dict(arrowstyle="->", color=B, lw=1))
boite(3.2, 5.4, "Serveur : listen(N)", 2.2); boite(3.2, 4.3, "accept()"); boite(3.2, 3.0, "fork()")
boite(6.0, 2.0, "traitement n° i", 1.8); boite(6.0, 0.9, "exit", 1.2)
fl((3.2, 5.15), (3.2, 4.55)); fl((3.2, 4.05), (3.2, 3.25)); fl((4.0, 2.85), (5.4, 2.25)); fl((6.0, 1.75), (6.0, 1.15))
a.plot([2.4, 1.6, 1.6, 2.4], [3.0, 3.0, 4.3, 4.3], color=B, lw=1); fl((2.3, 4.3), (2.4, 4.3))
a.text(1.5, 3.65, "processus\nparent", ha="right", va="center", fontsize=8.5)
a.text(6.9, 3.0, "processus\nenfant n° i", ha="center", fontsize=8.5)
fig.tight_layout(); fig.savefig("06-serveur-fork.svg")
