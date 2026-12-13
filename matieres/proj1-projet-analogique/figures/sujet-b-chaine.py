#!/usr/bin/env python3
"""Figure : chaîne de traitement du cardiofréquencemètre électrique (PROJ1, sujet B).

D'après le découpage fonctionnel du sujet (électrodes, amplification,
filtrage passe-bande puis coupe-bande, détection, signalisation, pilote de
jambe droite optionnel, régulateur, batterie), redessiné. Ajouts (pointillés
gris) : résistances de protection en entrée, référence de tension (masse
virtuelle) et mise en forme temporelle.

Usage : py -3.12 sujet-b-chaine.py [sortie.svg]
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
 'el': (0.3, 1.6, 1.6, 1.2, 'Électrodes\nRA, LA\n(dérivation DI)', 'capteur'),
 'prot': (2.4, 1.8, 1.5, 0.8, 'Protection\n(R série)', 'ajout'),
 'ina': (4.4, 1.8, 1.8, 0.8, 'Amplification\ndifférentielle', 'signal'),
 'pbd': (6.7, 1.8, 1.5, 0.8, 'Passe-bande', 'signal'),
 'cb': (8.7, 1.8, 1.5, 0.8, 'Coupe-bande\n50 Hz', 'signal'),
 'det': (10.7, 1.8, 1.5, 0.8, 'Détection\n(seuil)', 'detect'),
 'sig': (12.7, 1.8, 1.4, 0.8, 'LED ou\nbuzzer', 'detect'),
 'mono': (10.7, 0.3, 1.5, 0.8, 'Mise en forme\n(durée fixe)', 'ajout'),
 'rld': (4.4, 0.3, 1.8, 0.8, 'Pilote de\njambe droite (opt.)', 'signal'),
 'ref': (6.7, 0.3, 1.5, 0.8, 'Référence\n(masse virtuelle)', 'ajout'),
 'reg': (8.7, 3.3, 1.5, 0.8, 'Régulateur', 'alim'),
 'bat': (10.7, 3.3, 1.5, 0.8, 'Pile 9 V', 'alim'),
}
L = [
 ([(1.9, 2.2), (2.4, 2.2)], True), ([(3.9, 2.2), (4.4, 2.2)], True),
 ([(6.2, 2.2), (6.7, 2.2)], False), ([(8.2, 2.2), (8.7, 2.2)], False),
 ([(10.2, 2.2), (10.7, 2.2)], False), ([(12.2, 2.2), (12.7, 2.2)], False),
 ([(5.3, 1.8), (5.3, 1.1)], False), ([(4.4, 0.7), (1.1, 0.7), (1.1, 1.6)], False),
 ([(11.45, 1.8), (11.45, 1.1)], True), ([(10.7, 3.7), (10.2, 3.7)], False),
 ([(6.7, 0.7), (6.2, 0.7)], True),
]
T = [(1.2, 0.95, 'électrode RL', {'color': '#444444'})]
tracer('sujet-b-chaine', 14.4, 4.4, B, L, T)
