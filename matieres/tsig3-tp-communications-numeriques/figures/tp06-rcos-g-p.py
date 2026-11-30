"""TSIG3 TP « Racine de cosinus surélevé » — Réponse impulsionnelle g(t) et cascade p = g ∗ g_a, échantillons tous les Ts marqués. (Complément).
Filtre : même formule et même normalisation (énergie unité) que rcosdesign(alpha, span, Fse, 'sqrt') de MATLAB.
Paramètres de l'énoncé : Ts = 1 µs, Fe = 10 MHz, Fse = 10, alpha = 0,5, span = 8 (Tg = 4 Ts)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ORANGE, GRIS = "#2B4C9B", "#C2410C", "#7E889B"


def rcosdesign_sqrt(beta, span, sps):
    t = np.arange(-span * sps / 2, span * sps / 2 + 1) / sps
    b = np.zeros_like(t)
    i0 = np.abs(t) < 1e-9
    b[i0] = -1 / (np.pi * sps) * (np.pi * (beta - 1) - 4 * beta)
    ic = np.abs(np.abs(4 * beta * t) - 1) < 1e-9
    b[ic] = 1 / (2 * np.pi * sps) * (np.pi * (beta + 1) * np.sin(np.pi * (beta + 1) / (4 * beta))
                                     - 4 * beta * np.sin(np.pi * (beta - 1) / (4 * beta))
                                     + np.pi * (beta - 1) * np.cos(np.pi * (beta - 1) / (4 * beta)))
    k = ~i0 & ~ic
    tk = t[k]
    b[k] = -4 * beta / sps * (np.cos((1 + beta) * np.pi * tk) + np.sin((1 - beta) * np.pi * tk) / (4 * beta * tk)) \
        / (np.pi * ((4 * beta * tk) ** 2 - 1))
    return b / np.sqrt(np.sum(b ** 2))


Ts, Fe, Fse, alpha, span = 1e-6, 10e6, 10, 0.5, 8
Te = 1 / Fe
g = rcosdesign_sqrt(alpha, span, Fse)
p = np.convolve(g, np.conj(g[::-1]))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4))
tg = np.arange(len(g)) * Te * 1e6
a1.plot(tg, g, color=BLEU, lw=1.5)
a1.stem(tg[::Fse], g[::Fse], linefmt=ORANGE, markerfmt="o", basefmt=" ")
a1.set_title("g(t) : racine de cosinus surélevé (81 échantillons)", fontsize=9.5)
tp = np.arange(len(p)) * Te * 1e6
a2.plot(tp, p, color=BLEU, lw=1.5)
a2.stem(tp[::Fse], p[::Fse], linefmt=ORANGE, markerfmt="o", basefmt=" ")
a2.set_title("p = g ∗ g_a : cosinus surélevé (maximum en 8 µs)", fontsize=9.5)
for a in (a1, a2):
    a.set_xlabel("t (µs)")
    a.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("tp06-rcos-g-p.svg")

