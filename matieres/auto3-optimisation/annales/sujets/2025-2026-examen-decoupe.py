#!/usr/bin/env python3
"""Découpe de l'épreuve d'optimisation EE7AU213 du 18/12/2025 (AUTO3) en images
(une par en-tête d'exercice et une par question).

Source : sources/auto3/corriges/2025-2026-corrige-examen.pdf, sujet en PDF vectoriel
dans lequel le corrigé manuscrit officiel est ajouté sous forme d'annotations.
Les pages sont rendues **sans les annotations** (pdftoppm -hide-annotations) :
les images ne contiennent que l'énoncé. Pages rendues à 200 dpi (1654 x 2339 px),
en couleur (courbes iso-critères) ; largeurs uniformisées à la fin.

Usage (depuis la racine du projet Bristol) :
    python3 matieres/auto3-optimisation/annales/sujets/2025-2026-examen-decoupe.py [racine] [dossier_sortie]
Dépendances : poppler-utils (pdftoppm), Pillow, numpy.
"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

RACINE = sys.argv[1] if len(sys.argv) > 1 else '.'
SORTIE = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(RACINE, 'sources/auto3/corriges/2025-2026-corrige-examen.pdf')
NOM = '2025-2026-examen'
MARGE = 15
DPI = 200

# (fichier, [(page du PDF, (x0, y0, x1, y1)), ...]) ; coordonnées à 200 dpi.
# Plusieurs morceaux = empilés verticalement.
BOITES = [
    ('ex1',      [(1, (150, 585, 1500, 805))]),
    ('ex1-q1',   [(1, (150, 808, 1500, 857))]),
    ('ex1-q2',   [(1, (150, 1735, 1500, 1778))]),
    ('ex2',      [(2, (150, 1105, 1500, 2180))]),
    ('ex2-q3',   [(3, (150, 150, 1500, 232))]),
    ('ex2-q4',   [(3, (150, 1368, 1500, 1418))]),
    ('ex2-q5',   [(4, (150, 150, 1500, 202))]),
    ('ex3',      [(4, (150, 1185, 1500, 1668)), (5, (150, 150, 1500, 1310))]),
    ('ex3-q6',   [(4, (150, 1705, 1500, 1752))]),
    ('ex3-q7',   [(4, (150, 1749, 1500, 1828))]),
    ('ex3-q8',   [(4, (150, 1826, 1500, 1872))]),
    ('ex3-q9',   [(4, (150, 2147, 1500, 2195))]),
    ('ex3-q10',  [(5, (150, 2147, 1500, 2195))]),
]


def page(num, tmp):
    base = os.path.join(tmp, f'p{num}')
    subprocess.run(['pdftoppm', '-r', str(DPI), '-f', str(num), '-l', str(num),
                    '-singlefile', '-hide-annotations', '-png', PDF, base], check=True)
    return Image.open(base + '.png').convert('RGB')


def rogner(im, seuil=200, min_px=2):
    """Rogne au contenu puis ajoute une marge blanche."""
    a = np.asarray(im.convert('L')) < seuil
    lignes = np.where(a.sum(axis=1) >= min_px)[0]
    cols = np.where(a.sum(axis=0) >= min_px)[0]
    serre = im.crop((cols[0], lignes[0], cols[-1] + 1, lignes[-1] + 1))
    out = Image.new('RGB', (serre.width + 2 * MARGE, serre.height + 2 * MARGE), 'white')
    out.paste(serre, (MARGE, MARGE))
    return out


def empiler(ims):
    """Empile verticalement des morceaux (alignés à gauche)."""
    w = max(i.width for i in ims)
    out = Image.new('RGB', (w, sum(i.height for i in ims)), 'white')
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height
    return out


def main():
    os.makedirs(SORTIE, exist_ok=True)
    ims = {}
    with tempfile.TemporaryDirectory() as tmp:
        pages = {p: page(p, tmp) for p in sorted({p for _, m in BOITES for p, _ in m})}
        for nom, morceaux in BOITES:
            ims[nom] = empiler([rogner(pages[p].crop(b)) for p, b in morceaux])
    # Largeur uniformisée : toutes les images ont la largeur de la plus large
    # (plafonnée à 1400 px), marge blanche à droite.
    wmax = min(1400, max(i.width for i in ims.values()))
    for nom, im in ims.items():
        if im.width > 1400:
            im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
        fond = Image.new('RGB', (wmax, im.height), 'white')
        fond.paste(im, (0, 0))
        chemin = os.path.join(SORTIE, f'{NOM}-{nom}.png')
        fond.quantize(colors=64, dither=Image.Dither.NONE).save(chemin, optimize=True)
        print(chemin, fond.size, os.path.getsize(chemin), 'octets')


if __name__ == '__main__':
    main()
