"""Figure — Barème indicatif de la grille d'évaluation de PROJ1 (2026-2027), critère par critère.
D'après la grille d'évaluation [grille, p. 1] ; libellés abrégés. Le regroupement par couleur
(séances / rapport et figures / appréciation) est ajouté par Bristol (Complément)."""
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from pathlib import Path

plt.rcParams.update({
    "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "font.size": 10,
    "axes.grid": True, "grid.color": "#DADADA", "grid.linewidth": 0.6,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False,
    "svg.hashsalt": "bristol",
})
BLEU, VERT, ORANGE = "#2B59C3", "#1B9E77", "#E08A1E"
GRIS = "#7E889B"

# (libellé abrégé, barème indicatif /20, groupe)
criteres = [
    ("1. Planifier et suivre le projet", 0.5, "s"),
    ("2. Choisir les outils (théorie, simulation, mesure)", 0.5, "s"),
    ("3. Exploiter la documentation technique", 0.5, "s"),
    ("4. Formaliser (analyse, découpage fonctionnel)", 1.0, "r"),
    ("5. Proposer des solutions judicieuses et justifiées", 2.0, "r"),
    ("6. Demander de l'aide de façon structurée", 1.0, "s"),
    ("7. Exploiter les pistes et conseils", 1.5, "s"),
    ("8. Diagnostiquer un problème expérimental", 2.0, "s"),
    ("9. Planifier et mener les relevés de validation", 1.5, "s"),
    ("10. Présenter la démarche par écrit (rapport)", 4.0, "r"),
    ("11. Concevoir le circuit imprimé et l'assembler", 0.5, "s"),
    ("12. Réaliser des figures claires", 0.5, "r"),
    ("13. Situer l'avancement / cahier des charges", 0.5, "r"),
    ("Appréciation générale de l'encadrant", 4.0, "a"),
]
couleur = {"s": BLEU, "r": VERT, "a": ORANGE}
nom = {"s": "surtout visible en séance", "r": "surtout visible dans le rapport", "a": "appréciation générale"}

fig, ax = plt.subplots(figsize=(7.6, 4.6))
y = list(range(len(criteres)))[::-1]
for yi, (lib, pts, g) in zip(y, criteres):
    ax.barh(yi, pts, color=couleur[g], height=0.62)
    ax.text(pts + 0.06, yi, f"{pts:g}".replace(".", ","), va="center", fontsize=9)
ax.set_yticks(y)
ax.set_yticklabels([c[0] for c in criteres], fontsize=9)
ax.set_xlabel("Barème indicatif (points sur 20)")
ax.set_xlim(0, 4.6)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:g}".replace(".", ",")))
ax.grid(axis="y", visible=False)
for g in ("s", "r", "a"):
    ax.barh([], [], color=couleur[g], label=nom[g])
ax.legend(loc="lower right", fontsize=8.5, title="Regroupement (ajouté)", title_fontsize=8.5)
fig.tight_layout()
fig.savefig(Path(__file__).with_suffix(".svg"))
