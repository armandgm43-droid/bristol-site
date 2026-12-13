#!/usr/bin/env python3
"""Figure : chaîne de traitement du cardiofréquencemètre optique (PROJ1, sujet A).

D'après le découpage fonctionnel du sujet (émetteur, récepteur, amplification,
filtrage passe-haut puis passe-bas, détection, signalisation, régulateur,
batterie optionnelle), redessiné. Ajouts (pointillés gris) : référence de
tension (masse virtuelle) du montage en alimentation unique, mise en forme
temporelle de la détection et affichage optionnel.

Usage : py -3.12 sujet-a-chaine.py [sortie.svg]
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
 'led': (0.3, 3.2, 1.7, 0.8, 'Émetteur\n(LED)', 'capteur'),
 'pd': (0.3, 1.7, 1.7, 0.8, 'Récepteur\n(photodiode)', 'capteur'),
 'tia': (2.6, 1.7, 1.8, 0.8, 'Amplification\n(courant → tension)', 'signal'),
 'ph': (5.0, 1.7, 1.4, 0.8, 'Passe-haut', 'signal'),
 'pb': (7.0, 1.7, 1.6, 0.8, 'Passe-bas\n(+ gain réglable)', 'signal'),
 'det': (9.2, 1.7, 1.6, 0.8, 'Détection\n(seuil)', 'detect'),
 'mono': (9.2, 0.3, 1.6, 0.8, 'Mise en forme\n(durée fixe)', 'ajout'),
 'sig': (11.4, 1.7, 1.5, 0.8, 'LED ou\nbuzzer', 'detect'),
 'aff': (11.4, 0.3, 1.5, 0.8, 'Affichage\n(opt.)', 'ajout'),
 'reg': (5.0, 3.3, 1.8, 0.8, 'Régulateur 5 V', 'alim'),
 'bat': (7.4, 3.3, 1.6, 0.8, 'Pile 9 V (opt.)', 'alim'),
 'ref': (2.6, 0.3, 1.8, 0.8, 'Référence\n(masse virtuelle)', 'ajout'),
}
L = [
 ([(2.0, 2.1), (2.6, 2.1)], False), ([(4.4, 2.1), (5.0, 2.1)], False),
 ([(6.4, 2.1), (7.0, 2.1)], False), ([(8.6, 2.1), (9.2, 2.1)], False),
 ([(10.8, 2.1), (11.4, 2.1)], False), ([(5.0, 3.7), (2.0, 3.6)], False),
 ([(7.4, 3.7), (6.8, 3.7)], False), ([(10.0, 1.7), (10.0, 1.1)], True),
 ([(10.8, 0.7), (11.4, 0.7)], True), ([(4.4, 0.7), (5.7, 0.7), (5.7, 1.7)], True),
]
T = [(0.3, 4.25, 'doigt entre émetteur et récepteur (ou par réflexion)', {'color': '#444444'})]
tracer('sujet-a-chaine', 13.2, 4.6, B, L, T)
