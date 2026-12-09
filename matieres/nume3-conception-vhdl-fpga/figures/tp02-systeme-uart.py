#!/usr/bin/env python3
"""Figure : lecteur audio avec chargement des échantillons par liaison série (TP 2 de NUME3).

D'après la figure 4 de l'énoncé du TP 2 (p. 4 du PDF) : base de temps,
compteur, RAM, module PWM, et la partie fournie (récepteur UART, fusion
8 bits vers 16 bits, compteur d'adresse). Noms de ports repris des fichiers
VHDL fournis (full_UART_recv, UART_recv, merger_8b_to_16b, stop_counter).
Ajout (pointillés gris) : le bloc de mise au format entre la RAM et le PWM.

Usage : py -3.12 tp02-systeme-uart.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'tp02-systeme-uart.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'svg.fonttype': 'none'})
GRIS = '#7E889B'
fig, ax = plt.subplots(figsize=(10, 4.6))


def bloc(x0, y0, x1, y1, texte, fond='#DCE7F3', ajout=False):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor='white' if ajout else fond,
                           edgecolor=GRIS if ajout else 'k', lw=0.9, ls='--' if ajout else '-'))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, texte, ha='center', va='center', fontsize=8,
            color=GRIS if ajout else 'k')


def fil(points, bus=False, couleur='k', ls='-'):
    xs, ys = zip(*points)
    ax.plot(xs, ys, color=couleur, lw=1.8 if bus else 0.8, ls=ls)


def fleche(p, q, bus=False, couleur='k', ls='-'):
    ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', color=couleur, lw=1.6 if bus else 0.8,
                                                   ls=ls, shrinkA=0, shrinkB=0))


def etiquette(x, y, t, **kw):
    ax.text(x, y, t, fontsize=7, **kw)


# Partie fournie (grisée)
ax.add_patch(Rectangle((0.6, 0.2), 8.4, 2.4, facecolor='#E6E6E6', edgecolor='#888888', lw=0.8))
etiquette(0.7, 2.35, 'full_UART_recv (fourni)', color='#555555', fontweight='bold')
bloc(1.0, 0.7, 2.9, 1.9, 'UART_recv\n(récepteur)', fond='#C9C9C9')
bloc(4.0, 0.7, 5.9, 1.9, 'merger_8b_to_16b\n(fusion)', fond='#C9C9C9')
bloc(7.0, 0.7, 8.7, 1.9, 'stop_counter\n(18 bits)', fond='#C9C9C9')
fleche((-0.2, 1.3), (1.0, 1.3))
etiquette(-0.25, 1.45, 'rx', ha='left')
fleche((2.9, 1.5), (4.0, 1.5), bus=True)
etiquette(3.0, 1.6, 'dat[7:0]')
fleche((2.9, 1.0), (4.0, 1.0))
etiquette(3.0, 0.75, 'dat_en')
fleche((5.9, 1.0), (7.0, 1.0))
etiquette(6.0, 0.75, 'DATA_READY')

# Partie à concevoir
bloc(0.4, 5.0, 2.2, 6.2, 'Base de temps\n(44 100 Hz)')
bloc(3.2, 5.0, 5.0, 6.2, 'Compteur\nde lecture')
bloc(6.4, 4.8, 8.6, 6.2, 'RAM audio\n2¹⁸ × 16 bits')
bloc(9.6, 5.0, 11.2, 6.2, 'Mise au\nformat', ajout=True)
bloc(12.0, 5.0, 13.6, 6.2, 'Module\nPWM')
fleche((13.6, 5.6), (14.6, 5.6))
etiquette(13.7, 5.75, 'AUD_PWM')

# CE 44,1 kHz
fil([(1.3, 6.2), (1.3, 6.8), (12.8, 6.8)], couleur='#B0413E')
fleche((4.1, 6.8), (4.1, 6.2), couleur='#B0413E')
fleche((12.8, 6.8), (12.8, 6.2), couleur='#B0413E')
etiquette(1.4, 6.9, 'CE @ 44,1 kHz', color='#B0413E')

# lecture
fleche((5.0, 5.6), (6.4, 5.6), bus=True)
etiquette(5.05, 5.75, 'addr_r[17:0]')
fleche((8.6, 5.6), (9.6, 5.6), bus=True)
etiquette(8.65, 5.75, 'data_r[15:0]')
fleche((11.2, 5.6), (12.0, 5.6), bus=True, couleur=GRIS, ls='--')
etiquette(11.25, 5.75, '11 bits', color=GRIS)

# écriture
fil([(5.9, 1.5), (6.2, 1.5), (6.2, 3.9), (6.9, 3.9)], bus=True)
fleche((6.9, 3.9), (6.9, 4.8), bus=True)
etiquette(6.1, 2.4, 'data_value[15:0]', ha='right')
fil([(8.7, 1.5), (9.2, 1.5), (9.2, 3.4), (8.3, 3.4)], bus=True)
fleche((8.3, 3.4), (8.3, 4.8), bus=True)
etiquette(9.3, 2.4, 'memory_addr[17:0]', va='center')
fil([(8.7, 1.0), (10.6, 1.0), (10.6, 4.2), (7.6, 4.2)])
fleche((7.6, 4.2), (7.6, 4.8))
etiquette(10.7, 1.0, 'memory_wen', va='center')
# borne du compteur de lecture
fil([(8.3, 3.4), (4.6, 3.4)], bus=True)
fleche((4.6, 3.4), (4.6, 5.0), bus=True)
ax.plot([8.3], [3.4], 'o', color='k', ms=3)
etiquette(4.7, 3.55, "borne : nombre d'échantillons reçus")

ax.set_xlim(-0.4, 15.2)
ax.set_ylim(0.0, 7.2)
ax.set_aspect('equal')
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
