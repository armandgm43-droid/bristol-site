#!/usr/bin/env python3
"""Figure : rendement apparent Y(T) et taux de défauts DL(T) (NUMC1, chapitre 4).

Formules du support [test, p. 12-13] : Y(T) = (1 + T A F / B)^(-B),
DL(T) = 1 - Y(1) / Y(T). Paramètres de l'exemple du support : F = 1,25 /cm²,
B = 0,5, A = 0,64 cm². Courbes recalculées (le support ne les trace pas).

Usage : python3 04-rendement-couverture.py [sortie.svg]
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '04-rendement-couverture.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 10, 'svg.fonttype': 'none'})
F, B, A = 1.25, 0.5, 0.64
T = np.linspace(0, 1, 501)
Y = (1 + T * A * F / B) ** (-B)
Y1 = (1 + A * F / B) ** (-B)
DL = 1 - Y1 / Y
fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))
ax[0].plot(T * 100, Y, color='k')
ax[0].axhline(Y1, color='#7E889B', ls=':', lw=1)
ax[0].text(2, Y1 + 0.012, f'Y(1) = {Y1:.2f}'.replace('.', ','), fontsize=9)
ax[0].set_xlabel('couverture de test T (%)'); ax[0].set_ylabel('Y(T)')
ax[0].set_title('Rendement apparent', fontsize=10)
Tz = np.linspace(0.90, 1, 301)
DLz = 1 - Y1 / (1 + Tz * A * F / B) ** (-B)
ax[1].plot(Tz * 100, DLz * 1e6, color='k')
ax[1].set_xlabel('couverture de test T (%)'); ax[1].set_ylabel('DL (ppm)')
ax[1].set_title('Taux de défauts non détectés', fontsize=10)
for a in ax:
    a.grid(True, color='#E4E4E7', lw=0.6)
    for s in ('top', 'right'):
        a.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(SORTIE)
print(SORTIE)
