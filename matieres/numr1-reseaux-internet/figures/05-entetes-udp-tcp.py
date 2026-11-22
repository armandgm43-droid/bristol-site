"""NUMR1 ch. 5 — En-têtes UDP (8 octets) et TCP (20 octets sans options), mots de 32 bits.
D'après le support [tcpip-1, p. 193, 210], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B = "#2B4C9B"
L = 7.0 / 32
UDP = [[("Source Port", 16), ("Destination Port", 16)], [("Length", 16), ("Checksum", 16)]]
TCP = [[("Source Port", 16), ("Destination Port", 16)], [("Sequence Number", 32)], [("Acknowledge Number", 32)],
       [("Data\nOffset", 4), ("Reserved", 6), ("U", 1), ("A", 1), ("P", 1), ("R", 1), ("S", 1), ("F", 1), ("Window", 16)],
       [("Checksum", 16), ("Urgent Pointer", 16)], [("Options", 32)]]
fig, a = plt.subplots(figsize=(8.5, 5.0)); a.set_xlim(-0.8, 9.6); a.set_ylim(0.75, 7.6); a.axis("off")
def entete(y0, lignes, titre, octets):
    a.text(0.6, y0 + 0.35, titre, weight="bold")
    for b in (0, 16, 31):
        a.text(0.6 + b * L + (L / 2 if b == 31 else 0), y0 + 0.05, str(b), ha="center", fontsize=8)
    for i, ligne in enumerate(lignes):
        y = y0 - 0.55 * (i + 1); x = 0.6
        for nom, n in ligne:
            opt = nom == "Options"
            a.add_patch(plt.Rectangle((x, y), n * L, 0.55, fc="#F5F8FF" if opt else "white", ec=B, lw=1.1, ls="--" if opt else "-"))
            a.text(x + n * L / 2, y + 0.27, nom, ha="center", va="center", fontsize=7.5 if n < 8 else 9)
            x += n * L
    n = len(lignes) - (1 if lignes[-1][0][0] == "Options" else 0)
    a.annotate("", (0.35, y0 - 0.55 * n), (0.35, y0), arrowprops=dict(arrowstyle="<->", lw=0.9))
    a.text(0.25, y0 - 0.55 * n / 2, octets, ha="right", va="center", fontsize=8)
entete(7.0, UDP, "En-tête UDP", "8 octets")
entete(4.6, TCP, "En-tête TCP", "20 octets")
a.text(0.6, 0.95, "Indicateurs TCP : U = URG, A = ACK, P = PSH, R = RST, S = SYN, F = FIN (1 bit chacun). Options : facultatives.", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("05-entetes-udp-tcp.svg")
