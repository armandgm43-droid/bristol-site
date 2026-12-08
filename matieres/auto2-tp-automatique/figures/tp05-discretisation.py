"""AUTO2, TP 5 : réponses indicielles simulées de l'asservissement de vitesse du moteur Parvex
(G(p) = k/p, PI tel que wu = 3 rad/s et Mphi = 45°). Le produit K0*k est le même pour les deux
disques : les réponses normalisées ne dépendent pas de l'inertie.
Gauche : PI continu et sa discrétisation directe en Delta (p -> (z-1)/(Te z)) pour Te = 10, 50, 300 ms.
Droite : PI continu, Delta à Te = 300 ms et régulateur synthétisé en W à Te = 300 ms.
La sortie d'un intégrateur attaqué par un bloqueur d'ordre zéro est affine entre deux échantillons :
on trace les échantillons reliés par des segments.
Régénérer : python tp05-discretisation.py  ->  tp05-discretisation.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})

wu, k = 3.0, 15.0
K0, wi = wu / (k * np.sqrt(2)), wu            # PI continu : wi = wu, K0 k = wu / sqrt(2)


def continuous(t):
    """Réponse indicielle exacte de T(p) = K0k(p + wi) / (p^2 + K0k p + K0k wi)."""
    a1, a0 = K0 * k, K0 * k * wi
    wn = np.sqrt(a0); z = a1 / (2 * wn); wd = wn * np.sqrt(1 - z ** 2)
    # y = 1 - e^{-z wn t}(cos wd t + c sin wd t), avec c tel que y'(0+) = K0k
    c = (z * wn - a1) / wd
    return 1 - np.exp(-z * wn * t) * (np.cos(wd * t) + c * np.sin(wd * t))


def discrete(b0, b1, Te, n):
    """Boucle K(z) = (b0 z + b1)/(z - 1), G0(z) = k Te/(z - 1), consigne échelon unité."""
    y = np.zeros(n); u = 0.0; e_prev = 0.0
    for i in range(n - 1):
        e = 1.0 - y[i]
        u = u + b0 * e + b1 * e_prev           # équation récurrente du PI discret
        e_prev = e
        y[i + 1] = y[i] + k * Te * u           # intégrateur + bloqueur d'ordre zéro
    return y


t = np.linspace(0, 6, 3001)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.6), sharey=True)
for ax in (ax1, ax2):
    ax.plot(t, continuous(t), color="#18181B", lw=1.2, ls="--", label="PI continu")
cols = {0.01: "#8EA8F5", 0.05: "#2F54C8", 0.3: "#C2410C"}
for Te in (0.01, 0.05, 0.3):
    n = int(6 / Te) + 1
    y = discrete(K0 * (1 + wi * Te), -K0, Te, n)
    lab = f"$\\Delta$, $T_e = {int(Te * 1000)}$ ms"
    ax1.plot(np.arange(n) * Te, y, color=cols[Te], lw=1.5, label=lab, marker="o" if Te == 0.3 else None, ms=3)
    if Te == 0.3:
        ax2.plot(np.arange(n) * Te, y, color=cols[Te], lw=1.5, label=lab, marker="o", ms=3)
# synthèse en W à Te = 0,3 s
Te = 0.3
nu = np.tan(wu * Te / 2)
pG = -90 - np.degrees(np.arctan(nu))
x = np.tan(np.radians(-135 - pG + 90))       # nu_u / nu_i
nui = nu / x
mG = k * Te / 2 * np.sqrt(1 + nu ** 2) / nu
K0w = 1 / (mG * np.sqrt(1 + x ** 2) / x)
n = int(6 / Te) + 1
yw = discrete(K0w * (1 + nui), -K0w * (1 - nui), Te, n)
ax2.plot(np.arange(n) * Te, yw, color="#15803D", lw=1.5, marker="s", ms=3, label="synthèse en W, $T_e = 300$ ms")
for ax in (ax1, ax2):
    ax.axhline(1, color="#A1A1AA", lw=0.8)
    ax.set_xlabel("Temps (s)")
    ax.set_xlim(0, 6); ax.set_ylim(0, 1.7)
    ax.grid(True, color="#E4E4E7", lw=0.6)
    ax.legend(fontsize=8, frameon=False, loc="lower right")
ax1.set_ylabel("Vitesse $y$ (échelon de consigne unité)")
fig.tight_layout()
fig.savefig("tp05-discretisation.svg")
print(f"K0={K0:.4f} nu_u={nu:.4f} nu_i={nui:.4f} K0w={K0w:.4f}")
