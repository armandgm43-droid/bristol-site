#!/usr/bin/env python3
"""Figure : chaîne de commande du ventilateur en MLI (PROJ1, sujet E).

D'après le découpage fonctionnel du sujet (commande continue, générateur en
dents de scie, comparateur, hacheur, ventilateur, régulateur, mise en forme
de l'information de vitesse en option), redessiné. Ajouts (pointillés gris) :
adaptation de la commande et commande de grille.

Usage : py -3.12 sujet-e-chaine.py [sortie.svg]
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
 'cmd': (0.3, 2.5, 1.7, 0.8, 'Commande\n0 V à 4 V', 'capteur'),
 'adapt': (2.5, 2.5, 1.7, 0.8, 'Adaptation\n(gain, décalage)', 'ajout'),
 'scie': (2.5, 1.0, 1.7, 0.8, 'Dents de scie\n≥ 50 kHz', 'signal'),
 'comp': (4.8, 1.75, 1.6, 0.8, 'Comparateur', 'signal'),
 'drv': (7.0, 1.75, 1.6, 0.8, 'Commande\nde grille', 'ajout'),
 'hach': (9.2, 1.75, 1.6, 0.8, 'Hacheur\n(MOSFET)', 'alim'),
 'fan': (11.4, 1.6, 1.6, 1.1, 'Ventilateur\n12 V', 'capteur'),
 'tach': (9.2, 0.2, 1.6, 0.8, 'Mise en forme\n(tachymètre)', 'signal'),
 'reg': (4.8, 3.4, 1.6, 0.8, 'Régulateur 5 V', 'alim'),
 'bus': (11.4, 3.4, 1.6, 0.8, 'Bus 12 V', 'alim'),
}
L = [
 ([(2.0, 2.9), (2.5, 2.9)], True), ([(4.2, 2.9), (4.5, 2.9), (4.5, 2.35), (4.8, 2.35)], True),
 ([(4.2, 1.4), (4.5, 1.4), (4.5, 1.95), (4.8, 1.95)], False),
 ([(6.4, 2.15), (7.0, 2.15)], True), ([(8.6, 2.15), (9.2, 2.15)], True),
 ([(10.8, 2.15), (11.4, 2.15)], False), ([(12.2, 3.4), (12.2, 2.7)], False),
 ([(12.2, 1.6), (12.2, 0.6), (10.8, 0.6)], False), ([(9.2, 0.6), (7.6, 0.6)], False),
 ([(11.4, 3.8), (6.4, 3.8)], False),
]
T = [(7.5, 0.6, 'information\nde vitesse (opt.)', {'ha': 'right', 'va': 'center'}),
     (4.9, 2.6, '+', {}), (4.9, 1.8, '−', {})]
tracer('sujet-e-chaine', 13.4, 4.4, B, L, T)
