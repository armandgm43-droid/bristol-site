#!/usr/bin/env python3
"""Figure : cellule élémentaire de FPGA, LUT à 4 entrées + bascule D + multiplexeur.

D'après le support [fpga, p. 27] (« Cellule = LUT (+ bascule) »), redessinée.

Usage : python3 05-cellule-lut4.py [sortie.svg]
Aucune dépendance (SVG écrit à la main).
"""
import os, sys
SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '05-cellule-lut4.svg')
NOIR = '#1a1a1a'
el = []
def ligne(x1, y1, x2, y2, w=1.5):
    el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NOIR}" stroke-width="{w}"/>')
def texte(x, y, s, t=14, anc='middle', style=''):
    el.append(f'<text x="{x}" y="{y}" font-size="{t}" text-anchor="{anc}" fill="{NOIR}" {style}>{s}</text>')
def rect(x, y, w, h, fond='white'):
    el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fond}" stroke="{NOIR}" stroke-width="1.6"/>')
# LUT
rect(120, 40, 110, 140, '#F4F4F5'); texte(175, 105, 'LUT4'); texte(175, 125, '(16 bits)', 12)
for k in range(4):
    y = 60 + 33 * k
    ligne(50, y, 120, y); texte(44, y + 5, f'In{k+1}', anc='end')
ligne(230, 110, 300, 110)
el.append('<circle cx="270" cy="110" r="3" fill="#1a1a1a"/>')
# bascule D
rect(300, 85, 70, 70); texte(312, 115, 'D', 13, 'start'); texte(358, 115, 'Q', 13, 'end')
el.append(f'<path d="M300,140 L310,147 L300,154" fill="none" stroke="{NOIR}" stroke-width="1.4"/>')
ligne(270, 170, 300, 170); ligne(300, 170, 300, 147)
texte(262, 175, 'clk', 12, 'end')
# multiplexeur
el.append(f'<path d="M430,60 L470,80 L470,160 L430,180 Z" fill="white" stroke="{NOIR}" stroke-width="1.6"/>')
ligne(270, 110, 270, 75); ligne(270, 75, 430, 75); texte(440, 80, '0', 12, 'start')
texte(440, 155, '1', 12, 'start')
# relier Q à l'entrée 1 du mux (y = 150)
ligne(370, 110, 395, 110); ligne(395, 110, 395, 150); ligne(395, 150, 430, 150)
ligne(470, 120, 530, 120); texte(538, 125, 'OUT', anc='start')
ligne(450, 170, 450, 210); texte(450, 225, 'bit de configuration', 12)
texte(175, 215, 'logique combinatoire', 12); texte(335, 200, 'logique séquentielle', 12)
W, H = 600, 240
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">',
       '<rect width="100%" height="100%" fill="white"/>'] + el + ['</svg>']
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(svg))
print(SORTIE)
