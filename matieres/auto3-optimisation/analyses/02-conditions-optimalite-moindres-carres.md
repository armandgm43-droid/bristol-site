# AUTO3 ch. 2 — Optimisation sans contrainte : conditions d'optimalité et moindres carrés : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (mandat du 19 novembre 2026).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `slides` | `sources/auto3/support/introduction-optimisation-malti.pdf` | officielle | p. 57-84 |
| `cours-1-2` | `sources/auto3/support/cours-1-2-ancienne-version.pdf` | officielle (version antérieure) | p. 17-19, 22 |
| `notes-2023-c12` | même fichier | externe (ancien élève, 2023) | p. 15-16, 20-21, 23-24 |

Pages non reprises du fichier `cours-1-2` : p. 25-26 (photo et solution manuscrite de l'exercice 2 de l'examen 2021-2022, déjà traité dans la page d'annale [partiel 2021-2022](../annales/2021-2022-partiel.qmd)).

## 2. Contenu repris

Support : p. 59 (minima locaux et globaux), p. 60-61 (existence, unicité avec démonstration, exemple 11, théorème 8 et contre-exemple), p. 62-65 (condition nécessaire du premier ordre et démonstration, point stationnaire, points selles, cas convexe et démonstration), p. 66-69 (second ordre, démonstration, condition suffisante, contre-exemples, domaine fermé, Weierstrass, directions admissibles), p. 71-84 (moindres carrés : droite, cadre général, formulation linéaire, conditions d'optimalité, pondération, parabole, parabole contrainte, modèle exponentiel ; codes Matlab résumés).

Version antérieure : p. 17 (C.N.S. du cas convexe en français ; exercice paramétré $x^2 + y^2 + 2\alpha xy - x - y + 1$), p. 18 (exercice $x^3 + 3xy^2 - 15x - 12y$), p. 19 (but de la pondération), p. 22 (démarche de la parabole contrainte ; question de la norme 4).

Notes externes : p. 15 (méthode de classement des points critiques), p. 15-16 (exemple $y^4 - 3xy + x^2$), p. 20 (démonstration de la formule des moindres carrés, version pondérée), p. 21 (parabole contrainte : non reprise, voir § 6), p. 23 (astuce du log), p. 24 (norme 4).

Non repris : la liste d'exercices de la version antérieure p. 19 (diapositive « Exercices » : $x_1^2 - x_2^2$, $x^4 + y^4 - 2(x - y)^2$, $g$, $h$, $k$ sur $\mathbb{R}^3$) — cinq énoncés sans corrigé, non traités pour garder le chapitre centré sur le support 2026-2027 ; à ajouter si Armand le souhaite.

## 3. Blocs *À vérifier* (tous tranchés, source corrigée)

| id | Question | Décision |
|---|---|---|
| `av-transposees-gradient` | p. 67 : $g''(0) = \nabla^2 J d\,d$ ; p. 69 : $\nabla J(x^*)d$ | $d^T\nabla^2 J\,d$ ; $\nabla J(x^*)^Td$ |
| `av-argmin` | p. 74 : $x^* = \min_x J(x)$ | $x^* = \arg\min_x J(x)$ |
| `av-parabole-contrainte` | p. 81 : contrainte « passe par (2017, 30) » absente du critère | $c = 30 - 2017^2a - 2017b$, moindres carrés en $(a, b)$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme (sans bloc)

- p. 75 : parenthèse ouvrante manquante dans $x^* = (\Phi^T\Phi)^{-1}\Phi^TY$ (signalée en *Complément*).
- p. 79 et 81 : « *Find the coefficients a and b* » pour trois coefficients $a$, $b$, $c$ (signalé en *Complément*).
- p. 62 : « represent » → représente ; p. 61 : « derivates » → dérivées ; p. 69 : « for all every » → pour toute.
- Version antérieure p. 17 : « Conditions nécessaire » → nécessaires.

## 5. Choix par défaut

- Les exercices de la version antérieure (p. 17-18) sont intégrés en section « Exercices » (pas de TD dans les sources) ; solution de l'ancien élève pour $y^4 - 3xy + x^2$, de Claude pour les deux autres.
- Résultats numériques des moindres carrés recalculés avec numpy et donnés en variable centrée $t = Y - 2017$ (lisibilité), avec les valeurs de $J$ du support confirmées (117,09 ; 92,98 ; 95,97 ; 94,72).
- La parabole contrainte est résolue avec $R = 30 + \alpha t^2 + \beta t$ (même famille de paraboles que l'élimination de $c$ proposée dans le bloc AV).
- Codes Matlab résumés par leurs lignes essentielles (`PHI\R`, pondération par `sqrt(W)`), non recopiés intégralement.
- Figures : F1 points selles (p. 64, surfaces recalculées, grille 25 × 25 pour limiter le poids du SVG) ; F2 chiffre d'affaires et cinq modèles en deux panneaux (p. 71-84, recalculés ; la parabole contrainte suit la décision `av-parabole-contrainte`). Non reprise : figure du code Matlab.
- Liens vers les annales corrigées existantes en fin de chapitre (pas de nouvelle page d'annale, hors mandat).

## 6. Sources externes : erreurs non reprises

- [notes-2023-c12, p. 21] parabole contrainte écrite $2017 = a(30)^2 + b \cdot 30 + c$ (abscisse et ordonnée inversées) : calcul non repris, signalé en *Complément*.
- [notes-2023-c12, p. 20] terme $-(\varphi^TC + C^T\varphi)$ dans la dérivée (à lire $-2\varphi^TC$) : expliqué en *Complément*, résultat final juste.
- [notes-2023-c12, p. 24] signe de $\partial J/\partial a$ (norme 4) : signalé, sans effet.
- [notes-2023-c12, p. 15] première ligne de points critiques « $(\pm 27/16, \pm 9/8)$ » corrigée par l'élève lui-même à la ligne suivante : seule la ligne juste est reprise.

## 7. Vérification (étape 6)

- Toutes les diapositives p. 59-84 reprises.
- Recalculs (sympy, numpy) : droite $a^* = 5{,}2286$, $J = 117{,}086$, $\det(2\Phi^T\Phi) = 420$ ; droite pondérée $5{,}871$, $J_W = 487{,}8$ ; parabole $J = 92{,}979$ ; parabole contrainte $J = 237{,}43$, sommet vers 2018,66, valeur 2022 ≈ 46,7 (cohérent avec la figure du support) ; exponentielles $J = 95{,}966$ et $94{,}722$ ; exercices : points critiques et hessiennes de $y^4 - 3xy + x^2$ ($-81/64$), de $x^3 + 3xy^2 - 15x - 12y$, discussion en $\alpha$ ($f^* = (2\alpha + 1)/(2(\alpha + 1))$, cohérent avec $3/4$ pour $\alpha = 1$).
- Script de contrôle : labels uniques, références et liens résolus, blocs équilibrés. Rendu Quarto non testé (Quarto absent du PC).

## 8. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis flashcards générées, statut `flashcards`.
