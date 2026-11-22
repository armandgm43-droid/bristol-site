#!/usr/bin/env python3
"""Figure : chronogramme de test de la machine du TD n° 1 VHDL, tous états visités.

Scénario reconstruit par Claude (question 4 du TD) : la correction officielle
[td1-cor, p. 11] passe par INIT, PLAY_FWD, PAUSE, PLAY_BWD, PAUSE, PLAY_FWD mais
pas par STOP ; on ajoute PAUSE -> STOP -> PLAY_FWD, puis PLAY_FWD -> PAUSE -> PLAY_FWD
(B_RIGHT). Les entrées changent sur un front descendant. Les entrées sont des
impulsions d'une période d'horloge, l'état change au front montant suivant
(RESET synchrone). Le calcul d'état est simulé ci-dessous (même table que la
correction officielle).

Usage : python3 06-chronogramme-testbench.py [sortie.svg]
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '06-chronogramme-testbench.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 9, 'svg.fonttype': 'none'})
N = 36                                     # nombre de périodes d'horloge
RESET = [1, 1] + [0] * (N - 2)
imp = {'B_CENTER': [3, 7, 15, 19, 23, 27], 'B_LEFT': [11], 'B_RIGHT': [31]}
sig = {k: [1 if c in v else 0 for c in range(N)] for k, v in imp.items()}

def suivant(e, c, l, r):
    if e == 'INIT': return 'PLAY_FWD' if c else 'INIT'
    if e in ('PLAY_FWD', 'PLAY_BWD'): return 'PAUSE' if c else e
    if e == 'PAUSE':
        if l: return 'PLAY_BWD'
        if r: return 'PLAY_FWD'
        if c: return 'STOP'
        return 'PAUSE'
    if e == 'STOP': return 'PLAY_FWD' if c else 'STOP'

etat, etats = 'INIT', []
for k in range(N):                         # état pendant la période k (après le front k)
    etats.append(etat)
    etat = 'INIT' if RESET[k] else suivant(etat, sig['B_CENTER'][k], sig['B_LEFT'][k], sig['B_RIGHT'][k])
rows = [('CLOCK', None), ('RESET', RESET), ('B_CENTER', sig['B_CENTER']), ('B_LEFT', sig['B_LEFT']),
        ('B_RIGHT', sig['B_RIGHT']), ('état', None)]
fig, ax = plt.subplots(figsize=(9, 3.4))
for i, (nom, v) in enumerate(rows):
    y0 = (len(rows) - 1 - i) * 1.5
    ax.text(-0.5, y0 + 0.4, nom, ha='right', va='center')
    if nom == 'CLOCK':
        xs, ys = [], []
        for k in range(N):
            xs += [k, k, k + 0.5, k + 0.5]; ys += [0, 1, 1, 0]
        ax.plot(xs, [y0 + 0.8 * y for y in ys], color='k', lw=0.8)
    elif nom == 'état':
        debut = 0
        for k in range(1, N + 1):
            if k == N or etats[k] != etats[debut]:
                ax.add_patch(plt.Rectangle((debut, y0), k - debut, 0.8, fill=False, lw=0.8))
                ax.text((debut + k) / 2, y0 + 0.4, etats[debut].replace('PLAY_', 'P_'), ha='center', va='center', fontsize=7.5)
                debut = k
    else:
        xs, ys = [], []
        for k in range(N):                 # entrées changées sur front descendant
            xs += [k + 0.5, k + 1.5]; ys += [v[k], v[k]]
        ax.step(xs, [y0 + 0.8 * y for y in ys], where='post', color='k', lw=1)
ax.set_xlim(-0.2, N + 0.5); ax.set_ylim(-0.3, len(rows) * 1.5)
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE)
print(SORTIE, etats)
