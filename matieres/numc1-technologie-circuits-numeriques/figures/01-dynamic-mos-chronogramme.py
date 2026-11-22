#!/usr/bin/env python3
"""Figure : fonctionnement d'une porte Dynamic-MOS (NUMC1, chapitre 1).

D'après le support [techno, p. 12] (slide 28) : phase de précharge (H = 0,
C_L chargée à VDD), phase d'évaluation (H = 1, C_L conservée à VDD ou
déchargée vers gnd selon le réseau pull-down). Les deux cas de sortie et
la forme exponentielle de la décharge sont reconstruits (allure qualitative).

Usage : python3 01-dynamic-mos-chronogramme.py [sortie.svg]
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '01-dynamic-mos-chronogramme.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 10, 'svg.fonttype': 'none'})
GRIS = '#7E889B'
t = np.linspace(0, 4, 2000, endpoint=False)
H = ((t % 2) >= 1).astype(float)              # 0 : précharge, 1 : évaluation
# cas 1 : pull-down bloqué -> sortie reste à VDD
out1 = np.ones_like(t)
# cas 2 : pull-down passant pendant l'évaluation -> décharge exponentielle
out2 = np.ones_like(t)
for k in range(2):
    m = (t >= 2 * k + 1) & (t < 2 * k + 2)
    out2[m] = np.exp(-(t[m] - (2 * k + 1)) / 0.12)
    m2 = (t >= 2 * k + 2) & (t < 2 * k + 2.15)          # recharge rapide en précharge
    out2[m2] = 1 - np.exp(-(t[m2] - (2 * k + 2)) / 0.03) * out2[np.searchsorted(t, 2 * k + 2) - 1]
fig, ax = plt.subplots(3, 1, figsize=(7, 4.2), sharex=True)
ax[0].plot(t, H, color='k'); ax[0].set_ylabel('H')
ax[1].plot(t, out1, color='k'); ax[1].set_ylabel('out\n(PDN bloqué)')
ax[2].plot(t, out2, color='k'); ax[2].set_ylabel('out\n(PDN passant)')
for a in ax:
    a.set_yticks([0, 1]); a.set_yticklabels(['0', '1']); a.set_ylim(-0.2, 1.3)
    for x in (1, 2, 3):
        a.axvline(x, color=GRIS, ls=':', lw=0.8)
    for s in ('top', 'right'):
        a.spines[s].set_visible(False)
for x0, nom in ((0.5, 'précharge'), (1.5, 'évaluation'), (2.5, 'précharge'), (3.5, 'évaluation')):
    ax[0].text(x0, 1.15, nom, ha='center', fontsize=9)
ax[2].set_xticks([]); ax[2].set_xlabel('temps')
fig.tight_layout()
fig.savefig(SORTIE)
print(SORTIE)
