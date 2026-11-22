"""NUMR1 ch. 1 — Exemple de transmission : encapsulation et fragmentation à l'émission.
D'après le support [tcpip-1, p. 48-60], redessinée (côté émission seulement)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
B, CT = "#2B4C9B", "#BFE3EA"
fig, a = plt.subplots(figsize=(8.5, 4.6)); a.set_xlim(0, 11); a.set_ylim(-0.6, 7.2); a.axis("off")
def ligne(x, y, champs):
    for c in champs:
        w = 0.55
        a.add_patch(plt.Rectangle((x, y), w, 0.5, fc=CT if c.startswith("T") else "white", ec=B, lw=1.1))
        a.text(x + w / 2, y + 0.25, c, ha="center", va="center", fontsize=8.5); x += w
def fl(p, q): a.annotate("", q, p, arrowprops=dict(arrowstyle="->", color=B, lw=1))
a.text(3.0, 6.7, "message m", ha="center"); a.text(5.2, 6.7, "couche 7 (application)", fontsize=8.5, color="#555")
fl((3.0, 6.55), (3.0, 6.05)); a.text(0.2, 6.25, "interface 6/7", fontsize=8, style="italic")
a.text(3.0, 5.8, "message M", ha="center"); a.text(5.2, 5.8, "couche 6 : présentation (m → M)", fontsize=8.5, color="#555")
fl((3.0, 5.65), (3.0, 5.15)); a.text(0.2, 5.35, "interface 5/6", fontsize=8, style="italic")
a.text(3.0, 4.9, "message M", ha="center"); a.text(5.2, 4.9, "couche 5 : session", fontsize=8.5, color="#555")
fl((2.8, 4.75), (1.85, 4.2)); fl((3.2, 4.75), (5.45, 4.2)); a.text(3.0, 4.3, "fragmentation", ha="center", fontsize=8, style="italic")
ligne(1.3, 3.6, ["H4", "M1"]); ligne(5.0, 3.6, ["H4", "M2"]); a.text(7.6, 3.75, "couche 4 : transport", fontsize=8.5, color="#555")
ligne(0.75, 2.6, ["H3", "H4", "M1"]); ligne(4.45, 2.6, ["H3", "H4", "M2"]); a.text(7.6, 2.75, "couche 3 : réseau", fontsize=8.5, color="#555")
ligne(0.2, 1.6, ["H2", "H3", "H4", "M1", "T2"]); ligne(3.9, 1.6, ["H2", "H3", "H4", "M2", "T2"]); a.text(7.6, 1.75, "couche 2 : liaison", fontsize=8.5, color="#555")
for x in (1.55, 5.25):
    fl((x + 0.27, 3.6), (x + 0.27, 3.1)); fl((x + 0.27, 2.6), (x + 0.27, 2.1))
a.plot([0.2, 10.6], [0.6, 0.6], color="black", lw=2.5); a.text(7.6, 0.8, "couche 1 : support physique (bits)", fontsize=8.5, color="#555")
fl((2.2, 1.6), (2.2, 0.65)); fl((5.9, 1.6), (5.9, 0.65))
a.text(0.2, -0.3, "H : header (en-tête) ; T : trailer (fin). En réception, opérations inverses : désencapsulation, puis défragmentation en couche 4.", fontsize=8, color="#555")
fig.tight_layout(); fig.savefig("01-encapsulation.svg")
