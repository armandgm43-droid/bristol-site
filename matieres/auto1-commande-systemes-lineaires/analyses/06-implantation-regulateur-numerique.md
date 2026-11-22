# AUTO1 ch. 6 — Implantation d'un régulateur numérique : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 10, 12 (objectif, plan § 12-13) |
| `implantation` | `sources/auto1/support/implantation-correcteurs.pdf` | officielle | p. 1-13 (texte extrait ; p. 4, 8, 13 lues sur image) |

Les notes manuscrites de l'ancien élève s'arrêtent au § 11 (p. 91) : rien sur l'implantation. Aucun TD d'implantation reçu.

## 2. Contenu repris

p. 1 (transformer et mettre en forme), p. 2 (problèmes d'arrondis, conditions), p. 3 (deux types, exemple $C(w)$, $T = 0{,}005$ s), p. 4 (Bode de $C(w)$, capture d'un outil de réglage : décrit en une phrase), p. 5-7 (cascade : méthodologie, `c2d`, coefficients, zpk, pôle $1{,}000000000000944$), p. 8 (parallèle : motivation, avantages ; capture Simulink d'une autre décomposition, non reprise), p. 9-12 (`residue`, regroupement du second ordre, cinq éléments), p. 13 (schéma Simulink de l'implantation parallèle) → F18.

## 3. Blocs *À vérifier*

Aucun : toutes les valeurs vérifiables sont confirmées (gains et pôles des cinq éléments simples, image des pôles par $w = \frac{z-1}{z+1}$, regroupement $C_1$). L'écart entre la paire de pôles complexes de la cascade ($-0{,}5443 \pm 0{,}2086j$) et de la décomposition parallèle ($-0{,}5406 \pm 0{,}2189j$, image exacte) n'est pas une erreur du support mais une illustration de son propos (mauvais conditionnement) : signalé en *Complément*.

Non repris : la valeur « 0,9972697 au lieu de 0,9999997 » (p. 8) est citée telle quelle ; elle ne correspond à aucun coefficient de l'exemple affiché (probablement un autre réglage, cf. la capture Simulink de la p. 8 dont les coefficients diffèrent) — pas de bloc, la phrase est générale.

## 4. Corrections de forme

- « une des meilleures structure » → « structures » ; « Pour le 1er éléments » → « élément ».

## 5. Choix par défaut

- Coefficients en format long : seuls ceux du dénominateur sont recopiés en entier (ceux du numérateur : premier et dernier), le reste étant dans @eq-cz-cascade.
- Tableau des résidus et pôles arrondi à 6-7 chiffres (le support donne 16 chiffres).
- Figure F18 `06-implantation` (cascade et parallèle redessinées).
- *Compléments* : pourquoi un $f_e$ trop grand dégrade le conditionnement (pôles $\approx 1 + p_0T$, chiffrage des trois arrondis du support) ; lecture de `c2d(…, 2, 'tustin')` ; somme des coefficients (pôle en 1) ; **coefficients à 4 chiffres affichés → régulateur instable** (racine 1,043, calcul numpy) ; écart des pôles complexes ; équations récurrentes des éléments ; avantage de la structure parallèle.
- § 13 « Exemples / TD » : renvoi aux partiels AU205 (correcteurs d'ordre 1).

## 6. Vérification (étape 6)

Recalculs (numpy) : racines du dénominateur en format long (pôle 1, 0,99292, 0,90577, 0,41668, $-0{,}5443 \pm 0{,}2086j$) et à 4 chiffres ; images $\frac{1+P}{1-P}$ et gains $\frac{R}{1-P}$ ; second ordre $C_1$ (Tustin $T = 2$ de $\frac{13545s - 148{,}57}{s^2 + 5{,}0968s + 9{,}3522}$ : $z^2 + 1{,}0812z + 0{,}3402$) ; constantes de temps $1/(1-p)$ des trois coefficients de la p. 2. Contrôles par script identiques aux ch. 4-5.

## 7. Validation et flashcards

Validation déléguée par Armand (2026-11-21) : statut `valide`, puis 8 cartes `flashcards/06-implantation-regulateur-numerique.yml`, statut `flashcards`.
