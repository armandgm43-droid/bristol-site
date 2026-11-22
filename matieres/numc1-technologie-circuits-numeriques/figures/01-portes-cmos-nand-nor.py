#!/usr/bin/env python3
"""Figure : portes CMOS NAND et NOR à deux entrées (NUMC1, chapitre 1).

D'après le support [techno, p. 6] (slide 17), redessinée.
NAND : deux PMOS en parallèle (pull-up), deux NMOS en série (pull-down).
NOR  : deux PMOS en série (pull-up), deux NMOS en parallèle (pull-down).

Usage : python3 01-portes-cmos-nand-nor.py [sortie.svg]
Aucune dépendance (SVG écrit à la main).
"""
import os, sys

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '01-portes-cmos-nand-nor.svg')
NOIR = '#1a1a1a'
el = []

def ligne(x1, y1, x2, y2, w=1.6):
    el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NOIR}" stroke-width="{w}"/>')

def texte(x, y, s, taille=15, anc='middle', style=''):
    el.append(f'<text x="{x}" y="{y}" font-size="{taille}" text-anchor="{anc}" fill="{NOIR}" {style}>{s}</text>')

def point(x, y):
    el.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{NOIR}"/>')

def mos(x, y, nom, p=False):
    """MOS vertical : drain/source en (x, y-25) et (x, y+25), grille à gauche.
    Un PMOS porte un rond sur la grille."""
    ligne(x, y - 25, x, y - 12); ligne(x, y + 12, x, y + 25)
    ligne(x, y - 12, x - 10, y - 12); ligne(x, y + 12, x - 10, y + 12)
    ligne(x - 10, y - 15, x - 10, y + 15, w=2.4)
    ligne(x - 17, y - 13, x - 17, y + 13, w=2.4)
    if p:
        el.append(f'<circle cx="{x-22}" cy="{y}" r="4" fill="white" stroke="{NOIR}" stroke-width="1.6"/>')
        ligne(x - 26, y, x - 40, y)
    else:
        ligne(x - 17, y, x - 40, y)
    texte(x - 44, y + 5, nom, anc='end')
    texte(x + 8, y + 5, 'P' if p else 'N', taille=12, anc='start', style='font-style="italic"')

def rail(x1, x2, y, nom):
    ligne(x1, y, x2, y, w=2.4)
    texte((x1 + x2) / 2, y - 8 if nom == 'VDD' else y + 20, nom, taille=14)

# ---------- NAND (origine x0) ----------
x0 = 40
rail(x0 + 40, x0 + 230, 40, 'VDD')
# PMOS en parallèle
for xp, nom in ((x0 + 100, 'A'), (x0 + 200, 'B')):
    ligne(xp, 40, xp, 75); mos(xp, 100, nom, p=True); ligne(xp, 125, xp, 150)
ligne(x0 + 100, 150, x0 + 200, 150)
point(x0 + 200, 150); ligne(x0 + 200, 150, x0 + 260, 150); texte(x0 + 268, 155, 'S', anc='start')
ligne(x0 + 200, 150, x0 + 200, 175)
mos(x0 + 200, 200, 'A'); mos(x0 + 200, 250, 'B')
ligne(x0 + 200, 275, x0 + 200, 300)
rail(x0 + 150, x0 + 250, 300, 'gnd')
texte(x0 + 150, 345, 'NAND : S = /(A·B)', taille=16, style='font-weight="bold"')

# ---------- NOR (origine x1) ----------
x1 = 380
rail(x1 + 120, x1 + 220, 40, 'VDD')
ligne(x1 + 170, 40, x1 + 170, 50)
mos(x1 + 170, 75, 'A', p=True); mos(x1 + 170, 125, 'B', p=True)
ligne(x1 + 170, 150, x1 + 170, 175)
point(x1 + 170, 175); ligne(x1 + 170, 175, x1 + 290, 175); texte(x1 + 298, 180, 'S', anc='start')
ligne(x1 + 120, 175, x1 + 220, 175)
for xn, nom in ((x1 + 120, 'A'), (x1 + 220, 'B')):
    ligne(xn, 175, xn, 200); mos(xn, 225, nom); ligne(xn, 250, xn, 300)
rail(x1 + 90, x1 + 250, 300, 'gnd')
texte(x1 + 170, 345, 'NOR : S = /(A+B)', taille=16, style='font-weight="bold"')

W, H = 720, 370
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">',
       '<rect width="100%" height="100%" fill="white"/>'] + el + ['</svg>']
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(svg))
print(SORTIE)
