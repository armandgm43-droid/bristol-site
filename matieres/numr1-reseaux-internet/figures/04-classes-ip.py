"""NUMR1 ch. 4 — Classes d'adresses IPv4.
D'après le support [tcpip-1, p. 147-153], redessinée ; plages de premier octet de D et E corrigées (blocs av-plage-classe-d, av-plage-classe-e)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B = "#2B4C9B"
L = 6.4 / 32
CL = [("A", "0", [("netid (7 bits)", 7), ("hostid (24 bits)", 24)], "1 à 126"),
      ("B", "10", [("netid (14 bits)", 14), ("hostid (16 bits)", 16)], "128 à 191"),
      ("C", "110", [("netid (21 bits)", 21), ("hostid (8)", 8)], "192 à 223"),
      ("D", "1110", [("adresse de multicast (28 bits)", 28)], "224 à 239"),
      ("E", "1111", [("réservé (usage futur)", 28)], "240 à 255")]
fig, a = plt.subplots(figsize=(8.5, 3.4)); a.set_xlim(0, 10.2); a.set_ylim(-0.4, 3.6); a.axis("off")
for b in (0, 8, 16, 24, 31):
    a.text(1.2 + b * L + (L / 2 if b == 31 else 0), 3.35, str(b), ha="center", fontsize=8)
a.text(8.85, 3.35, "1er octet", ha="center", fontsize=8.5, color="#555")
for i, (n, pre, champs, plage) in enumerate(CL):
    y = 2.6 - i * 0.62
    a.text(0.4, y + 0.24, f"Classe {n}", va="center", fontsize=9)
    x = 1.2
    a.add_patch(plt.Rectangle((x, y), len(pre) * L, 0.48, fc="#DCE6F8", ec=B, lw=1.1))
    a.text(x + len(pre) * L / 2, y + 0.24, pre, ha="center", va="center", fontsize=8)
    x += len(pre) * L
    for nom, w in champs:
        a.add_patch(plt.Rectangle((x, y), w * L, 0.48, fc="white", ec=B, lw=1.1))
        a.text(x + w * L / 2, y + 0.24, nom, ha="center", va="center", fontsize=8.5); x += w * L
    a.text(8.85, y + 0.24, plage, ha="center", va="center", fontsize=9)
fig.tight_layout(); fig.savefig("04-classes-ip.svg")
