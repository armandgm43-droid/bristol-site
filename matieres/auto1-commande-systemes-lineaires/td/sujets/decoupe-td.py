#!/usr/bin/env python3
"""Découpe des énoncés des TD d'AUTO1 en images (une par question).

Sources (sources/auto1/td/) : td01-1-synthese-pi.pdf (7 p.), td01-2-synthese-pd.pdf (3 p.),
td03-suite-cdc-pi-pid.pdf (4 p.) : PDF vectoriels (Word), énoncé et éléments de correction
mêlés ; td02-abaque-nichols.pdf (1 p.) : scan.
Pages rendues à 200 dpi avec pdftoppm, en niveaux de gris ; coordonnées (y0, y1) en pixels
à 200 dpi, relevées avec `pdftotext -bbox-layout`. Une image peut assembler plusieurs
morceaux (empilés verticalement). Les images `-fig-` sont des figures (Matlab) des éléments
de correction officiels. Largeurs uniformisées par TD (marge blanche à droite).

Usage (depuis la racine du projet Bristol) :
    python3 matieres/auto1-commande-systemes-lineaires/td/sujets/decoupe-td.py [racine] [dossier_sortie]
Dépendances : poppler-utils (pdftoppm), Pillow, numpy.
"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

RACINE = sys.argv[1] if len(sys.argv) > 1 else '.'
SORTIE = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
DPI = 200
MARGE = 15
X0, X1 = 60, 1600

TD = {
    'td01-1': ('td01-1-synthese-pi.pdf', {
        'td01-1-enonce':    [(1, 195, 545)],
        'td01-1-q1':        [(1, 575, 615)],
        'td01-1-fig-bode':  [(1, 670, 1425)],
        'td01-1-fig-nichols': [(2, 225, 1150)],
        'td01-1-q2':        [(2, 1195, 1236)],
        'td01-1-q3':        [(3, 198, 239)],
        'td01-1-fig-bo-bf': [(3, 295, 1680)],
        'td01-1-q4':        [(4, 198, 239)],
        'td01-1-fig-temporel': [(4, 255, 1570)],
        'td01-1-q5':        [(5, 192, 239)],
        'td01-1-fig-q5':    [(5, 288, 848)],
        'td01-1-q6':        [(5, 1080, 1170)],
        'td01-1-q7':        [(6, 566, 693)],
        'td01-1-q8':        [(6, 1811, 1900)],
    }),
    'td01-2': ('td01-2-synthese-pd.pdf', {
        'td01-2-enonce':    [(1, 199, 660)],
        'td01-2-q9':        [(2, 1226, 1277)],
        'td01-2-exemple2':  [(3, 855, 2070)],
    }),
    'td03': ('td03-suite-cdc-pi-pid.pdf', {
        'td03-ex3':         [(1, 80, 1220)],
        'td03-q1-1':        [(1, 1294, 1535)],
        'td03-q1-2':        [(1, 1571, 1812)],
        'td03-q1-3':        [(1, 1848, 2004)],
        'td03-q1-4':        [(1, 2040, 2252), (2, 80, 198)],
        'td03-q1-5':        [(2, 235, 432)],
        'td03-q1-6':        [(2, 469, 586)],
        'td03-partie2':     [(2, 622, 704)],
        'td03-q2-1':        [(2, 704, 911)],
        'td03-q2-2':        [(2, 947, 1064)],
        'td03-q2-3':        [(2, 1101, 1179)],
    }),
}


def rendre(pdf, dossier):
    pref = os.path.join(dossier, 'p')
    subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', '-png', pdf, pref], check=True)
    pages = {}
    for f in os.listdir(dossier):
        if f.startswith('p-') and f.endswith('.png'):
            pages[int(f[2:-4])] = Image.open(os.path.join(dossier, f)).convert('L')
    return pages


def rogner(im):
    a = np.array(im) < 200
    ys, xs = np.where(a)
    if len(ys) == 0:
        return im
    return im.crop((max(xs.min() - MARGE, 0), max(ys.min() - MARGE, 0),
                    min(xs.max() + MARGE, im.width), min(ys.max() + MARGE, im.height)))


def main():
    for td, (pdf, images) in TD.items():
        with tempfile.TemporaryDirectory() as tmp:
            pages = rendre(os.path.join(RACINE, 'sources/auto1/td', pdf), tmp)
            res = {}
            for nom, morceaux in images.items():
                parts = [rogner(pages[p].crop((X0, y0, X1, y1))) for p, y0, y1 in morceaux]
                w = max(p.width for p in parts); h = sum(p.height for p in parts)
                im = Image.new('L', (w, h), 255); y = 0
                for p in parts:
                    im.paste(p, (0, y)); y += p.height
                res[nom] = im
            w = max(im.width for n, im in res.items() if '-fig-' not in n)
            for nom, im in res.items():
                if '-fig-' not in nom and im.width < w:
                    f = Image.new('L', (w, im.height), 255); f.paste(im, (0, 0)); im = f
                im.save(os.path.join(SORTIE, nom + '.png'), optimize=True)
                print(nom, im.size)
    # TD 2 : feuille scannée entière, réduite à 1100 px de large
    with tempfile.TemporaryDirectory() as tmp:
        pages = rendre(os.path.join(RACINE, 'sources/auto1/td/td02-abaque-nichols.pdf'), tmp)
        im = rogner(pages[1]); im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(os.path.join(SORTIE, 'td02-abaque.png'), optimize=True); print('td02-abaque', im.size)


if __name__ == '__main__':
    main()
