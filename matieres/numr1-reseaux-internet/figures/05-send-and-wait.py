"""NUMR1 ch. 5 — Mécanisme Send and Wait : échange normal et perte d'un segment (temporisation).
D'après le support [tcpip-1, p. 203-204], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5, "svg.fonttype": "none"})
B, R = "#2B4C9B", "#B23A3A"
fig, axs = plt.subplots(1, 2, figsize=(9, 4.2))
for a in axs:
    a.set_xlim(-1.2, 7.2); a.set_ylim(10.5, -1); a.axis("off")
    for x, t in ((1, "Source"), (5, "Destination")):
        a.plot([x, x], [0, 10], color="black", lw=1); a.text(x, -0.5, t, ha="center", weight="bold")
def msg(a, y0, y1, d, t, c=B, perdu=False):
    x0, x1 = (1, 5) if d > 0 else (5, 1)
    if perdu:
        xm = 3.0; a.annotate("", (xm, y0 + (y1 - y0) / 2), (x0, y0), arrowprops=dict(arrowstyle="-", color=c, lw=1.2))
        a.text(xm, y0 + (y1 - y0) / 2, "×", color=R, fontsize=14, ha="center", va="center")
    else:
        a.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="->", color=c, lw=1.2))
    a.text((x0 + x1) / 2, (y0 + y1) / 2 - 0.25, t, ha="center", color=c, fontsize=8)
a = axs[0]; a.set_title("Échange normal", fontsize=9.5)
msg(a, 0.3, 1.8, 1, "SEG 1"); msg(a, 2.0, 3.5, -1, "ACK 1"); msg(a, 3.7, 5.2, 1, "SEG 2"); msg(a, 5.4, 6.9, -1, "ACK 2"); msg(a, 7.1, 8.6, 1, "SEG 3")
a = axs[1]; a.set_title("Perte de SEG 1 : réémission à l'échéance", fontsize=9.5)
msg(a, 0.3, 1.8, 1, "SEG 1", perdu=True)
a.annotate("", (0.6, 5.0), (0.6, 0.3), arrowprops=dict(arrowstyle="<->", color=R))
a.text(0.5, 2.7, "tempo.\narmée", ha="right", color=R, fontsize=8)
a.text(0.5, 5.2, "tempo. échue,\nACK 1 pas reçu", ha="right", color=R, fontsize=8)
msg(a, 5.2, 6.7, 1, "SEG 1 (réémis)"); msg(a, 6.9, 8.4, -1, "ACK 1"); msg(a, 8.6, 10.0, 1, "SEG 2")
fig.tight_layout(); fig.savefig("05-send-and-wait.svg")
