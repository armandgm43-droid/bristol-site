"""EANA1 ch. 1 — Les régimes d'un circuit commuté, sur l'exemple des notes externes [notes-2023, p. 1].
(a) Circuit : ABSENT des notes, reconstruit par Claude (hypothèse) : source U, interrupteur K fermé à t = 0,
    condensateur C en série, résistance R vers la masse, Vout aux bornes de R. Tracé entier en pointillés gris.
(b) Vout(t) : découpage en régimes (repos, impulsionnel, transitoire, permanent) d'après les notes ;
    la courbe elle-même (U e^{-t/RC}) est un complément (pointillés gris).
Régénérer : python3 01-regimes-chronogramme.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
GRIS, ENCRE = "#7E889B", "#2B4C9B"

fig, (axc, axt) = plt.subplots(1, 2, figsize=(9.2, 3.4), gridspec_kw={"width_ratios": [1, 1.35]})

# (a) circuit reconstruit
kw = dict(color=GRIS, ls="--", lw=1.3)
axc.set_xlim(-0.6, 6.4); axc.set_ylim(-0.9, 4.4); axc.set_aspect("equal"); axc.axis("off")
# source U (gauche), verticale
axc.plot([0, 0], [0, 1.1], **kw); axc.plot([0, 0], [1.9, 3], **kw)
axc.plot([-0.4, 0.4], [1.6, 1.6], **kw); axc.plot([-0.22, 0.22], [1.35, 1.35], **kw)
axc.text(-0.55, 1.5, "$U$", ha="right", va="center", color=GRIS)
# fil haut jusqu'à K
axc.plot([0, 1.2], [3, 3], **kw)
axc.plot([1.2, 2.0], [3, 3.45], **kw)            # lame ouverte
axc.plot([2.1, 2.6], [3, 3], **kw)
axc.plot(1.2, 3, "o", mfc="white", mec=GRIS, ms=4); axc.plot(2.1, 3, "o", mfc="white", mec=GRIS, ms=4)
axc.text(1.65, 3.45, "$K$ (fermé à $t=0$)", ha="center", va="bottom", color=GRIS, fontsize=9)
# condensateur horizontal
axc.plot([2.6, 3.1], [3, 3], **kw)
axc.plot([3.1, 3.1], [2.6, 3.4], **kw); axc.plot([3.35, 3.35], [2.6, 3.4], **kw)
axc.plot([3.35, 4.6], [3, 3], **kw); axc.text(3.22, 3.5, "$C$", ha="center", color=GRIS)
# résistance verticale
axc.plot([4.6, 4.6], [3, 2.2], **kw)
axc.add_patch(plt.Rectangle((4.4, 0.9), 0.4, 1.3, fill=False, ec=GRIS, ls="--", lw=1.3))
axc.plot([4.6, 4.6], [0.9, 0], **kw); axc.text(4.95, 1.55, "$R$", va="center", color=GRIS)
axc.plot([0, 4.6], [0, 0], **kw)
axc.plot([2.4, 2.4], [0, -0.3], **kw)
for i, w in enumerate((0.3, 0.2, 0.1)):
    axc.plot([2.4 - w, 2.4 + w], [-0.3 - 0.12 * i] * 2, color=GRIS, lw=1.3)
# Vout
axc.annotate("", xy=(5.8, 3), xytext=(5.8, 0), arrowprops=dict(arrowstyle="->", color=GRIS, ls="--"))
axc.plot([4.6, 5.8], [3, 3], color=GRIS, lw=0.6, ls=":"); axc.plot([4.6, 5.8], [0, 0], color=GRIS, lw=0.6, ls=":")
axc.text(5.95, 1.5, "$V_{out}$", va="center", color=GRIS)
axc.set_title("(a) circuit supposé (absent des notes)", fontsize=9.5, color=GRIS, pad=2)

# (b) chronogramme
t = np.linspace(0, 5, 500)
axt.plot([-1.5, 0], [0, 0], color=GRIS, ls="--", lw=1.5)
axt.plot([0, 0], [0, 1], color=GRIS, ls="--", lw=1.0)
axt.plot(t, np.exp(-t), color=GRIS, ls="--", lw=1.5)
axt.plot(0, 1, "o", color=ENCRE, ms=5)
axt.axhline(0, color="k", lw=0.5)
axt.set_xlim(-1.5, 5.2); axt.set_ylim(-0.12, 1.35)
axt.set_yticks([0, 1]); axt.set_yticklabels(["0", "$U$"])
axt.set_xticks([0, 1]); axt.set_xticklabels(["$0$", "$RC$"])
axt.set_xlabel("$t$"); axt.set_ylabel("$V_{out}(t)$")
axt.spines[["top", "right"]].set_visible(False)
for x0, x1, nom, y in ((-1.5, -0.05, "repos\n(permanent)\n$t<0$", 1.12),
                      (0.25, 3.2, "transitoire\n$t>0$", 1.12), (3.4, 5.2, "permanent\n$t\\to+\\infty$", 1.12)):
    axt.annotate("", xy=(x0, y - 0.1), xytext=(x1, y - 0.1), arrowprops=dict(arrowstyle="<->", color=ENCRE, lw=0.8))
    axt.text((x0 + x1) / 2, y - 0.07, nom, ha="center", va="bottom", color=ENCRE, fontsize=8.5)
axt.annotate("impulsionnel\n$t=0^+$", xy=(0.03, 1.0), xytext=(0.6, 0.55), color=ENCRE, fontsize=8.5,
             arrowprops=dict(arrowstyle="->", color=ENCRE, lw=0.8))
axt.set_title("(b) régimes successifs", fontsize=9.5)
fig.tight_layout()
fig.savefig("01-regimes-chronogramme.svg")
