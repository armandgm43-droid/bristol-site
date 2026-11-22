"""NUMR1 ch. 6 — Enchaînement des appels de l'API sockets : mode non connecté (UDP) et mode connecté (TCP).
D'après le support [tcpip-2, p. 32, 41], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B, G = "#2B4C9B", "#555"
fig, axs = plt.subplots(1, 2, figsize=(9, 4.0))
def boite(a, x, y, t):
    a.add_patch(plt.Rectangle((x - 0.6, y - 0.2), 1.2, 0.4, fc="white", ec=B, lw=1.2)); a.text(x, y, t, ha="center", va="center", family="monospace", fontsize=8.5)
def col(a, x, ys, ts):
    for y, t in zip(ys, ts): boite(a, x, y, t)
    for y0, y1 in zip(ys, ys[1:]): a.annotate("", (x, y1 + 0.2), (x, y0 - 0.2), arrowprops=dict(arrowstyle="->", color=B, lw=0.9))
def echange(a, y, d, t):
    x0, x1 = (1.6, 4.4) if d > 0 else (4.4, 1.6)
    a.annotate("", (x1, y), (x0, y), arrowprops=dict(arrowstyle="->", color=G, lw=1, ls="--")); a.text(3.0, y + 0.12, t, ha="center", fontsize=8, color=G)
for a in axs: a.set_xlim(0, 6); a.set_ylim(1.1, 8.3); a.axis("off")
a = axs[0]; a.set_title("Mode non connecté (UDP)", fontsize=10)
a.text(1.0, 7.9, "Serveur", ha="center", weight="bold"); a.text(5.0, 7.9, "Client", ha="center", weight="bold")
col(a, 1.0, [7.2, 6.3, 5.0, 3.0], ["socket", "bind", "recvfrom", "sendto"])
col(a, 5.0, [7.2, 5.0, 3.0, 2.0], ["socket", "sendto", "recvfrom", "close"])
echange(a, 5.0, -1, "requête (datagramme)"); echange(a, 3.0, 1, "réponse (datagramme)")
a = axs[1]; a.set_title("Mode connecté (TCP)", fontsize=10)
a.text(1.0, 7.9, "Serveur", ha="center", weight="bold"); a.text(5.0, 7.9, "Client", ha="center", weight="bold")
col(a, 1.0, [7.2, 6.4, 5.6, 4.6, 3.6, 2.6, 1.6], ["socket", "bind", "listen", "accept", "read", "write", "close"])
col(a, 5.0, [7.2, 4.6, 3.6, 2.6, 1.6], ["socket", "connect", "write", "read", "close"])
echange(a, 4.6, -1, "connexion"); echange(a, 3.6, -1, "requête"); echange(a, 2.6, 1, "réponse")
fig.tight_layout(); fig.savefig("06-dialogue-sockets.svg")
