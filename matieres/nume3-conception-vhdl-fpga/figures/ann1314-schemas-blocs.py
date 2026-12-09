#!/usr/bin/env python3
"""Figures : schémas-blocs des versions A et B du process P1 (partiel 2013-2014 de NUME3).

Reconstruction (solution de la partie 2, question 1) : circuits inférés par
la synthèse à partir des deux descriptions du sujet. Symboles IEC (« & »
pour un ET, « < 12 » pour le comparateur), bascules actives sur front
descendant de h. Produit deux fichiers : ann1314-version-a.svg et
ann1314-version-b.svg.

Usage : py -3.12 ann1314-schemas-blocs.py [dossier_de_sortie] [extension]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
EXT = sys.argv[2] if len(sys.argv) > 2 else 'svg'
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'svg.fonttype': 'none'})


def outils(ax):
    def bloc(x0, y0, x1, y1, texte, fond='#DCE7F3', fs=7.5):
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fond, edgecolor='k', lw=0.9))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, texte, ha='center', va='center', fontsize=fs)

    def fil(points, bus=False, couleur='k'):
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=couleur, lw=1.7 if bus else 0.8)

    def fleche(points, bus=False):
        fil(points, bus)
        ax.annotate('', xy=points[-1], xytext=points[-2],
                    arrowprops=dict(arrowstyle='-|>', color='k', lw=0.8, shrinkA=0, shrinkB=0))

    def horloge(x, y):
        """Triangle d'horloge avec rond (front descendant) sur le bord gauche (x) d'un bloc."""
        ax.add_patch(Polygon([(x, y - 0.12), (x + 0.16, y), (x, y + 0.12)], closed=True, fill=False, lw=0.8))
        ax.add_patch(plt.Circle((x - 0.07, y), 0.07, fill=False, lw=0.8))

    def point(x, y):
        ax.plot([x], [y], 'o', color='k', ms=2.8)

    def txt(x, y, t, **kw):
        kw.setdefault('fontsize', 7)
        ax.text(x, y, t, **kw)

    return bloc, fil, fleche, horloge, point, txt


def partie_commune(ax, bloc, fil, fleche, horloge, point, txt):
    """Compteur nbre, comparateur < 12 et ET avec ordre_reception (communs à A et B)."""
    txt(-0.1, 4.6, 'ordre_reception', ha='right', va='center')
    txt(-0.1, 3.0, 'h', ha='right', va='center')
    txt(-0.1, 1.0, 'data_in', ha='right', va='center')
    # compteur
    bloc(1.2, 3.4, 3.0, 5.4, 'compteur nbre\n4 bits, +1\n\nCLR asynchrone\n(ordre_reception = 0)')
    fil([(0.0, 4.6), (0.6, 4.6)])
    ax.add_patch(plt.Circle((1.13, 4.9), 0.07, fill=False, lw=0.8))
    fil([(0.6, 4.6), (0.6, 4.9), (1.06, 4.9)])
    txt(1.25, 4.9, '', va='center')
    fil([(0.0, 3.0), (0.4, 3.0), (0.4, 3.7), (1.06, 3.7)])
    horloge(1.2, 3.7)
    point(0.4, 3.0)
    # comparateur
    bloc(3.7, 3.9, 4.7, 4.9, '< 12')
    fleche([(3.0, 4.4), (3.7, 4.4)], bus=True)
    txt(3.05, 4.55, 'nbre[3:0]')
    # retour validation compteur
    fil([(4.7, 4.4), (5.0, 4.4), (5.0, 5.8), (0.9, 5.8), (0.9, 5.1), (1.2, 5.1)])
    point(5.0, 4.4)
    txt(1.25, 5.1, 'CE', va='center', fontsize=6.5)
    txt(2.0, 5.9, 'validation du compteur : nbre < 12', fontsize=6.5)
    # ET
    bloc(5.6, 3.9, 6.3, 4.9, '&')
    fil([(5.0, 4.4), (5.0, 4.2), (5.6, 4.2)])
    fil([(0.6, 4.6), (0.6, 6.2), (5.3, 6.2), (5.3, 4.7), (5.6, 4.7)])
    point(0.6, 4.6)
    return 6.3, 4.4          # sortie du ET (validation des bascules de reg_reception)


def figure_a():
    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    bloc, fil, fleche, horloge, point, txt = outils(ax)
    xs, ys = partie_commune(ax, bloc, fil, fleche, horloge, point, txt)
    # registre à décalage : 12 bascules, de b11 à b0
    noms = ['b11', 'b10', 'b9', '…', 'b1', 'b0']
    x0 = 7.2
    for k, n in enumerate(noms):
        xa = x0 + 1.05 * k
        if n == '…':
            txt(xa + 0.35, 1.0, '…', ha='center', va='center', fontsize=10)
            continue
        bloc(xa, 0.6, xa + 0.7, 1.5, n)
        horloge(xa, 0.75)
        txt(xa + 0.05, 1.3, 'CE', fontsize=5.5)
    for k in range(len(noms) - 1):
        xa = x0 + 1.05 * k + 0.7
        if noms[k] == '…' or noms[k + 1] == '…':
            fil([(xa, 1.05), (xa + 0.35, 1.05)]) if noms[k] != '…' else fil([(xa - 0.35, 1.05), (xa + 0.35, 1.05)])
        else:
            fleche([(xa, 1.05), (xa + 0.35, 1.05)])
    fleche([(0.0, 1.0), (x0 - 0.3, 1.0), (x0 - 0.3, 1.05), (x0, 1.05)])
    # validation commune
    fil([(xs, ys), (6.9, ys), (6.9, 2.0), (x0 + 1.05 * 5 + 0.35, 2.0)])
    for k, n in enumerate(noms):
        if n != '…':
            xa = x0 + 1.05 * k + 0.35
            fleche([(xa, 2.0), (xa, 1.5)])
    txt(7.0, 2.1, 'CE commun = ordre_reception · (nbre < 12)', fontsize=6.5)
    # horloge commune
    fil([(0.4, 3.0), (0.4, 0.3), (x0 + 1.05 * 5 - 0.2, 0.3)])
    for k, n in enumerate(noms):
        if n != '…':
            xa = x0 + 1.05 * k
            fil([(xa - 0.2, 0.3), (xa - 0.2, 0.75), (xa - 0.14, 0.75)])
    txt(1.0, 0.4, 'h (bascules actives sur front descendant)', fontsize=6.5)
    # sorties
    for k, n in enumerate(noms):
        if n != '…':
            xa = x0 + 1.05 * k + 0.35
            fil([(xa, 0.6), (xa, 0.45)])
    txt(x0 + 2.6, -0.05, 'reg_reception[11:0] (sorties des bascules b11 … b0)', ha='center', fontsize=7)
    ax.set_xlim(-1.6, 13.2)
    ax.set_ylim(-0.3, 6.5)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.tight_layout()
    fig.savefig(os.path.join(DOSSIER, f'ann1314-version-a.{EXT}'), bbox_inches='tight')


def figure_b():
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    bloc, fil, fleche, horloge, point, txt = outils(ax)
    xs, ys = partie_commune(ax, bloc, fil, fleche, horloge, point, txt)
    # décodeur
    bloc(3.7, 0.2, 4.9, 2.9, 'décodeur\n4 → 12\n\nsel_i = 1\nsi nbre = i')
    fil([(3.35, 4.4), (3.35, 1.55), (3.7, 1.55)], bus=True)
    point(3.35, 4.4)
    lignes = [('0', 2.5), ('1', 1.6), ('…', 0.95), ('11', 0.3)]
    xb = 9.2
    for nom, y in lignes:
        if nom == '…':
            txt(6.05, y, '…', ha='center', va='center', fontsize=10)
            txt(xb + 0.4, y, '…', ha='center', va='center', fontsize=10)
            continue
        txt(4.95, y - 0.05, f'sel{nom}', fontsize=6, va='top')
        bloc(5.8, y - 0.25, 6.3, y + 0.25, '&', fs=7)
        fil([(4.9, y - 0.1), (5.8, y - 0.1)])
        fil([(5.5, y + 0.1), (5.8, y + 0.1)])
        point(5.5, y + 0.1)
        fleche([(6.3, y), (xb, y)])
        txt(6.4, y + 0.05, f'CE{nom}', fontsize=6)
        bloc(xb, y - 0.35, xb + 0.8, y + 0.35, f'reg({nom})', fs=6.5)
        fil([(xb + 0.8, y), (xb + 1.3, y)])
        txt(xb + 1.35, y, f'reg_reception({nom})', va='center', fontsize=6.5)
    # validation commune vers les ET
    fil([(xs, ys), (6.6, ys), (6.6, 3.0), (5.5, 3.0), (5.5, 0.4)])
    txt(6.7, 3.6, 'ordre_reception · (nbre < 12)', fontsize=6.5)
    # data_in vers toutes les bascules
    fil([(0.0, 1.0), (0.2, 1.0), (0.2, -0.3), (8.75, -0.3), (8.75, 2.7)])
    for nom, y in lignes:
        if nom != '…':
            fleche([(8.75, y + 0.2), (xb, y + 0.2)])
    txt(6.0, -0.2, 'data_in (vers les 12 bascules)', fontsize=6.5)
    # horloge
    fil([(0.4, 3.0), (0.4, 3.2), (8.45, 3.2), (8.45, 0.1)])
    for nom, y in lignes:
        if nom != '…':
            fil([(8.45, y - 0.2), (xb - 0.14, y - 0.2)])
            horloge(xb, y - 0.2)
    txt(2.0, 3.27, 'h (front descendant)', fontsize=6.5)
    ax.set_xlim(-1.6, 12.4)
    ax.set_ylim(-0.6, 6.5)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.tight_layout()
    fig.savefig(os.path.join(DOSSIER, f'ann1314-version-b.{EXT}'), bbox_inches='tight')


figure_a()
figure_b()
print('écrit :', DOSSIER)
