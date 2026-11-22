#!/usr/bin/env python3
"""Figure : flot de conception FPGA (NUMC1, chapitre 3).

D'après le support [conception, p. 29-35 ; contraintes saisies avec la description, p. 35] (diapositives construites pas à pas),
redessinée : chaîne principale à gauche, vérifications à droite.

Usage : python3 03-flot-conception-fpga.py [sortie.svg]
Aucune dépendance (SVG écrit à la main).
"""
import os, sys

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '03-flot-conception-fpga.svg')
NOIR, BLEU = '#1a1a1a', '#2F54C8'
el = ['<defs><marker id="f" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">'
      f'<path d="M0,0 L10,4 L0,8 z" fill="{NOIR}"/></marker></defs>']
def boite(x, y, w, h, lignes, fond='#F4F4F5'):
    el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fond}" stroke="{NOIR}" stroke-width="1.4"/>')
    n = len(lignes)
    for k, s in enumerate(lignes):
        yy = y + h / 2 + (k - (n - 1) / 2) * 17 + 5
        el.append(f'<text x="{x + w / 2}" y="{yy}" font-size="14" text-anchor="middle" fill="{NOIR}">{s}</text>')
def fleche(x1, y1, x2, y2, dash=False):
    d = ' stroke-dasharray="5,4"' if dash else ''
    el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NOIR}" stroke-width="1.5" marker-end="url(#f)"{d}/>')

X, W, H, PAS = 60, 230, 46, 78
etapes = [['Description VHDL', '+ contraintes'], ['Synthèse', '→ description RTL'], ['Implémentation', '→ placement / routage'],
          ['Fichier bitstream'], ['Programmation du FPGA'], ['Test électrique', 'et fonctionnel']]
ys = [30 + PAS * k for k in range(len(etapes))]
for k, (y, e) in enumerate(zip(ys, etapes)):
    boite(X, y, W, H, e, fond='white' if k in (3,) else '#F4F4F5')
    if k:
        fleche(X + W / 2, ys[k - 1] + H, X + W / 2, y)
# contraintes : saisies avec la description VHDL (design entry), comme sur [conception, p. 32-35]
# vérifications
XV = X + W + 230
boite(XV, ys[0] + 3, 200, 40, ['Simulation', 'comportementale'], fond='#EEF2FB')
fleche(X + W, ys[0] + 23, XV, ys[0] + 23, dash=True)
boite(XV, ys[2] + 3, 200, 40, ['Simulation', 'avec timing'], fond='#EEF2FB')
fleche(X + W, ys[2] + 23, XV, ys[2] + 23, dash=True)
el.append(f'<text x="{XV + 100}" y="{ys[4] + 10}" font-size="12" text-anchor="middle" fill="{NOIR}">tirets : vérification</text>')

Wt, Ht = XV + 230, ys[-1] + H + 30
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wt}" height="{Ht}" viewBox="0 0 {Wt} {Ht}" font-family="sans-serif">',
       '<rect width="100%" height="100%" fill="white"/>'] + el + ['</svg>']
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(svg))
print(SORTIE)
