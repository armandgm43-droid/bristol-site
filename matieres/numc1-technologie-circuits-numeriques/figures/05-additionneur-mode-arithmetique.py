#!/usr/bin/env python3
"""Figure : additionneur complet dans un élément logique en mode arithmétique.

Solution de la question 2-3 du TD n° 4 « Synthèse d'additionneur dans un circuit
FPGA » (sources/numc1/td/td04-vhdl-synthese-additionneur-fpga.pdf), rédigée par
Claude et recoupée avec le corrigé d'un ancien élève (2023) : quatre LUT2 de
mêmes entrées (Ak, Bk), deux multiplexeurs 2 vers 1 commandés par la retenue
entrante C(k-1).
  Sk = A xor B si C(k-1) = 0, not(A xor B) si C(k-1) = 1 ;
  Ck = A.B     si C(k-1) = 0, A + B       si C(k-1) = 1.

Usage : python3 05-additionneur-mode-arithmetique.py [sortie.svg]
Aucune dépendance (SVG écrit à la main).
"""
import os, sys
SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '05-additionneur-mode-arithmetique.svg')
NOIR = '#1a1a1a'
el = []
def ligne(x1, y1, x2, y2, w=1.5):
    el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NOIR}" stroke-width="{w}"/>')
def texte(x, y, s, t=14, anc='middle'):
    el.append(f'<text x="{x}" y="{y}" font-size="{t}" text-anchor="{anc}" fill="{NOIR}">{s}</text>')
def point(x, y):
    el.append(f'<circle cx="{x}" cy="{y}" r="2.8" fill="{NOIR}"/>')
luts = [('LUT2 a', 'A ⊕ B'), ('LUT2 b', '/(A ⊕ B)'), ('LUT2 c', 'A · B'), ('LUT2 d', 'A + B')]
ys = [40, 110, 210, 280]
texte(40, 25, 'Ak', 14); texte(80, 25, 'Bk', 14)
ligne(40, 32, 40, 300); ligne(80, 32, 80, 310)
for (nom, f), y in zip(luts, ys):
    el.append(f'<rect x="150" y="{y}" width="110" height="50" fill="#F4F4F5" stroke="{NOIR}" stroke-width="1.6"/>')
    texte(205, y + 21, nom, 13); texte(205, y + 40, f, 13)
    ligne(40, y + 15, 150, y + 15); point(40, y + 15)
    ligne(80, y + 35, 150, y + 35); point(80, y + 35)
def mux(x, y0, y1, ent0, ent1, sortie, nom):
    el.append(f'<path d="M{x},{y0} L{x+36},{y0+18} L{x+36},{y1-18} L{x},{y1} Z" fill="white" stroke="{NOIR}" stroke-width="1.6"/>')
    texte(x + 8, ent0 + 5, '0', 11, 'start'); texte(x + 8, ent1 + 5, '1', 11, 'start')
    ym = (y0 + y1) / 2
    ligne(x + 36, ym, x + 100, ym); texte(x + 106, ym + 5, nom, 15, 'start')
    return x + 18, y1 - 9
# mux Sk
xs, ys_ = mux(330, 50, 165, 65, 135, None, 'Sk')
ligne(260, 65, 330, 65); ligne(260, 135, 330, 135)
# mux Ck
xc, yc = mux(330, 220, 335, 235, 305, None, 'Ck')
ligne(260, 235, 330, 235); ligne(260, 305, 330, 305)
# retenue entrante
ligne(348, 157, 348, 190); ligne(348, 190, 470, 190); ligne(348, 327, 348, 350); ligne(348, 350, 470, 350); ligne(470, 190, 470, 350)
point(470, 190)
ligne(470, 190, 470, 175); texte(470, 168, 'C(k−1)', 13)
W, H = 560, 370
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">',
       '<rect width="100%" height="100%" fill="white"/>'] + el + ['</svg>']
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(svg))
print(SORTIE)
