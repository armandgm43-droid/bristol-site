"""NUMR1 ch. 7 — Place de l'API sockets dans la pile de protocoles.
D'après le support [tcpip-2, p. 64, 66], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B = "#2B4C9B"
fig, a = plt.subplots(figsize=(8, 4.2)); a.set_xlim(0, 10); a.set_ylim(0, 7.4); a.axis("off")
def boite(x, y, w, h, t, fc="white"):
    a.add_patch(plt.Rectangle((x, y), w, h, fc=fc, ec=B, lw=1.2)); a.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8.5)
for x, t1, t2 in ((2.4, "stream socket", "SOCK_STREAM"), (4.4, "datagram socket", "SOCK_DGRAM"), (6.4, "raw socket", "SOCK_RAW")):
    boite(x, 6.4, 1.8, 0.6, "application")
    a.annotate("", (x + 0.9, 5.25), (x + 0.9, 6.4), arrowprops=dict(arrowstyle="<->", color=B))
    a.text(x + 0.9, 5.0, f"{t1}\n{t2}", ha="center", va="top", fontsize=7.8)
a.plot([0.3, 9.7], [5.6, 5.6], color="#555", ls="--", lw=0.9)
a.text(9.7, 5.75, "espace utilisateur", ha="right", fontsize=8, color="#555")
a.text(9.7, 5.3, "appels système ; espace système (OS)", ha="right", va="top", fontsize=8, color="#555")
boite(2.4, 3.2, 1.8, 0.6, "TCP (mode connecté)"); boite(4.4, 3.2, 1.8, 0.6, "UDP (non connecté)")
boite(2.4, 2.4, 5.8, 0.6, "IP")
boite(2.4, 1.6, 5.8, 0.6, "LLC / MAC (liaison)")
boite(2.4, 0.8, 5.8, 0.6, "support de communication (physique)", fc="#F2F2F2")
for x0, y0, y1 in ((3.3, 4.2, 3.8), (5.3, 4.2, 3.8)):
    a.annotate("", (x0, y1), (x0, y0), arrowprops=dict(arrowstyle="<->", color=B))
a.annotate("", (7.3, 3.0), (7.3, 4.2), arrowprops=dict(arrowstyle="<->", color=B))
for y, t in ((3.5, "4 : transport"), (2.7, "3 : réseau"), (1.9, "2 : liaison"), (1.1, "1 : physique")):
    a.text(2.2, y, t, ha="right", va="center", fontsize=8)
a.text(0.3, 0.25, "La socket raw accède directement à IP (superutilisateur seulement).", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("07-pile-sockets.svg")
