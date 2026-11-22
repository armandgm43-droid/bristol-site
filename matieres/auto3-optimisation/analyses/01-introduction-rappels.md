# AUTO3 ch. 1 — Introduction et rappels mathématiques : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (mandat du 19 novembre 2026).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `slides` | `sources/auto3/support/introduction-optimisation-malti.pdf` | officielle | p. 1-56 |
| `cours-1-2` | `sources/auto3/support/cours-1-2-ancienne-version.pdf` | officielle (version antérieure) | p. 1-10 (diapositives imprimées) |
| `notes-2023-c12` | même fichier | externe (ancien élève, 2023) | p. 7, 9, 11-14 (pages manuscrites) |

**Nature du fichier `cours-1-2-ancienne-version.pdf`.** Ce n'est pas un simple support : c'est un PDF produit sur iPad (novembre 2023) par un ancien élève, qui alterne des pages de diapositives imprimées 4 par page (version française antérieure du cours, source officielle) et des **pages manuscrites** (solutions d'exercices, schémas). Choix par défaut : deux identifiants pour le même fichier, `cours-1-2` (officielle, pages imprimées) et `notes-2023-c12` (externe, pages manuscrites), avec les numéros de pages du PDF. Même traitement pour `cours-3-4` (`notes-2023-c34`). La fiche matière indiquait seulement « officielle » : corrigée.

## 2. Contenu repris

Support : p. 3-4 (définition, applications), p. 5-18 (exemples 1 à 5 : moindres carrés, pavé, réseau de neurones, identification, rentrée atmosphérique), p. 22-37 (domaine, continuité, Lipschitz, courbes de niveau, normes, différentielle et exemple 7, jacobienne, gradient, $C^k$, dérivée directionnelle, théorème 1, hessienne, existence d'un minimum global), p. 39-44 (vocabulaire, exemples 8 à 10), p. 46-56 (convexité : ensembles, fonctions, conditions d'ordre 1 et 2, forte convexité, mineurs, matrices définies positives, Sylvester, semi-définies ; exercices 1 à 5).

Version antérieure : p. 5 (vocabulaire $\inf_{x\in K}$, $\sup \iff \inf -f$, min local/global, démarche existence/caractérisation/méthode numérique), p. 8 (symétrie de la hessienne, Schwarz), p. 10 (énoncé de l'exercice sur la quadratique, formulation française de la condition de stricte convexité).

Notes externes : p. 7 (exercices 1-2), p. 9 (schéma convexe / non convexe), p. 11 (exercice 4), p. 12-14 (exercice 5, partiel).

Non repris : p. 1-2, 20-21, 38, 45 (titres et plans) ; p. 19 (organisation du cours : 9 séances de 1 h 20, examen écrit, une feuille A4 manuscrite et une calculatrice autorisées, présence obligatoire ; la date d'examen imprimée est « December 18th, 2025 », non mise à jour pour 2026-2027 : information signalée dans la fiche matière, pas dans le cours) ; p. 7 (photo d'un neurone biologique) ; p. 46 (portrait de Rockafellar, citation reprise).

## 3. Blocs *À vérifier* (tous tranchés, source corrigée)

| id | Question | Décision |
|---|---|---|
| `av-domaine-indice` | p. 39 : intersection des $\operatorname{dom} h_j$ à partir de $j = 0$, sans $\operatorname{dom} J$ | $j = 1$ et ajout de $\operatorname{dom} J$ |
| `av-convexite-stricte-renvoi` | p. 48 : stricte convexité « dans l'équation (13) » | équation (12) |
| `av-forte-convexite-hessienne` | p. 51 : $\nabla^2 f \succeq mI$ alors que la constante est $\alpha$ | $\nabla^2 f \succeq \alpha I$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme (sans bloc)

- p. 22 : « convergences » → « converge » ; p. 52-54 : « principle minor » → mineur principal ; p. 54 : « patters » → schémas ; p. 25 : « Cauchy-Schwartz » → Cauchy-Schwarz ; p. 31 : « partial derivates » → dérivées partielles ; p. 31 : « linear function of $z$ » pour l'approximation au premier ordre (affine) : écrit « approximation au premier ordre » sans qualificatif.
- Notes externes p. 12 : $\nabla f = (3x^3 - 5y, \dots)$ : erreur de calcul (première composante $4x^3 - 5y$), **signalée en *Complément*** (touche au sens, mais source externe : pas de bloc *À vérifier*, comme pour EARF1).

## 5. Choix par défaut

- Plan : celui de l'inventaire (chapitre 1 = motivation + rappels mathématiques), découpé en Exemples / Fonctions / Vocabulaire / Convexité / Exercices.
- Exemples du support en environnements `exm` ; la date d'examen et l'organisation (p. 19) ne sont pas reprises dans le cours.
- Le gradient est noté vecteur colonne, $\nabla f^T v$ pour les produits (convention du support p. 31).
- Logarithme : `log` du support (naturel, cohérent avec $x\log x$ minimum en $1/e$) ; les notes écrivent `ln`.
- Exercices 1-5 du support : section « Exercices du cours » en fin de chapitre (pas de pages `td/` : aucune feuille de TD dans les sources) ; solutions des notes externes quand elles existent, compléments et corrections de Claude sinon.
- Figures (matplotlib) : F1 courbes de niveau et gradients de $x_1^2 + x_2^2$ (p. 34, vue de dessus seulement, sans la surface 3D) ; F2 exemples 8-9 avec des fonctions choisies (le support ne donne pas les formules) ; F3 ensemble convexe / non convexe (notes externes p. 9, forme non convexe simplifiée en « C ») ; F4 condition de convexité du premier ordre (p. 49, $f$ choisie). Non reprises : surfaces convexe / non convexe (p. 48), surface et courbes de niveau de l'exemple 6 (p. 24, formule non donnée), activations (p. 9), schémas de neurones (p. 8-13), réponses d'identification (p. 16-17).
- Compléments : épigraphe, justification du théorème 1, symétrie de la hessienne, exemple 10 ($x\log x$), contre-exemples ($x^4$, matrice semi-définie), solutions des exercices 3, 4, 5.

## 6. Sources externes : erreurs non reprises

- [notes-2023-c12, p. 12] gradient de $x^4 - 5xy + y^2$ : $3x^3$ au lieu de $4x^3$ (signalé en *Complément*).
- [notes-2023-c12, p. 12] « dans l'intervalle $I = ]-\infty, -\sqrt{25/24}[ \cup ]\sqrt{25/24}, +\infty[$ la fonction est convexe » : une union de deux demi-plans n'est pas convexe ; précisé en *Complément* (convexe sur chaque demi-plan séparément).
- [notes-2023-c12, p. 14] étude de $h$ arrêtée au premier mineur ; conclusion complétée (ni convexe ni concave).

## 7. Vérification (étape 6)

- Toutes les diapositives p. 3-56 reprises, sauf celles listées au § 2.
- Recalculs (sympy) : gradient et hessienne de $5xz\log(1 + 7y)$ ; hessiennes et déterminants de $f$, $g$, $h$ (exercice 5) ; $\det \nabla^2 h = 4x^2y^2(x^2y^2 - 3)/(1 + x^2y^2)^3$ ; exemple 7 (majoration $3\lVert\Delta x\rVert$) ; exemple 10 ($-1/e$ en $1/e$).
- Cohérence : notation $\langle x | y \rangle$ et $x^Ty$ ; labels uniques dans la matière (script de contrôle : aucun doublon, aucune référence manquante, aucun lien cassé, blocs `:::` équilibrés).
- Quarto n'est pas installé sur le PC : rendu non testé ; syntaxe MathJax relue (`\operatorname`, `\lVert`, `\xrightarrow`, `\mathbb{S}`).

## 8. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis flashcards générées (`flashcards/01-introduction-rappels.yml`), statut `flashcards`.
