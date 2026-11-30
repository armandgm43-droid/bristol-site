"""TSIG3 TP « Racine de cosinus surélevé » — |G(f)|² normalisé en dB pour alpha = 0,1 ; 0,5 ; 1 (span = 8), bande ±(1+alpha)/(2Ts). (Complément).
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

Nfft = 1024
f = np.arange(-Nfft // 2, Nfft // 2) * Fe / Nfft
fig, ax = plt.subplots(figsize=(8, 3.8))
for a_, c, ls in [(0.1, GRIS, "--"), (0.5, BLEU, "-"), (1.0, ORANGE, "-.")]:
    G2 = np.abs(np.fft.fftshift(np.fft.fft(rcosdesign_sqrt(a_, span, Fse), Nfft))) ** 2
    ax.plot(f / 1e6, 10 * np.log10(G2 / G2.max()), color=c, ls=ls, lw=1.5,
            label=f"α = {a_:.1f}".replace(".", ",") + f" : bande ±{(1 + a_) / 2:.2f} MHz".replace(".", ","))
B = (1 + alpha) / (2 * Ts) / 1e6
for x in (-B, B):
    ax.axvline(x, color=BLEU, lw=0.7, ls=":")
ax.axhline(-3, color="black", lw=0.5, ls=":")
ax.set_xlim(-2, 2)
ax.set_ylim(-80, 5)
ax.set_xlabel("f (MHz) ; pointillés bleus : ±(1+α)/(2Ts) = ±0,75 MHz pour α = 0,5")
ax.set_ylabel("|G(f)|² normalisé (dB)")
ax.grid(alpha=0.3)
ax.legend(fontsize=8.5, loc="lower center")
fig.tight_layout()
fig.savefig("tp06-rcos-spectre.svg")

