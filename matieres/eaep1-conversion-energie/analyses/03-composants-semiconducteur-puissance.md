# EAEP1 ch. 3 — Composants à semiconducteur de puissance : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 43-76 |
| `aide-datasheet` | `sources/eaep1/support/lire-datasheet-transistor-puissance.pdf` | officielle (scan, S. Azzopardi) | p. 1-19 |
| `td` | `sources/eaep1/td/poly-td-2022-2023-vinassa.pdf` | officielle | p. 21-28 (exercices 3 et 4) |
| `corrige-2023-ex3` | `sources/eaep1/corriges/2023-td-exercice-03-commande-transistor-puissance.pdf` | externe | p. 1-3 |

Non utilisées : fiches BYV29 et IRFZ34N de `support/datasheets/` (les extraits utiles sont reproduits dans le poly de TD).

## 2. Contenu repris

Fabrication et structure (p. 44, 51), physique (p. 45-50), familles (p. 52-53), diode PiN (p. 54-57), Schottky (p. 58-60), MOSFET (p. 61-76). Diapositives purement illustratives (photos, coupes de structures p. 62-63, abaques p. 55) résumées en une phrase. Corrigé 2023 de l'exercice 3 : *Notes externes* (push-pull, rôle de $R_G$, inductances de câblage, effet Miller).

## 3. Blocs *À vérifier*

Aucun. Formules illisibles dans l'extraction (p. 45 : $n_i(T)$ ; p. 47 : densités de courant ; p. 48 : $V_{bi}$) : non transcrites, formes usuelles données en *Complément* et signalées comme telles.

## 4. Corrections de forme

Citations des notes 2023 : accents et orthographe rétablis sans bloc (« Étage », « ennemi », « rapidité ») ; p. 44 : « lingot silicum » → « lingot de silicium ».

## 5. Choix par défaut

- Solutions des questions 2 à 6 de l'exercice 3 et de l'exercice 4 : *Complément*, lectures de courbes approchées ($Q_G \approx 17$ nC à 7,5 V, $I_G \approx 43$ mA, $R_G \approx 380\ \Omega$ avec la convention $V_{CC} - V_{GS(TH)}$ ; autre convention signalée).
- Décalage de numérotation des TD (poly 2020-2021 contre liste du cours) signalé dans le chapitre.
- Figures : F1 `03-recouvrement-diode`, F2 `03-commutation-mosfet` (matplotlib, allures idéalisées reconstruites ; formes simplifiées signalées en légende).

## 6. Vérification

$f_{max} \approx 1/127$ ns = 7,9 MHz ; $P_G = fV_{CC}Q_G$ = 34 mW à 100 kHz ; $v = L\,\mathrm{d}i/\mathrm{d}t$ = 10 V (exemple du corrigé) ; $I_{C\,max} = 15/10 = 1{,}5$ A.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 24 cartes (`flashcards/03-composants-semiconducteur-puissance.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
