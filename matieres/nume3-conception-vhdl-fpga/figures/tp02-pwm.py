#!/usr/bin/env python3
"""Figure : chronogramme du module PWM (TP 2 de NUME3).

D'après la figure 1 de l'énoncé du TP 2 (p. 1 du PDF) : à chaque impulsion
de CE, un nouvel échantillon d de idata est pris en compte ; la sortie vaut 1
pendant les d premières périodes d'horloge, puis 0 pendant les p - d
suivantes. Ajouts : la valeur du compteur interne et deux échantillons
successifs. Pour la lisibilité, p vaut ici 12 (2267 en réalité).

Usage : py -3.12 tp02-pwm.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'tp02-pwm.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8.5, 'svg.fonttype': 'none'})
GRIS = '#7E889B'

P = 12
N = 2 * P + 3
CE = [1 if k in (1, 1 + P, 1 + 2 * P) else 0 for k in range(N)]
d_val = {1: 5, 1 + P: 9}
# Pendant la période k : compteur et sortie (mis à jour au front qui suit CE)
cpt, sortie, d_courant = [], [], []
c, d = None, 0
for k in range(N):
    if k >= 1 and CE[k - 1]:
        c, d = 0, d_val.get(k - 1, 0)
    elif c is not None:
        c = (c + 1) % P
    cpt.append(c)
    d_courant.append(d)
    sortie.append(1 if (c is not None and c < d) else 0)

fig, ax = plt.subplots(figsize=(9.5, 3.6))
lignes = ['clock', 'CE (44,1 kHz)', 'idata', 'compteur', 'odata']


def y_de(i):
    return (len(lignes) - 1 - i) * 1.3


for i, nom in enumerate(lignes):
    ax.text(-0.4, y_de(i) + 0.35, nom, ha='right', va='center', color=GRIS if nom == 'compteur' else 'k')

y0 = y_de(0)
xs, ys = [], []
for k in range(N):
    xs += [k, k, k + 0.5, k + 0.5]
    ys += [0, 0.7, 0.7, 0]
ax.plot(xs, [y0 + v for v in ys], color='k', lw=0.7)


def logique(i, v, couleur='k'):
    y0 = y_de(i)
    xs, ys = [0], [v[0]]
    for k in range(1, len(v)):
        if v[k] != v[k - 1]:
            xs += [k, k]
            ys += [v[k - 1], v[k]]
    xs.append(len(v))
    ys.append(v[-1])
    ax.plot(xs, [y0 + 0.7 * y for y in ys], color=couleur, lw=1.0)


logique(1, CE)
logique(4, sortie)

# idata : valeur présente au moment de CE
y0 = y_de(2)
segments = [(0, 1, '…'), (1, 1 + P, 'd = 5'), (1 + P, 1 + 2 * P, 'd = 9'), (1 + 2 * P, N, '…')]
for a, b, t in segments:
    ax.plot([a, b], [y0, y0], color='k', lw=0.8)
    ax.plot([a, b], [y0 + 0.7, y0 + 0.7], color='k', lw=0.8)
    ax.plot([a, a], [y0, y0 + 0.7], color='k', lw=0.8)
    ax.text((a + b) / 2, y0 + 0.35, t, ha='center', va='center', fontsize=7.5)

# compteur (ajout)
y0 = y_de(3)
for k in range(N):
    if cpt[k] is not None:
        ax.text(k + 0.5, y0 + 0.35, str(cpt[k]), ha='center', va='center', fontsize=6.5, color=GRIS)
ax.plot([2, N], [y0, y0], color=GRIS, lw=0.6, ls='--')
ax.plot([2, N], [y0 + 0.7, y0 + 0.7], color=GRIS, lw=0.6, ls='--')

y0 = y_de(4) - 0.35
for a, b, t in [(2, 7, 'd cycles'), (7, 2 + P, 'p − d cycles'), (2 + P, 2 + P + 9, 'd cycles'), (2 + P + 9, 2 + 2 * P, 'p − d')]:
    ax.annotate('', xy=(a, y0), xytext=(b, y0), arrowprops=dict(arrowstyle='<->', lw=0.6))
    ax.text((a + b) / 2, y0 - 0.3, t, ha='center', va='center', fontsize=7)
ax.annotate('', xy=(2, y0 - 0.75), xytext=(2 + P, y0 - 0.75), arrowprops=dict(arrowstyle='<->', lw=0.6))
ax.text(2 + P / 2, y0 - 1.05, 'p périodes d\'horloge = 1/44 100 s', ha='center', va='center', fontsize=7)

for k in range(N + 1):
    ax.axvline(k, color='#DDDDDD', lw=0.4, ls=':', zorder=0)
ax.set_xlim(-3.2, N + 0.1)
ax.set_ylim(y_de(4) - 1.4, y_de(0) + 0.9)
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
