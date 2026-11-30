"""EANA2 TP bruit — Part de chaque source dans la VQM de bruit en sortie (Complément).
Mêmes montages et même modèle de l'OPA227 que tp01-dsp-sortie.py [tp-bruit, p. 12-13] ;
VQM intégrées de 1 Hz à 1 MHz, T = 300 K."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})

k, T = 1.380649e-23, 300.0
FKT = 4 * k * T
f = np.logspace(0, 6, 200001)
w = 2 * np.pi * f
en2 = (3e-9) ** 2 * (1 + 3.0 / f)
in2 = (0.4e-12) ** 2 * (1 + 300.0 / f)
A = 10 ** 8 / (1 + 1j * f / (8e6 / 10 ** 8))
integre = getattr(np, "trapezoid", None) or np.trapz


def contributions(R1, R2, R3, C2=0.0, R4=None, C4=None):
    Zf = 1 / (1 / R2 + 1j * w * C2)
    corr = 1 / (1 + 1 / (A * R1 / (R1 + Zf)))
    NG = (1 + Zf / R1) * corr
    H = 1 / (1 + 1j * w * R4 * C4) if R4 else 1.0
    c = {
        "e_n (AOP)": en2 * abs(NG * H) ** 2,
        "R1": FKT * R1 * abs(Zf / R1 * corr * H) ** 2,
        "R2": FKT / R2 * abs(Zf * corr * H) ** 2,
        "R3": FKT * R3 * abs(NG * H) ** 2,
        "i_n± (AOP)": in2 * abs(Zf * corr * H) ** 2 + in2 * R3 ** 2 * abs(NG * H) ** 2,
        "R4": FKT * (R4 or 0.0) * abs(H) ** 2 * np.ones_like(f),
    }
    return {n: integre(v, f) for n, v in c.items()}


C2 = 1 / (2 * np.pi * 100e3 * 1e3)
C4 = 1 / (2 * np.pi * 10e3 * 1e3)
montages = [
    ("III inverseur", contributions(1e3, 100e3, 0)),
    ("IV filtre 1", contributions(1e3, 100e3, 1e3, C2=C2)),
    ("IV filtre 2", contributions(1e3, 100e3, 1e3, R4=10e3, C4=C4)),
]
sources = ["R1", "e_n (AOP)", "R3", "R2", "i_n± (AOP)", "R4"]
couleurs = ["#2B4C9B", "#C2410C", "#E8A23A", "#7E889B", "#51607E", "#B4BAC6"]
fig, ax = plt.subplots(figsize=(8, 3.2))
for i, (nom, c) in enumerate(montages):
    tot = sum(c.values())
    g = 0.0
    for s, col in zip(sources, couleurs):
        p = 100 * c[s] / tot
        ax.barh(i, p, left=g, color=col, label=s if i == 0 else None)
        if p > 4:
            ax.text(g + p / 2, i, f"{p:.0f} %", ha="center", va="center", color="white", fontsize=9)
        g += p
    ax.text(101, i, f"{np.sqrt(tot) * 1e6:.1f} µV".replace(".", ","), va="center", fontsize=9)
ax.set_yticks(range(3), [m[0] for m in montages])
ax.invert_yaxis()
ax.set_xlim(0, 112)
ax.set_xlabel("part de la VQM de bruit en sortie (%) ; à droite : valeur efficace totale")
ax.legend(ncol=6, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, 1.22), frameon=False)
fig.tight_layout()
fig.savefig("tp01-contributions.svg")
