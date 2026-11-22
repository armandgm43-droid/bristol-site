# AUTO3 ch. 3 — Méthodes itératives d'optimisation : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (mandat du 19 novembre 2026).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `slides` | `sources/auto3/support/introduction-optimisation-malti.pdf` | officielle | p. 85-107 |
| `cours-3-4` | `sources/auto3/support/cours-3-4-ancienne-version.pdf` | officielle (version antérieure, diapositives en images) | p. 2-35 |
| `notes-2023-c34` | même fichier | externe (ancien élève, 2023) | p. 11, 15, 18 |

Les diapositives de `cours-3-4` sont des images (texte presque absent) : lues à l'écran en PNG (110 dpi).

## 2. Contenu repris

Support : p. 86-88 (zéros d'une fonction, exemples 17-20, Newton-Raphson, exercice 6), p. 90-97 (Newton en optimisation, critères d'arrêt, exercice 7, remarques 12-14, régularisation, Armijo et codes), p. 99-102 (gradient, lemme 1 et démonstration, choix du pas, code du gradient et recherche heuristique), p. 104-105 (Gauss-Newton), p. 107 (Levenberg, Levenberg-Marquardt).

Version antérieure (contenu absent du support 2026-2027) : p. 2 (principe des méthodes de descente), p. 4-6 (cas unidimensionnel, **section dorée** et algorithme), p. 7-10 (principe du gradient, critères d'arrêt, garde-fou « diviser le pas par 2 »), p. 13-14 (variante de Newton, trois cas de la hessienne), p. 17 (exercice d'une itération de Newton), p. 20-24 (Gauss-Newton en identification, avantages et inconvénients, Levenberg-Marquardt), p. 25-35 (exemple Matlab $y = au/(b + u)$ et travail demandé).

Notes externes : p. 11 (justification de la direction $-\nabla J$, remarques sur le pas, critères d'arrêt, initialisations multiples), p. 15 (démonstration de Newton et remarques), p. 18 (solution de l'exercice de Newton).

Non repris : p. 85, 89, 98, 103, 106 (plans) ; copie de l'aide `lsqnonlin` (p. 33) et de la fonction Matlab (p. 34), résumées  ; p. 36 (page vide).

## 3. Blocs *À vérifier* (tous tranchés, source corrigée)

| id | Question | Décision |
|---|---|---|
| `av-zeros-affine-b` | p. 86 : $f(x) = Ax + B$ puis $b$ | $f(x) = Ax + b$ |
| `av-zeros-dimension` | p. 86-87 : $f : \mathbb{R}^n \to \mathbb{R}$ avec $\nabla f^{-1}$ ; p. 90 : $J : \mathbb{R} \to \mathbb{R}$ | $f : \mathbb{R}^n \to \mathbb{R}^n$ (jacobienne) ; $J : \mathbb{R}^n \to \mathbb{R}$ |
| `av-newton-hessienne-concave` | `cours-3-4` p. 14 : « $\nabla^2 f > 0$ → critère concave » | $\nabla^2 f < 0$ (définie négative) |
| `av-armijo-code` | p. 97 : facteur $\alpha$ absent du code Armijo | $J(x) + b\alpha\nabla J^T\Delta x$ comme le pseudo-code p. 96 |
| `av-lemme-convergence-gradient` | p. 100 : « convergence toujours assurée » alors que la preuve montre la décroissance | énoncer la décroissance de $J$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme (sans bloc)

- p. 91 : $|\nabla(J(x_k))|$ → $\lVert\nabla J(x_k)\rVert$ (signalé dans le texte).
- `cours-3-4` p. 2 : « permettrons » → permettront ; p. 14 : « ver un maximum » → vers ; « algorithme d gradient » → de gradient ; p. 27 : « Trancer » → Tracer ; p. 32 : « optimisaton » → optimisation.
- p. 87 : la tangente est écrite avec $\nabla f(x_k)(x - x_k)$ (jacobienne, pas de transposée) : gardé tel quel, cohérent avec la décision `av-zeros-dimension`.

## 5. Choix par défaut

- Plan : principe des méthodes de descente et section dorée (version antérieure) placés en tête, puis l'ordre du support (Newton-Raphson, Newton, gradient, Gauss-Newton, Levenberg-Marquardt), puis l'exemple Matlab et l'exercice de Newton. Notation : $\alpha_k$ du support pour le pas du gradient, $\rho^{(k)}$ de la version antérieure pour la forme générale.
- Codes Matlab : décrits par leurs lignes clés ; pseudo-codes de régularisation, Armijo et section dorée recopiés (bloc `text`).
- Résultats numériques (itérés de Newton-Raphson, exercice 7, régularisation, Armijo, gradient, Gauss-Newton, Levenberg) calculés par Claude (numpy) et placés en *Complément*.
- Exemple Matlab de la version antérieure : éléments de solution de Claude (sensibilités, Gauss-Newton, singularité en $(0, 0)$, Levenberg, gradient, linéarisation $1/y$).
- Figures : F1 Newton-Raphson (p. 87, recalculée) ; F2 Newton sur l'exercice 7, deux panneaux (itérés recalculés) ; F3 section dorée (`cours-3-4` p. 5, redessinée) ; F4 iso-critères et itérés de l'exemple Matlab (données et niveaux de `cours-3-4` p. 26-28, itérés de Claude). Non reprises : figure de l'exemple 18 (p. 86 ; zéros donnés en texte), figure de l'exemple 20 (p. 88), surface 3D et iso-critères de `cours-3-4` p. 28 (remplacées par F4), schéma de l'algorithme de section dorée (p. 6).

## 6. Sources externes : erreurs non reprises

- [notes-2023-c34, p. 18] « il aurait fallu appliquer cette méthode encore 2 ou 3 itérations pour une convergence vers le minimum global » : la fonction $e^{x_1 + x_2 - 2} + (x_1 - x_2)^2$ n'a pas de minimum (infimum 0 non atteint) ; corrigé en *Complément*. Valeur $f(x^{(1)}) \approx 0{,}3$ → $0{,}368$.

## 7. Vérification (étape 6)

- Toutes les diapositives p. 86-107 reprises ; version antérieure p. 2-35 reprise ou résumée.
- Recalculs (numpy) : exemple 19 (6 itérations, $x^* = 1{,}6004$) ; exemple 20 (zéros $\pm 3{,}499$, $0$, $5{,}679$ selon l'initialisation) ; exercice 6 ($x_{k+1} - 3 = (x_k - 3)^2/(2x_k)$, suite $5$ ; $3{,}4$ ; $3{,}0235$…) ; exemple 18 (zéros $0{,}4471$ et $1{,}5074$) ; exercice 7 (Newton : $2{,}778$ / $-2{,}395$ / maximum $-0{,}253$ ; régularisation et Armijo depuis $-1$ : $-2{,}395$) ; gradient pas 0,1 (100 itérations, critère non atteint) et heuristique (15 itérations) ; section dorée ($(b/a)^2 - b/a - 1 = 0$) ; exercice Newton ($x^{(1)} = (0{,}5 ; 0{,}5)$, $x^{(2)} = (0 ; 0)$) ; exemple Matlab ($a^* = 0{,}362$, $b^* = 0{,}556$, $J^* = 0{,}00392$, $\mathcal{J}^T\mathcal{J}$ singulière en $(0, 0)$).
- Script de contrôle : labels uniques, références résolues, blocs équilibrés. Rendu Quarto non testé.

## 8. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis flashcards générées, statut `flashcards`.
