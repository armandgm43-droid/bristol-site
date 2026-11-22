# AUTO3 ch. 4 — Optimisation sous contraintes : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (mandat du 19 novembre 2026).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `slides` | `sources/auto3/support/introduction-optimisation-malti.pdf` | officielle | p. 6, 108-129 |

Aucune autre source : la version antérieure (`cours-1-2`, `cours-3-4`) ne couvre pas les contraintes ; pas de notes. Les annales corrigées existantes (KKT) sont liées en fin de chapitre.

## 2. Contenu repris

p. 110 (problème avec égalités), p. 111 (exemple 21), p. 112 (direction de descente, théorème 14, démonstration), p. 113-114 (gradients de $J$ et de la contrainte, sens arbitraire de la normale), p. 115 (points critiques), p. 117 (lagrangien, conditions 41a-c, exemple 22), p. 118 (exercice 8), p. 120 (inégalités, lagrangien), p. 121-122 (exemples 23-24), p. 123 (points critiques et minima locaux), p. 124 (KKT), p. 125 (contrainte active / inactive), p. 127-128 (cas mixte, KKT), p. 129 (bibliographie : Boyd et Vandenberghe, Kirk — citée dans les compléments). p. 6 : résolution de l'exemple 2 (pavé) en *Complément*.

## 3. Blocs *À vérifier*

Tranchés (source corrigée) :

| id | Question | Décision |
|---|---|---|
| `av-descente-valeur-absolue` | p. 112 : $\lVert o(\alpha_k)\rVert < \alpha_k\nabla J^T\delta x_k$ (membre de droite négatif) | valeur absolue |
| `av-lagrange-equivalence` | p. 117 : « minimum local si et seulement si » (41a-c) | (41a-b) nécessaires (point régulier), (41a-c) suffisantes (minimum strict) |
| `av-kkt-actif-gradient-f` | p. 125 : $\nabla_x f_{1:m}$ au lieu de $h_{1:m}$ | $h_{1:m}$ |
| `av-kkt-actif-mu-strict` | p. 125 : contrainte active ⇒ $\mu_j^* > 0$ | $\mu_j^* \geq 0$, en général $> 0$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

Levé (pas une erreur, contenu réintégré en *Complément*) :

| id | Question | Décision |
|---|---|---|
| `av-signe-multiplicateur-inegalite` | p. 123 : minimum si $\nabla J = \mu\nabla h_1$ avec $\mu < 0$, alors que KKT (p. 124) impose $\mu \geq 0$ | pas de contradiction : $\mu$ de la p. 123 est le coefficient de colinéarité, celui du lagrangien est son opposé ; expliqué dans un bloc *Complément* « Conventions de signe ». Identifiant réservé, jamais réutilisé. |

## 4. Corrections de forme (sans bloc)

- p. 124, 125, 128 : « *positive semi-defined* » → semi-définie positive (signalé dans le texte).
- p. 117 : « criticial » → critique ; p. 120 et 127 : « Let define » ; p. 123 : « boarder » → frontière ; p. 117 (41c) : écrit $\langle y | \nabla_x^2\mathcal{L}\,y \rangle$, repris tel quel avec $y \neq 0$ ajouté dans la décision `av-lagrange-equivalence`.

## 5. Choix par défaut

- Plan du support conservé (égalités, inégalités, mixte) ; théorèmes en environnements `thm`.
- Solutions de l'exemple 22, de l'exercice 8, des exemples 23-24 et de l'exemple 2 (pavé, avec vérification par l'inégalité arithmético-géométrique) rédigées par Claude en *Complément*.
- Compléments de cours ajoutés : qualification des contraintes, condition du second ordre sur les directions tangentes, suffisance des KKT dans le cas convexe, absence de condition de signe sur $\lambda$, méthode de résolution par cas.
- Figures : F1 exemples 21-22 (p. 111-115, vue 2D recalculée, points critiques et gradients ajoutés ; surface 3D de la p. 111 non reprise) ; F2 exemples 23-24 (p. 121-123, recalculés, minima et gradients ajoutés) ; F3 exercice 8 (tracé demandé par l'énoncé). Non reprises : figures des p. 113-114 (gradients sur le cercle, redondantes avec F1).

## 6. Sources externes

Aucune.

## 7. Vérification (étape 6)

- Toutes les diapositives p. 110-128 reprises.
- Recalculs : exemple 22 ($\lambda = \pm 1/2$, $(\mp 1, \mp 1)$, $J = \mp 2$) ; exercice 8 ($\lambda^* = 1$, $x^* = (-1/4 ; -7/8)$, $J^* = -9/8$, hessienne restreinte $4t^2$) ; exemple 23 ($h_1 = -1{,}5 < 0$) ; exemple 24 ($x^* = (-1/\sqrt{2} ; 1/\sqrt{2})$, $\mu^* = 3/\sqrt{2} - 1 = 1{,}121$, $J^* = 1{,}257$) ; pavé ($a = b = c = 1$, $\lambda = 1/2$, $V = 1$).
- Figures vérifiées à l'écran (sens des gradients : opposés au minimum).
- Script de contrôle : labels uniques, références résolues, blocs équilibrés. Rendu Quarto non testé.

## 8. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis flashcards générées, statut `flashcards`.
