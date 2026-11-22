# EAEP1 ch. 6 — Composants de puissance passifs : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 103-131 |
| `td` | `sources/eaep1/td/poly-td-2022-2023-vinassa.pdf` | officielle | p. 15-20 (exercice 2) |
| `be` | `sources/eaep1/td/be-2024-vinassa.pdf` | officielle | p. 2-4 (tableau ESR/ESL) |

## 2. Contenu repris

Toutes les diapositives p. 104-131 ; les courbes de mesure (p. 106-107, 110, 112-118) sont résumées par leur conclusion ; carte des domaines (p. 119) et formes de noyaux (p. 126) citées.

## 3. Blocs *À vérifier* (tranchés)

| id | Question | Décision |
|---|---|---|
| `av-produit-aires-induction` | p. 127 : « inductance maximale limitée par les pertes fer ou la saturation » (flèche vers $B_{max}$) | « induction maximale » |
| `av-al-definition` | p. 128 : « $A_L = n^2/L$ (… inverse de $\mu$) : $n^2 = L A_L$ » | $A_L = L/n^2 = 1/\mathcal{R}$, $n = \sqrt{L/A_L}$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

p. 106-107 : « un résistance » → « une résistance » ; p. 114 : « indépendent » → « indépendants » ; p. 120 : « réluctance élevé » → « élevée ».

## 5. Choix par défaut

- Unités des formules de Nagaoka non précisées par le support : *Complément* prudent (cm → µH, type Wheeler).
- Exercice 2 : solution *Complément* ; longueur moyenne de spire (≈ 150 mm) et lecture de l'annexe 5 (≈ 10 kW/m³) estimées et signalées.
- Figure F1 `06-impedance-condensateurs` : modèle ESR-ESL-C recalculé avec le tableau du BE ; les $F_0$ retrouvent 153, 58 et 3650 kHz.

## 6. Vérification

$F_0$ des trois condensateurs du BE ; $E_{max}$ du condensateur ($U_{max} = E_d e$) ; exercice 2 : $LI^2 = 0{,}2$ J, $n = 18{,}5$ (19), $e \approx 2{,}9$ mm pour E65 (E42 : 56 spires, 8,8 mm ; E20 : 320 spires), $\delta = 0{,}22$ mm, $R_{AC}/R_{DC} = 4{,}5$, $P_{cu} \approx 9{,}5$ W.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 18 cartes (`flashcards/06-composants-passifs-puissance.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
