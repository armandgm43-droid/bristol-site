#!/usr/bin/env python3
"""Figure : architecture de l'interface du lecteur MP3 (TP 1 de NUME3).

Redessinée d'après la figure 4 de l'énoncé du TP 1 (architecture globale,
p. 6 du PDF) : mêmes blocs, mêmes noms de ports, mêmes liaisons. Les cinq
instances de detec_impulsion sont regroupées en un seul bloc ; l'horloge et
la remise à zéro (raz), reliées à tous les blocs séquentiels, ne sont pas
tracées.

Usage : py -3.12 tp01-architecture.py [sortie.svg]
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'tp01-architecture.svg')
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 8, 'svg.fonttype': 'none'})

BLEU = '#DCE7F3'
fig, ax = plt.subplots(figsize=(10.5, 6.2))


def bloc(x0, y0, x1, y1, nom, sous_titre=''):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=BLEU, edgecolor='k', lw=0.9))
    ax.text((x0 + x1) / 2, y1 + 0.12, nom, ha='center', va='bottom', fontweight='bold', fontsize=8.5)
    if sous_titre:
        ax.text((x0 + x1) / 2, y0 - 0.12, sous_titre, ha='center', va='top', fontsize=7, color='#555555')


def port_g(x, y, nom):
    ax.text(x + 0.08, y, nom, ha='left', va='center', fontsize=7)


def port_d(x, y, nom):
    ax.text(x - 0.08, y, nom, ha='right', va='center', fontsize=7)


def fil(points, bus=False):
    xs, ys = zip(*points)
    ax.plot(xs, ys, color='#2E6B3A', lw=2.0 if bus else 0.9, solid_capstyle='butt')


def point(x, y):
    ax.plot([x], [y], 'o', color='#2E6B3A', ms=3)


# --- detec_impulsion (5 instances) ---
bloc(1.3, 5.6, 3.1, 9.7, 'detec_impulsion ×5', 'Reg_B_CENTER … Reg_B_UP')
entrees = [('Bouton_CENTER', 9.3), ('Bouton_LEFT', 8.6), ('Bouton_RIGHT', 7.9), ('Bouton_UP', 7.2), ('Bouton_DOWN', 6.5)]
for nom, y in entrees:
    ax.text(0.95, y, nom, ha='right', va='center', fontsize=7.5)
    fil([(1.0, y), (1.3, y)])
    port_g(1.3, y, 'INPUT')
    port_d(3.1, y, 'OUTPUT')

# --- fsm_MP3 ---
bloc(4.3, 5.6, 6.9, 9.7, 'fsm_MP3', "machine d'états")
for (nom, y), b in zip(entrees, ['B_CENTER', 'B_LEFT', 'B_RIGHT', 'B_UP', 'B_DOWN']):
    fil([(3.1, y), (4.3, y)])
    port_g(4.3, y, b)
sorties_fsm = [('PLAY_PAUSE', 9.3, 7.0), ('RESTART', 8.6, 7.2), ('FORWARD', 7.9, 7.4),
               ('VOLUME_UP', 7.2, 7.6), ('VOLUME_DW', 6.5, 7.8)]
for nom, y, _ in sorties_fsm:
    port_d(6.9, y, nom)

# --- gestion_freq ---
bloc(4.3, 2.0, 6.9, 3.6, 'gestion_freq', 'gestion_horloge')
port_d(6.9, 3.1, 'CE_affichage')
port_d(6.9, 2.4, 'CE_perception')

# --- cpt_1_9 ---
bloc(8.6, 8.5, 10.4, 10.1, 'cpt_1_9', 'compteur_1_9')
port_g(8.6, 9.7, 'incr')
port_g(8.6, 9.1, 'decr')
port_d(10.4, 9.4, 'sortie[3:0]')

# --- cpt_1_599 ---
bloc(8.6, 5.0, 10.4, 7.6, 'cpt_1_599', 'compteur_1_599')
for nom, y in [('enable', 7.35), ('init', 6.85), ('up_down', 6.2), ('c_e', 5.5)]:
    port_g(8.6, y, nom)
port_d(10.4, 6.4, 'sortie[9:0]')

# Liaisons FSM -> compteurs
x_pp, x_rs, x_fw, x_vu, x_vd = 7.3, 7.5, 7.7, 7.9, 8.1
fil([(6.9, 9.3), (x_pp, 9.3), (x_pp, 4.2)])
fil([(x_pp, 7.35), (8.6, 7.35)]); point(x_pp, 7.35)
fil([(6.9, 8.6), (x_rs, 8.6), (x_rs, 3.95)])
fil([(x_rs, 6.85), (8.6, 6.85)]); point(x_rs, 6.85)
fil([(6.9, 7.9), (x_fw, 7.9), (x_fw, 3.7)])
fil([(x_fw, 6.2), (8.6, 6.2)]); point(x_fw, 6.2)
fil([(6.9, 7.2), (x_vu, 7.2), (x_vu, 9.7), (8.6, 9.7)])
fil([(6.9, 6.5), (x_vd, 6.5), (x_vd, 9.1), (8.6, 9.1)])
# CE_affichage -> c_e
fil([(6.9, 3.1), (8.35, 3.1), (8.35, 5.5), (8.6, 5.5)])

# --- Trans ---
bloc(11.2, 3.4, 14.4, 10.1, 'Trans', 'transcodeur')
port_g(11.2, 9.4, 'nb_binaire_vol[3:0]')
port_g(11.2, 6.4, 'nb_binaire[9:0]')
for nom, y in [('PLAY_PAUSE', 4.2), ('RESTART', 3.95), ('FORWARD', 3.7)]:
    port_g(11.2, y, nom)
fil([(x_pp, 4.2), (11.2, 4.2)])
fil([(x_rs, 3.95), (11.2, 3.95)])
fil([(x_fw, 3.7), (11.2, 3.7)])
fil([(10.4, 9.4), (11.2, 9.4)], bus=True)
fil([(10.4, 6.4), (11.2, 6.4)], bus=True)
sorties_trans = ['S_uni_vol', 'S_cent', 'S_diz', 'S_uni', 'sortie1', 'sortie2', 'sortie3', 'sortie4']
ys_trans = [9.6 - 0.72 * k for k in range(8)]
for nom, y in zip(sorties_trans, ys_trans):
    port_d(14.4, y, nom + '[6:0]')

# --- mux8 ---
bloc(15.3, 3.4, 16.7, 10.1, 'mux8', 'mux8_1')
for k, y in enumerate(ys_trans):
    fil([(14.4, y), (15.3, y)], bus=True)
    port_g(15.3, y, f'E{k}[6:0]')
port_d(16.7, 6.36, 'S[6:0]')
port_d(16.7, 8.52, 'DP')
fil([(16.7, 6.36), (17.3, 6.36)], bus=True)
fil([(16.7, 8.52), (17.3, 8.52)])
ax.text(17.35, 6.36, 'Sept_Segments[6:0]', ha='left', va='center', fontsize=7.5)
ax.text(17.35, 8.52, 'DP', ha='left', va='center', fontsize=7.5)
ax.text(16.0, 3.55, 'COMMANDE[2:0]', ha='center', va='bottom', fontsize=6.5)

# --- mod8 ---
bloc(11.2, 0.6, 14.4, 2.2, 'mod8', 'modulo8')
port_g(11.2, 1.8, 'c_e')
port_d(14.4, 1.8, 'sortie[2:0]')
port_d(14.4, 1.0, 'AN[7:0]')
fil([(6.9, 2.4), (9.0, 2.4), (9.0, 1.8), (11.2, 1.8)])
fil([(14.4, 1.8), (16.0, 1.8), (16.0, 3.4)], bus=True)
fil([(14.4, 1.0), (17.3, 1.0)], bus=True)
ax.text(17.35, 1.0, 'AN[7:0]', ha='left', va='center', fontsize=7.5)

ax.text(-0.5, 0.6, 'horloge et raz : reliés à tous les blocs\nséquentiels (non tracés)', fontsize=7, color='#555555', va='bottom')
ax.set_xlim(-0.6, 19.0)
ax.set_ylim(0.2, 10.6)
ax.set_aspect('equal')
ax.axis('off')
fig.tight_layout()
fig.savefig(SORTIE, bbox_inches='tight')
print('écrit :', SORTIE)
