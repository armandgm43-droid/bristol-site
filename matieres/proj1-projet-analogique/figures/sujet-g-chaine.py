#!/usr/bin/env python3
"""Figure : interface de capteur 4-20 mA deux fils (PROJ1, sujet G).

D'après le schéma du sujet (entrée U_sense directe ou filtrée si MLI,
commutateur S1, entrée U_hart filtrée, sommateur, source de courant commandée,
régulateur Vreg, protection, bornes Loop+ et Loop−), redessiné. Ajouts
(pointillés gris) : résistance de mesure du courant de boucle et alimentation
avec récepteur distant.

Usage : py -3.12 sujet-g-chaine.py [sortie.svg]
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
 'filt': (1.4, 1.5, 1.5, 0.8, 'Filtre\n(si MLI)', 'signal'),
 'fh': (1.4, 0.2, 1.5, 0.8, 'Filtre\n(HART, opt.)', 'signal'),
 's1': (3.4, 2.3, 0.9, 0.8, 'S1', 'capteur'),
 'som': (4.9, 2.3, 1.3, 0.8, 'Sommateur', 'signal'),
 'src': (6.8, 2.3, 1.9, 0.8, 'Source de courant\ncommandée', 'signal'),
 'rs': (6.8, 0.9, 1.9, 0.8, 'Mesure du\ncourant (R)', 'ajout'),
 'vreg': (6.8, 3.6, 1.9, 0.7, 'Vreg', 'alim'),
 'prot': (9.4, 0.6, 1.0, 3.7, 'Protec-\ntion', 'detect'),
 'rx': (11.9, 1.6, 1.6, 1.4, 'Bus 9 V à 36 V\n+ récepteur\n(R de charge)', 'ajout'),
}
L = [
 ([(0.3, 2.7), (3.4, 2.7)], False), ([(0.9, 2.7), (0.9, 1.9), (1.4, 1.9)], False),
 ([(2.9, 1.9), (3.85, 1.9), (3.85, 2.3)], False), ([(4.3, 2.7), (4.9, 2.7)], False),
 ([(0.3, 0.6), (1.4, 0.6)], False), ([(2.9, 0.6), (5.55, 0.6), (5.55, 2.3)], False),
 ([(6.2, 2.7), (6.8, 2.7)], False), ([(7.75, 2.3), (7.75, 1.7)], True),
 ([(8.7, 3.95), (9.4, 3.95)], False), ([(7.75, 3.6), (7.75, 3.1)], False),
 ([(7.75, 0.9), (7.75, 0.75), (9.4, 0.75)], False),
 ([(10.4, 3.95), (11.2, 3.95), (11.2, 2.7), (11.9, 2.7)], True),
 ([(11.9, 1.9), (11.2, 1.9), (11.2, 0.75), (10.4, 0.75)], True),
]
T = [(0.3, 2.8, 'U_sense', {'va': 'bottom'}), (0.3, 0.7, 'U_hart', {'va': 'bottom'}),
     (10.5, 4.05, 'Loop+', {'va': 'bottom'}), (10.5, 0.85, 'Loop−', {'va': 'bottom'})]
tracer('sujet-g-chaine', 13.7, 4.5, B, L, T)
