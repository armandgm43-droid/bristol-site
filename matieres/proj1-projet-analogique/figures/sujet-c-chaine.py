#!/usr/bin/env python3
"""Figure : chaîne de traitement du détecteur pyroélectrique (PROJ1, sujet C).

D'après le découpage fonctionnel du sujet (capteur PIR, filtrage passe-bande
et amplification, détection, sorties logiques, régulateur, batterie),
redessiné. Ajouts (pointillés gris) : polarisation du capteur (résistance de
source), deuxième étage de gain, référence à mi-alimentation et réglage de
sensibilité.

Usage : py -3.12 sujet-c-chaine.py [sortie.svg]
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
 'pir': (0.3, 1.7, 1.6, 0.9, 'Capteur PIR\n(2 éléments\n+ JFET)', 'capteur'),
 'pol': (0.3, 0.3, 1.6, 0.8, 'Polarisation\n(R de source)', 'ajout'),
 'a1': (2.5, 1.75, 1.9, 0.8, 'Passe-bande\n+ gain (étage 1)', 'signal'),
 'a2': (5.0, 1.75, 1.9, 0.8, 'Passe-bande\n+ gain (étage 2)', 'ajout'),
 'fen': (7.5, 1.75, 1.9, 0.8, 'Détection\n(fenêtre à 2 seuils)', 'detect'),
 'out': (10.0, 1.75, 1.7, 0.8, 'Sortie(s)\nlogique(s) 3,3 V', 'detect'),
 'ref': (5.0, 0.3, 1.9, 0.8, 'Référence\nmi-alimentation', 'ajout'),
 'sens': (7.5, 0.3, 1.9, 0.8, 'Réglage de\nsensibilité (opt.)', 'ajout'),
 'reg': (5.0, 3.2, 1.9, 0.8, 'Régulateur\n(très faible Iq)', 'alim'),
 'bat': (7.5, 3.2, 1.9, 0.8, 'Pile 9 V\n500 mA·h', 'alim'),
}
L = [
 ([(1.9, 2.15), (2.5, 2.15)], False), ([(4.4, 2.15), (5.0, 2.15)], True),
 ([(6.9, 2.15), (7.5, 2.15)], False), ([(9.4, 2.15), (10.0, 2.15)], False),
 ([(1.1, 1.1), (1.1, 1.7)], True), ([(5.95, 1.1), (5.95, 1.75)], True),
 ([(8.45, 1.1), (8.45, 1.75)], True), ([(7.5, 3.6), (6.9, 3.6)], False),
]
tracer('sujet-c-chaine', 12.0, 4.3, B, L)
