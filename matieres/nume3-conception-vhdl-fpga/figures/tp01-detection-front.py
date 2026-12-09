#!/usr/bin/env python3
"""Figure : synchronisation d'un bouton et détection de front (TP 1 de NUME3).

Reconstruction : l'appui sur un bouton dure des millions de périodes
d'horloge ; deux bascules le synchronisent (b_sync), une troisième garde la
valeur précédente (b_prec), et impulsion = b_sync ET NON b_prec ne dure
qu'une période d'horloge. Échelle compressée : l'appui réel dure environ
100 ms, soit 10^7 périodes à 100 MHz.

Usage : py -3.12 tp01-detection-front.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'tp01-detection-front.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8.5, 'svg.fonttype': 'none'})

N = 16
# Bouton : passe à 1 entre les fronts 2 et 3 (asynchrone), retombe entre 11 et 12
bouton = [(0, 0), (2.35, 1), (11.6, 0)]


def echantillonne(changements, retard):
    """Valeur vue après `retard` fronts montants (fronts aux instants entiers)."""
    def val(t):
        v = 0
        for t0, x in changements:
            if t >= t0:
                v = x
        return v
    out = []
    for k in range(N):
        # valeur pendant [k, k+1) : entrée lue au front k-retard+1
        t_lu = k - retard + 1 - 1e-6
        out.append(val(t_lu) if t_lu >= 0 else 0)
    return out


b1 = echantillonne(bouton, 1)
b_sync = [0] + b1[:-1]
b_prec = [0] + b_sync[:-1]
imp = [s & (1 - p) for s, p in zip(b_sync, b_prec)]

lignes = [('horloge', None), ('Bouton (asynchrone)', 'async'), ('b_sync (2 bascules)', b_sync),
          ('b_prec (3e bascule)', b_prec), ('impulsion', imp)]
fig, ax = plt.subplots(figsize=(9, 3.4))
for i, (nom, v) in enumerate(lignes):
    y0 = (len(lignes) - 1 - i) * 1.3
    ax.text(-0.3, y0 + 0.35, nom, ha='right', va='center')
    if v is None:
        xs, ys = [], []
        for k in range(N):
            xs += [k, k, k + 0.5, k + 0.5]
            ys += [0, 0.7, 0.7, 0]
        ax.plot(xs, [y0 + y for y in ys], color='k', lw=0.8)
    elif v == 'async':
        ax.plot([0, 2.35, 2.35, 11.6, 11.6, N], [y0, y0, y0 + 0.7, y0 + 0.7, y0, y0], color='k', lw=0.9)
        ax.text(7, y0 + 0.9, 'appui réel : ≈ 10⁷ périodes', ha='center', fontsize=7, color='#555555')
    else:
        xs, ys = [0], [v[0]]
        for k in range(1, N):
            if v[k] != v[k - 1]:
                xs += [k, k]
                ys += [v[k - 1], v[k]]
        xs.append(N)
        ys.append(v[-1])
        couleur = '#B0413E' if nom == 'impulsion' else 'k'
        ax.plot(xs, [y0 + 0.7 * y for y in ys], color=couleur, lw=1.2 if nom == 'impulsion' else 0.9)
for k in range(N + 1):
    ax.axvline(k, color='#CCCCCC', lw=0.5, ls=':', zorder=0)
ax.set_xlim(-3.4, N + 0.1)
ax.set_ylim(-0.3, len(lignes) * 1.3)
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
