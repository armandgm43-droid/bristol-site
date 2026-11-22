# EAEP1 ch. 1 — Enjeux de l'électronique de puissance : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 2-17 |
| `notes-2023` | `sources/eaep1/notes/2023-notes-cours.pdf` | externe | p. 1 (la p. 2, « Chap 2 », est vide) |

## 2. Contenu repris

p. 2 (organisation), p. 4 (définitions, gamme de puissance, familles), p. 5-10 (applications : renouvelables, transports, grand public, lampe fluo-compacte, LED, chargeur flyback), p. 11-12 (linéaire contre découpage, intérêts et limites), p. 13 (interrupteur parfait, caractéristiques idéalisées des composants), p. 14 (association des sources, directs/indirects), p. 15-17 (classification et historique, graphiques seuls). Notes 2023 : définitions et ordres de grandeur oraux, en *Notes externes*.

## 3. Blocs *À vérifier*

Aucun. Lecture douteuse signalée dans le texte (et non en bloc) : « 5-7 MW » ou « 5,7 MW » pour l'éolienne dans les notes 2023 (sans incidence).

## 4. Corrections de forme

p. 16-17 : titre « PROGRETS » (bandeau) → « progrès » (non repris dans le texte). p. 14 : « Associations autorisés » → « autorisées ».

## 5. Choix par défaut

- Tableau des caractéristiques idéalisées (p. 13) transcrit en texte ; *Complément* explicatif.
- Noms des familles de CS (hacheur, onduleur, redresseur, gradateur), valeur 325 V = 230√2, différence de puissance linéaire/découpage (200 W contre 100 W, nécessité d'un filtre) : *Compléments*.
- p. 15-17 : seules les étiquettes lisibles sont reprises ; ordre puissance/fréquence en *Complément*.
- Figure F1 `01-lineaire-decoupage` (matplotlib) : chronogrammes du découpage recalculés.

## 6. Vérification

Recalcul des puissances de l'exemple p. 11 (200 W, 100 W, 50 % ; 400 W crête, 200 W moyens). Liens inter-chapitres contrôlés par script (ancres existantes).

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 17 cartes (`flashcards/01-enjeux-electronique-puissance.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
