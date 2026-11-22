#!/usr/bin/env python3
"""Figure : colonnes de 3 cellules flash NAND (bits 1-0-1) et NOR (bits 0-1-0).

Solution des questions 1 et 2 du TD « Les mémoires numériques non volatiles »
(sources/numc1/td/tcin-td01-propagation-cmos-eeprom.pdf), rédigée par Claude.
Convention de l'énoncé : on ne dessine que les transistors NON programmés.
- NAND (grille programmable positivement) : cellule programmée = toujours
  passante -> remplacée par un fil ; transistor dessiné là où le bit vaut 1 ;
  ligne lue mise à 0, les autres à 1.
- NOR (grille programmable négativement) : cellule programmée = toujours
  bloquée -> absente ; transistor dessiné là où le bit vaut 0 ; ligne lue
  mise à 1, les autres à 0.

Usage : python3 02-colonnes-nand-nor.py [sortie.svg]
Aucune dépendance (SVG écrit à la main).
"""
import os, sys

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '02-colonnes-nand-nor.svg')
NOIR = '#1a1a1a'
el = []
def ligne(x1, y1, x2, y2, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NOIR}" stroke-width="{w}"{d}/>')
def texte(x, y, s, taille=14, anc='middle', style=''):
    el.append(f'<text x="{x}" y="{y}" font-size="{taille}" text-anchor="{anc}" fill="{NOIR}" {style}>{s}</text>')
def point(x, y):
    el.append(f'<circle cx="{x}" cy="{y}" r="2.8" fill="{NOIR}"/>')
def cellule(x, y):
    """Transistor à grille flottante vertical, drain en (x, y-22), source en (x, y+22) ;
    renvoie l'abscisse de la grille de commande."""
    ligne(x, y - 22, x, y - 12); ligne(x, y + 12, x, y + 22)
    ligne(x, y - 12, x - 10, y - 12); ligne(x, y + 12, x - 10, y + 12)
    ligne(x - 10, y - 15, x - 10, y + 15, w=2.2)
    ligne(x - 15, y - 13, x - 15, y + 13, w=1.3)      # grille flottante
    ligne(x - 20, y - 13, x - 20, y + 13, w=2.2)      # grille de commande
    return x - 20
def charge(x, y):
    ligne(x, y, x, y + 10)
    el.append(f'<rect x="{x-7}" y="{y+10}" width="14" height="30" fill="white" stroke="{NOIR}" stroke-width="1.6"/>')
    ligne(x, y + 40, x, y + 52)
def masse(x, y):
    ligne(x - 12, y, x + 12, y, w=2); ligne(x - 7, y + 5, x + 7, y + 5, w=2); ligne(x - 3, y + 10, x + 3, y + 10, w=2)

# ---------- NAND : bits 1, 0, 1 ----------
xc = 200
texte(150, 30, 'Flash NAND : 1 – 0 – 1', taille=16, style='font-weight="bold"')
ligne(xc - 20, 60, xc + 20, 60, w=2.2); texte(xc + 26, 65, 'VDD', anc='start')
charge(xc, 60)
point(xc, 112); ligne(xc, 112, xc + 60, 112); texte(xc + 66, 117, 'B (bit line)', anc='start')
bits = [1, 0, 1]
y = 150
ligne(xc, 112, xc, y - 22)
for i, b in enumerate(bits):
    yl = y
    ligne(40, yl, xc - 34, yl, w=1.0)
    texte(36, yl + 5, f'WL{i}', anc='end')
    if b:
        xg = cellule(xc, yl); ligne(xg, yl, xc - 34, yl, w=1.0)
        texte(xc + 10, yl + 5, f'bit {i} = 1 (non programmée)', taille=11, anc='start')
    else:
        ligne(xc, yl - 22, xc, yl + 22)
        texte(xc + 10, yl + 5, f'bit {i} = 0 (programmée : fil)', taille=11, anc='start')
    y += 56
    if i < 2:
        ligne(xc, yl + 22, xc, y - 22)
ligne(xc, y - 56 + 22, xc, y - 10); masse(xc, y - 10)
texte(150, y + 30, 'Lecture du mot i : WLi = 0, autres WL = 1', taille=12)

# ---------- NOR : bits 0, 1, 0 ----------
x0 = 470
texte(x0 + 140, 30, 'Flash NOR : 0 – 1 – 0', taille=16, style='font-weight="bold"')
xb = x0 + 230
ligne(xb - 20, 60, xb + 20, 60, w=2.2); texte(xb + 26, 65, 'VDD', anc='start')
charge(xb, 60)
point(xb, 112); ligne(xb, 112, xb + 50, 112); texte(xb + 56, 117, 'B', anc='start')
ligne(xb, 112, xb, 320)
bits = [0, 1, 0]
for i, b in enumerate(bits):
    yl = 150 + 56 * i
    ligne(x0, yl + 22, xb - 90, yl + 22, w=1.0)
    texte(x0 - 4, yl + 27, f'WL{i}', anc='end')
    if b == 0:
        xt = xb - 50
        point(xb, yl); ligne(xt, yl, xb, yl)
        ligne(xt, yl, xt, yl + 10)
        xg = cellule(xt, yl + 32)
        ligne(xg, yl + 32, xg - 20, yl + 32, w=1.0); ligne(xg - 20, yl + 32, xg - 20, yl + 22, w=1.0)
        ligne(xb - 90, yl + 22, xg - 20, yl + 22, w=1.0)
        ligne(xt, yl + 54, xt, yl + 60); masse(xt, yl + 60)
    else:
        texte(xb - 50, yl + 30, '(absente)', taille=11)
texte(x0 + 140, 360, 'Lecture du mot i : WLi = 1, autres WL = 0', taille=12)

W, H = 860, 380
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">',
       '<rect width="100%" height="100%" fill="white"/>'] + el + ['</svg>']
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(svg))
print(SORTIE)
