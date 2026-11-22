"""NUMR1 ch. 4 — Fragmentation IP d'un datagramme de 1400 octets de données traversant un réseau de MTU 620.
D'après le support [tcpip-1, p. 165], redessinée ; valeurs du champ FO (unités de 8 octets) ajoutées en gris."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B, G, Y = "#2B4C9B", "#7E889B", "#F6E27A"
fig, a = plt.subplots(figsize=(9, 3.9)); a.set_xlim(0, 12); a.set_ylim(-0.3, 5.3); a.axis("off")
for x0, x1, t in ((0.2, 3.6, "Réseau 1 : MTU = 1500"), (4.4, 7.6, "Réseau 2 : MTU = 620"), (8.4, 11.8, "Réseau 3 : MTU = 1500")):
    a.plot([x0, x1], [4.6, 4.6], color="black", lw=2); a.text((x0 + x1) / 2, 4.8, t, ha="center")
for x, n in ((4.0, "R1"), (8.0, "R2")):
    a.add_patch(plt.Circle((x, 4.6), 0.3, fc="white", ec=B, lw=1.3)); a.text(x, 4.6, n, ha="center", va="center", fontsize=8.5)
def dg(x, y, w, t, h=0.45):
    a.add_patch(plt.Rectangle((x, y), 0.45, h, fc=Y, ec=B, lw=1)); a.text(x + 0.22, y + h / 2, "H", ha="center", va="center", fontsize=8)
    a.add_patch(plt.Rectangle((x + 0.45, y), w, h, fc="white", ec=B, lw=1)); a.text(x + 0.45 + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8.5)
dg(0.3, 3.4, 2.8, "données : 1400 octets")
a.text(0.3, 2.9, "H : en-tête IP (20 octets)", fontsize=8, color="#555")
FR = [("EF1 : 600 octets", "M = 1 ; dépl = 0", "FO = 0"), ("EF2 : 600 octets", "M = 1 ; dépl = 600", "FO = 75"), ("EF3 : 200 octets", "M = 0 ; dépl = 1200", "FO = 150")]
for k, (t, e, fo) in enumerate(FR):
    y = 3.4 - k * 0.75
    dg(4.5, y, 2.0 if k < 2 else 1.4, t)
    dg(8.5, y, 2.0 if k < 2 else 1.4, t)
    a.text(4.5, y - 0.22, e, fontsize=7.8, color=B)
    a.text(7.05, y + 0.2, fo, fontsize=7.8, color=G)
a.text(0.3, 0.9, "Chaque fragment a son propre en-tête IP : 20 + 600 = 620 octets ≤ MTU du réseau 2.\nM : bit More fragments (1 : d'autres fragments suivent).\nLe déplacement (dépl) est relatif au datagramme initial ; dans l'en-tête, le champ FO le code en unités de 8 octets.\nLes fragments ne sont pas réassemblés par R2 : c'est la machine destinataire qui réassemble.", fontsize=8, va="top")
fig.tight_layout(); fig.savefig("04-fragmentation.svg")
