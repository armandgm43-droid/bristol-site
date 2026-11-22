# EAEP1 ch. 4 — Commande des convertisseurs DC/DC : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 77-89 |

Aucun TD dédié (la liste du cours n'en prévoit pas) ; aucune note.

## 2. Contenu repris

Niveaux de commande (p. 78), *drivers* low side, bootstrap, pompe de charge, IR2110/IR2113 (p. 79-82), MLI (p. 83), circuits PWM, UC3823, comparaison des modes (p. 84-87), boucle fermée (p. 88), correcteurs (p. 89).

## 3. Blocs *À vérifier* (tranchés)

| id | Question | Décision |
|---|---|---|
| `av-buck-transfert-s2` | p. 88 : « $s_2$ » au dénominateur du filtre de sortie | $s^2$ (comme la formule de $G(s)H(s)$ de la même page) |

Décision : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

p. 80 : « boostrap » → « bootstrap » ; p. 88 : « SYSTÈME EN BOUCLE FERMÉ » → « fermée » ; p. 78 : « isoléé(s) » → « isolée(s) ».

## 5. Choix par défaut

- Tableau mode courant / mode tension (p. 87) transcrit tel quel.
- Correcteur 3 avec $R_2 \to \infty$ appelé « PI » par le support : repris comme tel ; *Complément* précisant qu'un vrai PI demande $R_2$-$C_2$ en série (pas une erreur de sens, donc pas de bloc).
- Figures : F1 `04-mli-intersective`, F2 `04-correcteurs-bode` (valeurs de composants choisies par Claude, indiquées sur la figure).

## 6. Vérification

Fonctions de transfert des trois correcteurs recalculées (montage inverseur) et tracées ; plateau $20\log(R_2/R_1)$, pente, phases (−90° → +90°, 0 → +90°, 0 → −90°) conformes au support.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 16 cartes (`flashcards/04-commande-convertisseurs-dc-dc.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
