"""AUTO1 ch. 6 — Implantation en cascade (C(z) d'ordre 6 sous forme directe) et en parallèle (somme de
5 éléments simples C1(z) ... C5(z), Te = 0,005 s) du régulateur de l'exemple.
D'après le support [implantation, p. 5-7 et 12-13], redessiné. Régénérer : python 06-implantation.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU = "#2B4C9B"
fig, ax = plt.subplots(figsize=(9.4, 5.2))
ax.set_xlim(0, 11); ax.set_ylim(0, 7.2); ax.axis("off")
def bloc(x, y, w, h, txt, fs=9.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc="white", ec=BLEU, lw=1.3))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs)
def fl(x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=1.0, color="black"))
ax.text(0.1, 6.9, "Implantation en cascade (forme directe)", fontsize=10, weight="bold")
bloc(2.0, 5.85, 7.0, 0.7, r"$C(z) = \dfrac{1259 z^6 - 3176 z^5 + \dots - 393{,}7}{z^6 - 2{,}227 z^5 + \dots + 0{,}1273}$", 9)
fl(0.6, 6.2, 2.0, 6.2); ax.text(0.7, 6.3, r"$\varepsilon[kT]$", fontsize=9.5)
fl(9.0, 6.2, 10.6, 6.2); ax.text(9.6, 6.3, "$u[kT]$", fontsize=9.5)
ax.text(5.5, 5.5, "6 échantillons précédents ; pôles proches de 1, coefficients mal conditionnés", ha="center", fontsize=8.5, color="#444")
ax.text(0.1, 4.75, "Implantation en parallèle (éléments simples)", fontsize=10, weight="bold")
el = [r"$C_1(z) = \dfrac{867{,}1 z^2 - 19{,}23 z - 886{,}4}{z^2 + 1{,}081 z + 0{,}3402}$",
      r"$C_2(z) = \dfrac{264{,}5 z + 264{,}5}{z - 0{,}3745}$",
      r"$C_3(z) = \dfrac{88{,}26 z + 88{,}26}{z - 0{,}9093}$",
      r"$C_4(z) = \dfrac{-21{,}48 z - 21{,}48}{z - 0{,}9932}$",
      r"$C_5(z) = \dfrac{38{,}52 z + 38{,}52}{z - 1}$"]
ys = [4.0, 3.2, 2.4, 1.6, 0.8]
ax.plot([1.2, 1.2], [ys[-1], ys[0]], color="black", lw=1.0); ax.plot([0.4, 1.2], [2.4, 2.4], color="black", lw=1.0)
ax.text(0.3, 2.55, r"$\varepsilon[kT]$", fontsize=9.5)
ax.add_patch(Circle((9.2, 2.4), 0.22, fc="white", ec="black", lw=1.1)); ax.text(9.2, 2.4, r"$\Sigma$", ha="center", va="center")
for y, t in zip(ys, el):
    fl(1.2, y, 2.6, y); bloc(2.6, y - 0.32, 5.2, 0.64, t, 8.5)
    ax.plot([7.8, 8.6], [y, y], color="black", lw=1.0); fl(8.6, y, 9.02, 2.4 + (y - 2.4) * 0.15)
fl(9.42, 2.4, 10.6, 2.4); ax.text(9.7, 2.5, "$u[kT]$", fontsize=9.5)
ax.text(5.2, 0.1, "au plus 2 échantillons précédents par élément ; coefficients mieux conditionnés", ha="center", fontsize=8.5, color="#444")
fig.tight_layout(); fig.savefig("06-implantation.svg")
