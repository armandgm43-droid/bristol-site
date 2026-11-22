"""NUMR1 ch. 3 — Format d'une trame IEEE 802.3 (et variante Ethernet à champ Type).
D'après le support [tcpip-1, p. 95, 102], redessinée."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B, G = "#2B4C9B", "#7E889B"
CH = [("Préambule", "7", 1.3), ("SFD", "1", 0.6), ("@ DEST", "6", 1.1), ("@ SRC", "6", 1.1),
      ("Lg DATA", "2", 0.9), ("DATA", "46 à 1500", 2.6), ("FCS", "4", 0.7)]
fig, a = plt.subplots(figsize=(9, 2.9)); a.set_xlim(0, 9); a.set_ylim(-1.5, 2.2); a.axis("off")
x = 0.2
pos = {}
for nom, t, w in CH:
    a.add_patch(plt.Rectangle((x, 0.6), w, 0.7, fc="white", ec=B, lw=1.3))
    a.text(x + w / 2, 0.95, nom, ha="center", va="center")
    a.text(x + w / 2, 1.55, t, ha="center", fontsize=8.5, color=B)
    pos[nom] = (x, w); x += w
a.text(0.2, 1.95, "taille des champs en octets", fontsize=8.5, color="#555")
def acc(x0, x1, y, t):
    a.annotate("", (x1, y), (x0, y), arrowprops=dict(arrowstyle="<->", lw=0.9))
    a.text((x0 + x1) / 2, y - 0.3, t, ha="center", fontsize=8.5)
x0 = pos["@ DEST"][0]; x1 = pos["FCS"][0] + pos["FCS"][1]
acc(x0, x1, 0.35, "64 à 1518 octets (trame sans préambule ni SFD)")
acc(0.2, x1, -0.55, "72 à 1526 octets avec préambule et SFD ; 26 octets réservés au protocole")
a.text(0.2, -1.3, "Trame Ethernet (DIX) : même format, le champ « Lg DATA » est remplacé par un champ TYPE (2 octets : 0x0800 IP, 0x0806 ARP).",
       fontsize=8.5, color="#333")
fig.tight_layout(); fig.savefig("03-trame-8023.svg")
