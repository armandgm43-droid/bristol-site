"""EAEP1 ch. 7 — Spectres de v : commande décalée de 60° et MLI calculée à 5 angles (18°, 27°, 37°, 53°, 57°).
Amplitudes des harmoniques en % de leur fondamental, calculées par série de Fourier :
décalée : V_k ∝ cos(k·30°)/k ; MLI : V_k ∝ [cos kα1 − cos kα2 + cos kα3 − cos kα4 + cos kα5]/k.
D'après le support [cours, p. 136] et le TD [td, p. 33], recalculée."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU = "#29A3DA"
k = np.arange(1, 31, 2)
dec = np.abs(np.cos(np.radians(30 * k)) / k); dec = 100 * dec / dec[0]
al = np.radians([18, 27, 37, 53, 57]); sg = np.array([1, -1, 1, -1, 1])
mli = np.abs(np.array([np.sum(sg * np.cos(n * al)) / n for n in k])); mli = 100 * mli / mli[0]
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for a, y, t in [(ax[0], dec, "Commande décalée de 60°"), (ax[1], mli, "MLI calculée (5 angles)")]:
    a.bar(k, y, width=0.6, color=BLEU); a.set_xticks(k); a.set_title(t, fontsize=10)
    a.set_xlabel("rang"); a.spines[["top", "right"]].set_visible(False); a.grid(axis="y", alpha=0.3)
ax[0].set_ylabel("amplitude (% du fondamental)")
fig.tight_layout(); fig.savefig("07-spectres-mli.svg")
print(dict(zip(k, mli.round(1))))
