#!/usr/bin/env python3
"""Figure : diagramme d'états de la machine du TD 1 VHDL (NUMC1, chapitre 6).

D'après l'énoncé [td1, p. 1], redessiné (transitions vérifiées sur la correction
[td1-correction, p. 7]). Une flèche par transition, étiquetée par sa condition ;
les boucles « sinon, rester dans l'état » sont omises.

Usage : python3 06-fsm-diagramme.py [sortie.svg]
Dépendance : matplotlib.
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '06-fsm-diagramme.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'svg.fonttype': 'none'})
NOIR = '#1a1a1a'
R = 0.55
pos = {'init': (0, 2), 'play_fwd': (3, 2), 'pause': (6, 2), 'play_bwd': (9, 2), 'stop': (4.5, -0.3)}

fig, ax = plt.subplots(figsize=(10, 4.2))
for nom, (x, y) in pos.items():
    ax.add_patch(Circle((x, y), R, fc='#EEF2FB', ec=NOIR, lw=1.4))
    if nom == 'init':
        ax.add_patch(Circle((x, y), R - 0.08, fc='none', ec=NOIR, lw=1.0))
    ax.text(x, y, nom, ha='center', va='center', fontsize=11)

def fleche(a, b, txt, rad=0.0, dx=0.0, dy=0.0):
    pa, pb = pos[a], pos[b]
    arr = FancyArrowPatch(pa, pb, connectionstyle=f'arc3,rad={rad}', arrowstyle='-|>',
                          mutation_scale=16, lw=1.3, color=NOIR,
                          shrinkA=33, shrinkB=33)
    ax.add_patch(arr)
    mx, my = (pa[0] + pb[0]) / 2 + dx, (pa[1] + pb[1]) / 2 + dy
    ax.text(mx, my, txt, ha='center', va='center', fontsize=9.5,
            bbox=dict(fc='white', ec='none', pad=1.0))

# entrée RESET
ax.add_patch(FancyArrowPatch((-1.9, 2), (-R, 2), arrowstyle='-|>', mutation_scale=16, lw=1.3, color=NOIR))
ax.text(-1.25, 2.25, 'RESET = 1', ha='center', fontsize=9.5)
fleche('init', 'play_fwd', 'B_CENTER = 1', dy=0.22)
fleche('play_fwd', 'pause', 'B_CENTER = 1', rad=-0.35, dy=0.78)
fleche('pause', 'play_fwd', 'B_RIGHT = 1', rad=-0.35, dy=-0.78)
fleche('pause', 'play_bwd', 'B_LEFT = 1', rad=-0.35, dy=0.78)
fleche('play_bwd', 'pause', 'B_CENTER = 1', rad=-0.35, dy=-0.78)
fleche('pause', 'stop', 'B_CENTER = 1', dx=0.75, dy=0.05)
fleche('stop', 'play_fwd', 'B_CENTER = 1', dx=-0.75, dy=0.05)
ax.text(9.6, -0.6, 'priorité dans pause :\nB_LEFT, puis B_RIGHT, puis B_CENTER', ha='right', fontsize=9, color='#5B6170')
ax.set_xlim(-2.1, 9.8); ax.set_ylim(-1.1, 3.4); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE)
print(SORTIE)
