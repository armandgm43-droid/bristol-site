"""EANA2 ch. 3 — Recherche dichotomique d'un CAN à approximations successives (SAR) 3 bits.
D'après le support [can, p. 120], recalculée : V_in = 0,70 V_ref, résultat 101."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, GRIS = "#2B4C9B", "#7E889B"
N, vin = 3, 0.70
code, vda, essais = 0, [], []
for i in range(N):
    essai = code | (1 << (N - 1 - i))
    v = essai / 2**N
    vda.append(v); essais.append(essai)
    if vin >= v:
        code = essai
vda.append(code / 2**N)
fig, ax = plt.subplots(figsize=(6.5, 3.2))
x = np.arange(len(vda) + 1)
ax.step(x, vda + [vda[-1]], where="post", color=BLEU, lw=2, label=r"$V_{D/A}$")
ax.axhline(vin, color=GRIS, ls="--", lw=1.2); ax.text(4.05, vin + 0.01, r"$V_{in}$", color=GRIS)
for i, (e, v) in enumerate(zip(essais, vda)):
    verdict = "garde" if vin >= v else "rejette"
    ax.text(i + 0.5, v + 0.02, f"{format(e, '03b')} ({verdict})", ha="center", fontsize=8)
ax.text(3.5, vda[-1] - 0.06, f"résultat {format(code, '03b')}", ha="center", fontsize=8, color=BLEU)
ax.set_xticks([0.5, 1.5, 2.5, 3.5]); ax.set_xticklabels(["1. (MSB)", "2.", "3. (LSB)", "final"])
ax.set_yticks([k / 8 for k in range(9)]); ax.set_yticklabels(["0"] + [f"{k}/8" for k in range(1, 8)] + ["1"])
ax.set_ylabel(r"Tension (en $V_{ref}$)"); ax.set_xlabel("Itérations")
ax.set_xlim(0, 4.4); ax.set_ylim(0.3, 0.92); ax.grid(alpha=0.3, axis="y")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("03-sar-recherche.svg")
print("code", format(code, "03b"))
