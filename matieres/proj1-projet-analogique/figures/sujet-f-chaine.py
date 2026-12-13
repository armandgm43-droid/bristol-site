#!/usr/bin/env python3
"""Figure : chaîne de mesure du magnétomètre portatif (PROJ1, sujet F).

D'après le découpage fonctionnel du sujet (capteur de champ alimenté à
travers un interrupteur commandé par un générateur de créneaux, deux
amplificateurs K1 et K2 commutés pour les calibres, mise en forme, pilote
de bargraph, LED, régulateur, batterie), redessiné. Ajouts (pointillés
gris) : référence du zéro de champ et mémorisation de la mesure entre deux
créneaux.

Usage : py -3.12 sujet-f-chaine.py [sortie.svg]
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
 'sq': (0.3, 0.2, 1.7, 0.8, 'Créneaux\n(astable)', 'signal'),
 'sw': (0.3, 3.3, 1.7, 0.7, "Interrupteur\nd'alimentation", 'signal'),
 'cap': (0.3, 1.6, 1.7, 1.0, 'Capteur à\neffet Hall\n(analogique)', 'capteur'),
 'k1': (2.8, 2.25, 1.4, 0.7, 'Gain K1', 'signal'),
 'k2': (2.8, 1.25, 1.4, 0.7, 'Gain K2', 'signal'),
 'sh': (5.0, 1.7, 1.7, 0.8, 'Mémorisation\n(E/B)', 'ajout'),
 'mef': (7.3, 1.7, 1.6, 0.8, 'Mise en forme\n(zéro, polarité)', 'detect'),
 'bg': (9.5, 1.7, 1.6, 0.8, 'Pilote de\nbargraph', 'capteur'),
 'led': (11.7, 1.4, 1.4, 1.4, 'Bargraph\n(LED)', 'detect'),
 'ref': (7.3, 0.2, 1.6, 0.8, 'Référence\n(zéro de champ)', 'ajout'),
 'reg': (7.3, 3.3, 1.6, 0.8, 'Régulateur', 'alim'),
 'bat': (9.5, 3.3, 1.6, 0.8, 'Pile 9 V', 'alim'),
}
L = [
 ([(2.0, 2.1), (2.4, 2.1), (2.4, 2.6), (2.8, 2.6)], False),
 ([(2.4, 2.1), (2.4, 1.6), (2.8, 1.6)], False),
 ([(4.2, 2.6), (4.6, 2.6), (4.6, 2.1), (5.0, 2.1)], False),
 ([(4.2, 1.6), (4.6, 1.6), (4.6, 2.1)], False),
 ([(6.7, 2.1), (7.3, 2.1)], True), ([(8.9, 2.1), (9.5, 2.1)], False),
 ([(11.1, 2.1), (11.7, 2.1)], False), ([(1.15, 3.3), (1.15, 2.6)], False),
 ([(1.15, 1.0), (1.15, 1.3), (2.15, 1.3), (2.15, 3.65), (2.0, 3.65)], False),
 ([(2.0, 0.6), (5.85, 0.6), (5.85, 1.7)], True), ([(8.1, 1.0), (8.1, 1.7)], True),
 ([(9.5, 3.7), (8.9, 3.7)], False), ([(7.3, 3.65), (2.0, 3.65)], False),
]
T = [(3.5, 3.05, 'calibres', {'ha': 'center'})]
tracer('sujet-f-chaine', 13.4, 4.3, B, L, T)
