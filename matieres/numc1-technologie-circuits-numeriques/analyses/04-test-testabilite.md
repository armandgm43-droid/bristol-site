# NUMC1 ch. 4 — Test et testabilité des circuits intégrés numériques : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `test` | `sources/numc1/support/test-ci-numeriques-2024.pdf` | officielle | p. 1-13 (tout ; page de titre « EN202 ») |
| `td-test` | `sources/numc1/td/tcin-test-testabilite.pdf` | officielle | p. 1-3 (TD « Testabilité », en-tête « TD4 ») |
| `corrige-2023-test` | `sources/numc1/corriges/2023-td05-testabilite.pdf` | externe | p. 1-3 (corrigé manuscrit, promotion 2023) |

## 2. Contenu repris

Tout le support : place du test dans le flot (p. 2), vérification vs test (p. 3), défauts/erreurs/fautes (p. 3), testabilité et fautes de collage (p. 4), contrat du test, rêve et réalité (p. 5), coût, règle de dix, méthodes (p. 6-7), ATE, couverture (p. 8), DFT : bon sens, *scan*, JTAG, BIST (p. 9-11), économie : $Y(T)$, exemple, $DL$, 5 points (p. 12-13). Le tableau coût/bénéfice du *scan* (p. 10, illisible à la résolution du polycopié) n'est pas transcrit.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-td-test-faute-e` | le corrigé externe conclut à 3 vecteurs, sans traiter le collage à 0 de $e$ | 4 vecteurs : (0,0,0), (0,0,1), (0,1,0), (1,0,1) |

## 4. Corrections de forme (sans bloc)

- p. 6 : « exécution des tests su r les puces » → « sur ».
- TD p. 1 : « l'évluaiton » → « l'évaluation » ; p. 2 : « calculer pour sur chaque signal » → « calculer pour chaque signal » ; « C0 » (observabilité) → « CO ».

## 5. Choix par défaut

- Recalculs de l'exemple économique (p. 12) : $2{,}6^{-0{,}5} = 0{,}620$ ; $2{,}76^{-0{,}5} = 0{,}602$ ; 40,3 et 45,8 centimes : conformes au support.
- Figure F1 `04-rendement-couverture` (matplotlib) : $Y(T)$ et $DL(T)$ tracés avec les paramètres de l'exemple (*Complément*, reconstruite à partir des formules) ; vérifiée : $DL(0{,}99) \approx 3\,100$ ppm, $DL(0{,}9) \approx 31\,000$ ppm.
- TD, question 1 : table complète et vecteurs minimaux rédigés par Claude ; corrigé externe résumé en *Notes externes*.
- TD, question 2 (SCOAP) : **lecture du schéma** par hypothèse (NON-OU à 3 entrées $a$, $b$, $f$ ; $d = b\cdot f$ ; $e = n + d$), confirmée par la concordance avec les valeurs lisibles du corrigé externe ; règles à 2 entrées étendues à 3.
- Pas de figure du circuit du TD (description textuelle des portes).

## 6. Vérification

- Table de vérité avec fautes recalculée ligne par ligne ; contrôlabilités et observabilités recalculées.
- Catégories : support en texte normal, corrigé de l'ancien élève en `.notes-externes`, solutions en `.complement`.

## 7. Validation

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` (22 cartes).
