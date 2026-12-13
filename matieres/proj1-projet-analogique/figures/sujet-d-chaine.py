#!/usr/bin/env python3
"""Figure : chaîne de mesure de la sonde RTD trois fils (PROJ1, sujet D).

D'après le découpage fonctionnel du sujet (batterie, régulateur, référence,
source de courant, Pt100 et résistances de fil Rw, compensation de fil,
filtrage, décalage et mise à l'échelle), redessiné en blocs. Ajouts
(pointillés gris) : tension de décalage issue de la référence et réglages
d'étalonnage.

Usage : py -3.12 sujet-d-chaine.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'svg.fonttype': 'none'})
GRIS = '#7E889B'
FONDS = {'signal': '#DCE7F3', 'alim': '#F3E3C3', 'detect': '#F6D5D0', 'capteur': '#E4E4E7',
         'ajout': '#FFFFFF'}


def tracer(nom, largeur, hauteur, blocs, liaisons, textes=()):
    """blocs : {cle: (x, y, l, h, texte, genre)} ; genre 'ajout' = pointillés gris.
    liaisons : (liste de points, ajout?) ; la flèche est sur le dernier segment."""
    sortie = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), nom + '.svg')
    fig, ax = plt.subplots(figsize=(largeur * 0.78, hauteur * 0.78))
    for (x, y, l, h, t, g) in blocs.values():
        ajout = g == 'ajout'
        ax.add_patch(FancyBboxPatch((x, y), l, h, boxstyle='round,pad=0,rounding_size=0.08',
                                    facecolor=FONDS[g], edgecolor=GRIS if ajout else 'k',
                                    lw=0.9, ls='--' if ajout else '-'))
        ax.text(x + l / 2, y + h / 2, t, ha='center', va='center', fontsize=7.5,
                color='#4A5160' if ajout else 'k')
    for pts, ajout in liaisons:
        c = GRIS if ajout else 'k'
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=c, lw=0.9, ls='--' if ajout else '-')
        ax.annotate('', xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=0.9, shrinkA=0, shrinkB=0))
    for (x, y, t, kw) in textes:
        kw = dict(kw)
        kw.setdefault('fontsize', 7)
        ax.text(x, y, t, **kw)
    ax.set_xlim(0, largeur)
    ax.set_ylim(0, hauteur)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.savefig(sortie, format='svg', bbox_inches='tight', pad_inches=0.05)


B = {
 'bat': (0.3, 3.2, 1.4, 0.8, 'Batterie', 'alim'),
 'reg': (2.2, 3.2, 1.5, 0.8, 'Régulateur', 'alim'),
 'ref': (4.2, 3.2, 1.5, 0.8, 'Référence', 'alim'),
 'src': (2.2, 1.6, 1.7, 0.9, 'Source de\ncourant\n(≤ 500 µA)', 'signal'),
 'rtd': (4.5, 1.4, 1.8, 1.3, 'Pt100\n+ 3 fils (Rw)', 'capteur'),
 'comp': (7.0, 1.6, 1.8, 0.9, 'Compensation\nde fil', 'signal'),
 'filt': (9.4, 1.6, 1.4, 0.9, 'Passe-bas', 'signal'),
 'ech': (11.3, 1.6, 2.0, 0.9, "Décalage et\nmise à l'échelle", 'signal'),
 'etal': (11.3, 0.2, 2.0, 0.8, 'Réglages\n(zéro, gain)', 'ajout'),
}
L = [
 ([(1.7, 3.6), (2.2, 3.6)], False), ([(3.7, 3.6), (4.2, 3.6)], False),
 ([(4.95, 3.2), (4.95, 3.0), (3.05, 3.0), (3.05, 2.5)], False),
 ([(3.9, 2.05), (4.5, 2.05)], False), ([(6.3, 2.05), (7.0, 2.05)], False),
 ([(8.8, 2.05), (9.4, 2.05)], False), ([(10.8, 2.05), (11.3, 2.05)], False),
 ([(13.3, 2.05), (13.9, 2.05)], False), ([(12.3, 1.0), (12.3, 1.6)], True),
 ([(5.7, 3.6), (12.3, 3.6), (12.3, 2.5)], True),
]
T = [(13.95, 2.05, '0,5 V à 3,5 V\n(−25 °C à 125 °C)', {'va': 'center'}),
     (8.9, 3.7, 'décalage', {'color': GRIS})]
tracer('sujet-d-chaine', 15.6, 4.3, B, L, T)
