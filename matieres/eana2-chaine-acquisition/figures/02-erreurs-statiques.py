"""EANA2 ch. 2 — Erreurs statiques d'un CAN 3 bits : offset, gain, non-linéarités (DNL, INL),
code manquant et non-monotonie. D'après le support [can, p. 59-64], redessinée avec des transitions
choisies par Claude (valeurs illustratives). En pointillés gris : caractéristique idéale (décalée de 1/2 LSB)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
ORANGE, GRIS = "#D9822B", "#7E889B"
ideal = np.array([0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5])     # transitions idéales (en LSB) des codes 1 à 7
cas = {
    "Offset (p. 59)": ideal + 0.5,
    "Gain (p. 60)": ideal * 1.15,
    "DNL et INL (p. 61-62)": np.array([0.5, 1.2, 2.6, 3.3, 4.9, 5.6, 6.5]),
    "Code manquant 100 (p. 63)": np.array([0.5, 1.5, 2.5, 4.5, 4.5, 5.5, 6.5]),
}
def marches(tr, vmax=8.0):
    x = [0.0]; y = [0]
    for k, t in enumerate(tr, start=1):
        x += [t, t]; y += [k - 1, k]
    x.append(vmax); y.append(len(tr))
    return np.array(x), np.array(y)
fig, ax = plt.subplots(1, 4, figsize=(11, 3.0), sharey=True)
for a, (titre, tr) in zip(ax, cas.items()):
    xi, yi = marches(ideal); a.plot(xi, yi, color=GRIS, ls="--", lw=1.1)
    xr, yr = marches(tr); a.plot(xr, yr, color=ORANGE, lw=1.8)
    a.set_title(titre, fontsize=9); a.set_xlim(0, 8); a.set_xticks(range(0, 9))
    a.set_xlabel(r"$V_{in}$ (en $V_{LSB}$)"); a.grid(alpha=0.3)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_yticks(range(8)); ax[0].set_yticklabels([format(k, "03b") for k in range(8)])
ax[0].set_ylabel(r"$D_{out}$")
fig.tight_layout(); fig.savefig("02-erreurs-statiques.svg")
# DNL et INL du cas 3 (pour le texte)
tr = cas["DNL et INL (p. 61-62)"]
dnl = np.diff(tr) - 1; inl = tr - ideal
print("DNL codes 1..6:", np.round(dnl, 2)); print("INL transitions 1..7:", np.round(inl, 2))
