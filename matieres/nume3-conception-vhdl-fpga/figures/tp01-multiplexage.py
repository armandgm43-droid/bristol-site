#!/usr/bin/env python3
"""Figure : chronogramme du multiplexage des huit afficheurs (TP 1 de NUME3).

Reconstruction : comportement attendu des blocs gestion_freq (CE_perception),
mod8 (compteur modulo 8 et anodes actives à 0) et mux8 (donnée Ek présentée
pendant que l'anode k est active), d'après les descriptions de l'énoncé du
TP 1 (p. 3 à 5). Échelle de temps compressée : une case = une période de
CE_perception (environ 333 µs à 3 kHz), soit environ 33 333 périodes
d'horloge.

Usage : py -3.12 tp01-multiplexage.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'tp01-multiplexage.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8.5, 'svg.fonttype': 'none'})

N = 10                      # nombre de périodes de CE_perception affichées
fig, ax = plt.subplots(figsize=(9.5, 3.2))
lignes = ['CE_perception', 'commande', 'AN[7:0]', 'Sept_Segments']


def y_de(i):
    return (len(lignes) - 1 - i) * 1.4


for i, nom in enumerate(lignes):
    ax.text(-0.25, y_de(i) + 0.4, nom, ha='right', va='center')

# CE_perception : impulsion d'une période d'horloge à la fin de chaque case
y0 = y_de(0)
xs, ys = [0], [0]
for k in range(1, N):
    xs += [k - 0.04, k - 0.04, k, k]
    ys += [0, 0.8, 0.8, 0]
xs.append(N)
ys.append(0)
ax.plot(xs, [y0 + v for v in ys], color='k', lw=0.9)
ax.annotate('1 période d\'horloge (10 ns)', xy=(1, y0 + 0.8), xytext=(1.3, y0 + 1.05),
            fontsize=7, color='#555555', arrowprops=dict(arrowstyle='-', color='#555555', lw=0.6))


def bus(i, valeurs, police=7.5):
    y0 = y_de(i)
    for k, v in enumerate(valeurs):
        ax.plot([k + 0.08, k + 0.92], [y0, y0], color='k', lw=0.9)
        ax.plot([k + 0.08, k + 0.92], [y0 + 0.8, y0 + 0.8], color='k', lw=0.9)
        ax.plot([k, k + 0.08], [y0 + 0.4, y0], color='k', lw=0.9)
        ax.plot([k, k + 0.08], [y0 + 0.4, y0 + 0.8], color='k', lw=0.9)
        ax.plot([k + 0.92, k + 1], [y0, y0 + 0.4], color='k', lw=0.9)
        ax.plot([k + 0.92, k + 1], [y0 + 0.8, y0 + 0.4], color='k', lw=0.9)
        ax.text(k + 0.5, y0 + 0.4, v, ha='center', va='center', fontsize=police)


cmd = [k % 8 for k in range(N)]
bus(1, [str(c) for c in cmd])
bus(2, [format(0xFF ^ (1 << c), '08b') for c in cmd], police=6.3)
bus(3, [f'E{c}' for c in cmd])

for k in range(N + 1):
    ax.axvline(k, color='#CCCCCC', lw=0.5, ls=':', zorder=0)
ax.annotate('', xy=(0, -0.45), xytext=(8, -0.45),
            arrowprops=dict(arrowstyle='<->', color='k', lw=0.7))
ax.text(4, -0.75, 'un tour complet : 8 périodes de CE_perception ≈ 2,7 ms (≈ 375 Hz par afficheur)',
        ha='center', va='center', fontsize=7.5)
ax.set_xlim(-2.4, N + 0.1)
ax.set_ylim(-1.0, y_de(0) + 1.3)
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
