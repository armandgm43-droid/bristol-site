"""EAEP1 ch. 2 — Plans de sortie en grandeurs réduites x = L F Is / Ue du buck, du boost et du buck-boost.
D'après le support [cours, p. 23, 28, 38], recalculés :
buck : continu M = a, discontinu M = a^2/(a^2 + 2x), critique x = M(1-M)/2 ;
boost : continu M = 1/(1-a), discontinu M = 1 + a^2/(2x), critique x = (M-1)/(2 M^2) ;
buck-boost (|M|) : continu a/(1-a), discontinu a^2/(2x), critique x = |M|/(2(1+|M|)^2)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9.5, "svg.fonttype": "none"})
BLEU, NOIR, CRIT = "#29A3DA", "#222222", "#1F4E9E"
x = np.linspace(1e-4, 0.25, 800)
fig, ax = plt.subplots(1, 3, figsize=(10, 3.6))
# buck
for a in [0.1, 0.3, 0.5, 0.7, 0.9]:
    xc = a * (1 - a) / 2
    ax[0].plot(x[x >= xc], a + 0 * x[x >= xc], color=BLEU)
    xd = x[x <= xc]; ax[0].plot(xd, a**2 / (a**2 + 2 * xd), color=NOIR, lw=0.8)
    ax[0].text(0.252, a, rf"$\alpha$={a}", fontsize=8, va="center")
M = np.linspace(0, 1, 300); ax[0].plot(M * (1 - M) / 2, M, color=CRIT, lw=2.2)
ax[0].set_title("Buck"); ax[0].set_ylabel("$U_s/U_e$"); ax[0].set_ylim(0, 1.02)
# boost
for a in [0.2, 0.4, 0.6, 0.8]:
    Mc = 1 / (1 - a); xc = (Mc - 1) / (2 * Mc**2)
    ax[1].plot(x[x >= xc], Mc + 0 * x[x >= xc], color=BLEU)
    xd = x[x <= xc]; ax[1].plot(xd, 1 + a**2 / (2 * xd), color=NOIR, lw=0.8)
    ax[1].text(0.252, Mc, rf"$\alpha$={a}", fontsize=8, va="center")
M = np.linspace(1, 6, 300); ax[1].plot((M - 1) / (2 * M**2), M, color=CRIT, lw=2.2)
ax[1].set_title("Boost"); ax[1].set_ylabel("$U_s/U_e$"); ax[1].set_ylim(0, 6)
# buck-boost
for a in [0.2, 0.4, 0.6, 0.8]:
    Mc = a / (1 - a); xc = Mc / (2 * (1 + Mc)**2)
    ax[2].plot(x[x >= xc], -Mc + 0 * x[x >= xc], color=BLEU)
    xd = x[x <= xc]; ax[2].plot(xd, -a**2 / (2 * xd), color=NOIR, lw=0.8)
    ax[2].text(0.252, -Mc, rf"$\alpha$={a}", fontsize=8, va="center")
M = np.linspace(0, 6, 300); ax[2].plot(M / (2 * (1 + M)**2), -M, color=CRIT, lw=2.2)
ax[2].set_title("Buck-boost"); ax[2].set_ylabel("$U_s/U_e$"); ax[2].set_ylim(-6, 0.2)
for a_ in ax:
    a_.set_xlim(0, 0.25); a_.set_xlabel("$L F I_s / U_e$"); a_.grid(alpha=0.3)
    a_.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("02-plans-sortie.svg")
