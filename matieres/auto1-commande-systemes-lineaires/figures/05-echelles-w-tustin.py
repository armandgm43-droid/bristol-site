"""AUTO1 ch. 5 — Correspondance entre la pulsation omega, la pseudo-pulsation nu de la transformation en W
(nu = tan(pi omega / omega_e), sans unité) et la pulsation nu' de Tustin (nu' = (omega_e/pi) nu, en rad/s).
D'après le support [synthese-freq, p. 3-4 et 6] et les notes externes [notes-2023-cours-ancien, p. 86 et 88],
redessinée sous forme de courbe (calcul de Claude). Régénérer : python 05-echelles-w-tustin.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"
x = np.logspace(-4, np.log10(0.4999), 800)          # omega / omega_e
nu = np.tan(np.pi * x)                               # pseudo-pulsation W
fig, ax = plt.subplots(figsize=(7.8, 4.0))
ax.loglog(x, nu / np.pi, color=BLEU, lw=1.8, label=r"$\nu'/\omega_e = \frac{1}{\pi}\tan(\pi\omega/\omega_e)$ (Tustin)")
ax.loglog(x, x, color=GRIS, ls="--", lw=1.1, label=r"$\nu' = \omega$ (droite de référence)")
ax.axvline(0.25, color=ROUGE, ls=":", lw=1); ax.text(0.25, 3e-4, r"$\omega = \omega_e/4$" "\n" r"$\nu = 1$, $\nu' = \omega_e/\pi$", color=ROUGE, ha="right", fontsize=8.5)
ax.axvline(0.5, color="black", ls="-", lw=0.8); ax.text(0.5, 3e-4, r" $\omega_e/2$", fontsize=8.5)
ax.set_xlabel(r"$\omega/\omega_e$"); ax.set_ylabel(r"$\nu'/\omega_e$")
ax.set_xlim(1e-4, 0.8); ax.set_ylim(1e-4, 30)
sec = ax.secondary_yaxis("right", functions=(lambda y: np.pi * y, lambda n: n / np.pi)); sec.set_ylabel(r"$\nu = \tan(\pi\omega/\omega_e)$ (W, sans unité)")
ax.legend(frameon=False, fontsize=8.5, loc="upper left"); ax.spines[["top"]].set_visible(False)
ax.grid(True, which="major", color="#ddd", lw=0.6)
fig.tight_layout(); fig.savefig("05-echelles-w-tustin.svg")
