#!/usr/bin/env python3
"""Découpe de l'énoncé du TD de bruit d'EANA2 en images (une par question).

Source : sources/eana2/td/td-bruit.pdf (4 p., PDF vectoriel, module EA 233).
Pages rendues à 200 dpi avec pdftoppm, en niveaux de gris ; coordonnées
(y0, y1) en pixels à 200 dpi, relevées avec `pdftotext -bbox-layout`.
Les intertitres de l'énoncé (« Etude de la charge résistive », « Etude en
bruit »…) sont rattachés à la question qui les suit. La page 4 (rappels :
modèles usuels de bruit) forme une image à part. Largeurs uniformisées
(marge blanche à droite).

Usage (depuis la racine du projet Bristol) :
    python3 matieres/eana2-chaine-acquisition/td/sujets/decoupe-td.py [racine] [dossier_sortie]
Dépendances : poppler-utils (pdftoppm), Pillow, numpy.
"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

RACINE = sys.argv[1] if len(sys.argv) > 1 else '.'
SORTIE = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
DPI = 200
MARGE = 15
X0, X1 = 150, 1560

TD = {
    'td01': ('td-bruit.pdf', {
        'td01-ex1':    [(1, 480, 1250)],
        'td01-ex1-q1': [(1, 1335, 1445)],
        'td01-ex1-q2': [(1, 1450, 1502)],
        'td01-ex1-q3': [(1, 1510, 1572)],
        'td01-ex1-q4': [(1, 1584, 1646)],
        'td01-ex1-q5': [(1, 1712, 1822)],
        'td01-ex1-q6': [(1, 1830, 1952)],
        'td01-ex1-q7': [(1, 1958, 2010)],
        'td01-ex1-q8': [(1, 2018, 2080)],
        'td01-ex2':    [(2, 190, 708)],
        'td01-ex2-q1': [(2, 740, 850)],
        'td01-ex2-q2': [(2, 855, 905)],
        'td01-ex2-q3': [(2, 912, 964)],
        'td01-ex2-q4': [(2, 970, 1020)],
        'td01-ex2-q5': [(2, 1027, 1194)],
        'td01-ex2-q6': [(2, 1200, 1745)],
        'td01-ex3':    [(3, 190, 638)],
        'td01-ex3-q1': [(3, 688, 800)],
        'td01-ex3-q2': [(3, 803, 918)],
        'td01-ex3-q3': [(3, 976, 1142)],
        'td01-ex3-q4': [(3, 1160, 1222)],
        'td01-ex3-q5': [(3, 1242, 1352)],
        'td01-ex3-q6': [(3, 1374, 1782)],
        'td01-rappels': [(4, 190, 1990)],
    }),
}


def page(pdf, num, tmp):
    base = os.path.join(tmp, f'p{num}')
    subprocess.run(['pdftoppm', '-r', str(DPI), '-f', str(num), '-l', str(num),
                    '-singlefile', '-gray', '-png', pdf, base], check=True)
    return Image.open(base + '.png').convert('L')


def rogner(im, seuil=200, min_px=1):
    a = np.asarray(im) < seuil
    lignes = np.where(a.sum(axis=1) >= min_px)[0]
    cols = np.where(a.sum(axis=0) >= min_px)[0]
    if len(lignes) == 0:
        return im
    return im.crop((cols[0], lignes[0], cols[-1] + 1, lignes[-1] + 1))


def empiler(morceaux, ecart=12):
    w = max(m.width for m in morceaux)
    h = sum(m.height for m in morceaux) + ecart * (len(morceaux) - 1)
    out = Image.new('L', (w, h), 255)
    y = 0
    for m in morceaux:
        out.paste(m, (0, y))
        y += m.height + ecart
    return out


def main():
    os.makedirs(SORTIE, exist_ok=True)
    for td, (fichier, boites) in TD.items():
        pdf = os.path.join(RACINE, 'sources/eana2/td', fichier)
        ims = {}
        with tempfile.TemporaryDirectory() as tmp:
            pages = {}
            for nom, morceaux in boites.items():
                parts = []
                for p, y0, y1 in morceaux:
                    if p not in pages:
                        pages[p] = page(pdf, p, tmp)
                    parts.append(rogner(pages[p].crop((X0, y0, X1, y1))))
                im = empiler(parts)
                out = Image.new('L', (im.width + 2 * MARGE, im.height + 2 * MARGE), 255)
                out.paste(im, (MARGE, MARGE))
                ims[nom] = out
        wmax = max(i.width for i in ims.values())
        for nom, im in ims.items():
            fond = Image.new('L', (wmax, im.height), 255)
            fond.paste(im, (0, 0))
            chemin = os.path.join(SORTIE, f'{nom}.png')
            fond.quantize(colors=16, dither=Image.Dither.NONE).save(chemin, optimize=True)
            print(chemin, fond.size)


if __name__ == '__main__':
    main()
