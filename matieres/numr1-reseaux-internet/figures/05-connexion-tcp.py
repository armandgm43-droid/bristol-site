"""NUMR1 ch. 5 — Établissement (échange en trois temps) et libération d'une connexion TCP.
D'après le support [tcpip-1, p. 218-219], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5, "svg.fonttype": "none"})
B, R = "#2B4C9B", "#B23A3A"
fig, axs = plt.subplots(1, 2, figsize=(9, 3.8))
for a in axs:
    a.set_xlim(-0.5, 6.5); a.set_ylim(8.2, -1); a.axis("off")
    for x, t in ((1, "TCP source"), (5, "TCP destination")):
        a.plot([x, x], [0, 7.8], color="black", lw=1); a.text(x, -0.5, t, ha="center", weight="bold")
def msg(a, y0, y1, d, t, c=B):
    x0, x1 = (1, 5) if d > 0 else (5, 1)
    a.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="->", color=c, lw=1.2))
    a.text((x0 + x1) / 2, (y0 + y1) / 2 - 0.3, t, ha="center", color=c)
a = axs[0]; a.set_title("Établissement", fontsize=9.5)
msg(a, 0.5, 2.0, 1, "SYN, SN = x"); msg(a, 2.4, 3.9, -1, "SYN, SN = y ; ACK, AN = x + 1"); msg(a, 4.3, 5.8, 1, "ACK, AN = y + 1")
a = axs[1]; a.set_title("Libération", fontsize=9.5)
msg(a, 0.3, 1.6, 1, "FIN, SN = x", R); msg(a, 1.8, 3.1, -1, "ACK, AN = x + 1", R)
a.text(5.15, 3.9, "fin\napplication", fontsize=8, va="center")
msg(a, 4.6, 5.9, -1, "FIN, SN = y", R); msg(a, 6.1, 7.4, 1, "ACK, AN = y + 1", R)
fig.tight_layout(); fig.savefig("05-connexion-tcp.svg")
