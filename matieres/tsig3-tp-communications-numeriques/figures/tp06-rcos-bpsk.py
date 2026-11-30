"""TSIG3 TP « Racine de cosinus surélevé » — 10 symboles BPSK : signal mis en forme s_l(t) et sortie du filtre adapté r_l(t) avec les échantillons r_n. (Complément).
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

rng = np.random.default_rng(3)
Ns = 10
s = 2 * rng.integers(0, 2, Ns) - 1
up = np.zeros(Ns * Fse)
up[::Fse] = s
sl = np.convolve(up, g)
rl = np.convolve(sl, g[::-1])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
tl = np.arange(len(sl)) * Te * 1e6
im = 4 * Fse + np.arange(Ns) * Fse
a1.plot(tl, sl, color=BLEU, lw=1.5, label="s_l(t) (180 échantillons)")
a1.stem(tl[im], s * g.max(), linefmt=ORANGE, markerfmt="o", basefmt=" ", label="s_m · max(g) en T_g + mT_s")
a1.set_ylabel("s_l(t)")
a1.legend(fontsize=8.5, loc="upper right")
tr = np.arange(len(rl)) * Te * 1e6
idx = len(g) - 1 + np.arange(Ns) * Fse
a2.plot(tr, rl, color=BLEU, lw=1.5, label="r_l(t), sortie du filtre adapté")
a2.stem(tr[idx], rl[idx], linefmt=ORANGE, markerfmt="o", basefmt=" ", label="r_n (≈ ±R_g(0) = ±1), à partir de 8 µs")
a2.set_ylabel("r_l(t)")
a2.set_xlabel("t (µs)")
a2.legend(fontsize=8.5, loc="upper right")
for a in (a1, a2):
    a.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("tp06-rcos-bpsk.svg")
