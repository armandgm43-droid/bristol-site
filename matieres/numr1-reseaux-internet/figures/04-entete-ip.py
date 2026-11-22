"""NUMR1 ch. 4 — En-tête d'un datagramme IPv4 (mots de 32 bits).
D'après le support [tcpip-1, p. 168], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B = "#2B4C9B"
LIGNES = [[("Vers", 4), ("IHL", 4), ("TOS", 8), ("TL (Total Length)", 16)],
          [("ID", 16), ("Flags", 3), ("FO (Fragment Offset)", 13)],
          [("TTL", 8), ("Protocol", 8), ("Header Checksum", 16)],
          [("@ source", 32)], [("@ destination", 32)], [("Options", 24), ("Padding", 8)]]
L = 8.0 / 32
fig, a = plt.subplots(figsize=(8, 3.9)); a.set_xlim(-0.6, 9.4); a.set_ylim(-0.5, len(LIGNES) * 0.55 + 0.6); a.axis("off")
for b in (0, 8, 16, 24, 31):
    a.text(0.5 + b * L + (L / 2 if b == 31 else 0), len(LIGNES) * 0.55 + 0.25, str(b), ha="center", fontsize=8)
for i, ligne in enumerate(LIGNES):
    y = (len(LIGNES) - 1 - i) * 0.55; x = 0.5
    for nom, n in ligne:
        a.add_patch(plt.Rectangle((x, y), n * L, 0.55, fc="#F5F8FF" if i == 5 else "white", ec=B, lw=1.1, ls="--" if i == 5 else "-"))
        a.text(x + n * L / 2, y + 0.27, f"{nom} ({n})" if n < 32 and nom not in ("Options",) else nom, ha="center", va="center", fontsize=8.5)
        x += n * L
a.annotate("", (0.15, 0.55), (0.15, len(LIGNES) * 0.55), arrowprops=dict(arrowstyle="<->", lw=0.9))
a.text(0.05, 2.15, "20 octets\n(5 mots)", ha="right", fontsize=8)
a.text(8.65, 0.27, "facultatif", fontsize=8, color="#555")
a.text(0.5, -0.35, "Entre parenthèses : taille du champ en bits.", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("04-entete-ip.svg")
