#!/usr/bin/env python3
"""Figure : architecture d'ensemble du lecteur MP3 (projet de NUME3).

Synthèse des deux énoncés de TP : interface (TP 1, figure 4 : boutons,
machine d'états, compteurs, affichage multiplexé) et lecteur audio (TP 2,
figures 3 et 4 : base de temps, compteur, mémoire, PWM, réception série ;
§ 6 à 9 : volume, bruit, filtres, écho). Ajout (pointillés gris) : les
liaisons entre l'interface et le lecteur audio, que le TP 2 (§ 6) demande
de concevoir.

Usage : py -3.12 projet-lecteur-mp3-architecture.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'projet-lecteur-mp3-architecture.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'svg.fonttype': 'none'})
GRIS = '#7E889B'
fig, ax = plt.subplots(figsize=(10.5, 5.6))


def groupe(x0, y0, x1, y1, titre):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor='#F6F7F9', edgecolor='#888888', lw=0.8))
    ax.text(x0 + 0.1, y1 - 0.12, titre, ha='left', va='top', fontsize=8, fontweight='bold', color='#444444')


def bloc(x0, y0, x1, y1, texte, fond='#DCE7F3'):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fond, edgecolor='k', lw=0.9))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, texte, ha='center', va='center', fontsize=7.5)


def fleche(points, bus=False, couleur='k', ls='-'):
    xs, ys = zip(*points)
    ax.plot(xs[:-1] + (xs[-1],), ys, color=couleur, lw=1.6 if bus else 0.8, ls=ls)
    ax.annotate('', xy=points[-1], xytext=points[-2],
                arrowprops=dict(arrowstyle='-|>', color=couleur, lw=0.8, shrinkA=0, shrinkB=0))


def txt(x, y, t, **kw):
    kw.setdefault('fontsize', 7)
    ax.text(x, y, t, **kw)


# ---- Interface (TP 1) ----
groupe(0.2, 4.3, 11.6, 8.2, 'Interface utilisateur (TP 1)')
bloc(1.1, 5.8, 2.8, 7.2, 'detec_impulsion\n×5')
bloc(3.6, 5.8, 5.3, 7.2, 'fsm_MP3')
bloc(6.4, 6.6, 8.0, 7.6, 'cpt_1_599\n(1 à 599)')
bloc(6.4, 4.7, 8.0, 5.7, 'cpt_1_9\n(volume)')
bloc(8.9, 4.7, 10.6, 7.6, 'Trans\n+ mod8\n+ mux8')
txt(0.25, 6.5, '5 boutons', ha='left', va='bottom')
fleche([(0.3, 6.5), (1.1, 6.5)], bus=True)
fleche([(2.8, 6.5), (3.6, 6.5)], bus=True)
txt(2.85, 6.6, 'B_…')
fleche([(5.3, 7.0), (5.9, 7.0), (5.9, 7.1), (6.4, 7.1)], bus=True)
txt(4.0, 7.75, 'PLAY_PAUSE, FORWARD, RESTART', fontsize=6.5)
fleche([(5.3, 6.0), (5.9, 6.0), (5.9, 5.2), (6.4, 5.2)], bus=True)
txt(5.35, 5.55, 'VOLUME_UP/DW', fontsize=6.5)
fleche([(8.0, 7.1), (8.9, 7.1)], bus=True)
fleche([(8.0, 5.2), (8.9, 5.2)], bus=True)
fleche([(5.3, 6.5), (8.6, 6.5), (8.6, 6.2), (8.9, 6.2)], bus=True)
txt(6.2, 6.25, 'état (codage)', fontsize=6.5)
fleche([(10.6, 6.6), (12.2, 6.6)], bus=True)
fleche([(10.6, 5.6), (12.2, 5.6)], bus=True)
txt(12.25, 6.6, 'Sept_Segments, DP', va='center')
txt(12.25, 5.6, 'AN[7:0]', va='center')
txt(12.25, 6.1, '→ 8 afficheurs', va='center', color='#555555')

# ---- Lecteur audio (TP 2) ----
groupe(0.2, 0.1, 15.2, 3.7, 'Lecteur audio (TP 2)')
bloc(1.1, 0.4, 2.8, 1.3, 'Réception UART\n(fournie)', fond='#C9C9C9')
bloc(1.1, 2.0, 2.8, 2.9, 'Base de temps\n44,1 kHz')
bloc(3.6, 2.0, 5.3, 2.9, 'Compteur\nde lecture')
bloc(6.4, 1.2, 8.0, 2.9, 'RAM\naudio')
bloc(8.9, 2.0, 10.4, 2.9, 'Volume\n÷ $2^{9-v}$')
bloc(11.0, 2.0, 12.6, 2.9, 'Bruit, filtres,\nécho (option)')
bloc(13.2, 2.0, 14.6, 2.9, 'PWM')
fleche([(0.3, 0.85), (1.1, 0.85)])
txt(0.25, 0.95, 'Rx', ha='left')
fleche([(2.8, 0.85), (7.2, 0.85), (7.2, 1.2)], bus=True)
txt(3.0, 0.55, 'données 16 bits, adresse, écriture')
fleche([(2.8, 2.45), (3.6, 2.45)])
txt(2.85, 2.55, 'CE')
fleche([(5.3, 2.45), (6.4, 2.45)], bus=True)
fleche([(8.0, 2.45), (8.9, 2.45)], bus=True)
fleche([(10.4, 2.45), (11.0, 2.45)], bus=True)
fleche([(12.6, 2.45), (13.2, 2.45)], bus=True)
fleche([(14.6, 2.45), (15.6, 2.45)])
txt(14.7, 2.6, 'Jack')

# ---- Liaisons interface -> audio (ajout) ----
fleche([(4.45, 5.8), (4.45, 2.9)], couleur=GRIS, ls='--')
txt(4.55, 4.0, 'PLAY_PAUSE, FORWARD, RESTART', color=GRIS, fontsize=6.5)
fleche([(7.6, 4.7), (7.6, 3.4), (9.65, 3.4), (9.65, 2.9)], couleur=GRIS, ls='--')
txt(7.7, 3.95, 'volume v (1 à 9)', color=GRIS, fontsize=6.5)

ax.set_xlim(0.0, 15.8)
ax.set_ylim(0.0, 8.3)
ax.set_aspect('equal')
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
