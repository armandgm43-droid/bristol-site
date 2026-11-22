# NUMC1 ch. 3 — Conception de circuits intégrés numériques : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `conception` | `sources/numc1/support/conception-circuits-integres-2024.pdf` | officielle | p. 1-35 (tout) |

Non utilisée : `support/conception-circuits-integres-ancienne-version.pdf` (version antérieure, même plan ; aucune différence de fond relevée au survol). Aucune note de cours.

## 2. Contenu repris

Définitions (CI, technologie, conception, ASIC, *layout*, p. 2-4), catégories d'ASIC (p. 5-6), flots de conception (p. 7-10), choix du mode de conception (p. 11, pictogrammes transcrits), feuille de route et industrie (p. 12-17, surtout des images : résumées en une phrase), RTL (p. 18), More Moore (p. 19-21, renvoi au chapitre 1), FPGA : définition, interconnexions, antifusibles/EEPROM/RAM, industrie (p. 22-27), flot de conception FPGA (p. 28-35).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-rtl-sigle` | « RTL (*Register Transfer Logic*) » (p. 18) | RTL = *Register Transfer Level* |

## 4. Corrections de forme (sans bloc)

- p. 2 : parenthèse ouverte non fermée après « isolants » : phrase restructurée.
- p. 27 : « 35 millliards » → « 35 milliards ».

## 5. Choix par défaut

- Tableau des catégories construit à partir des deux schémas (p. 5-6) ; tableau du flot par catégorie à partir des p. 8-10.
- **Pictogrammes de la p. 11** transcrits en ++ / + / ○ / − d'après leur couleur et leur expression (vert souriant, bleu souriant, jaune neutre, rouge mécontent) ; lecture signalée sous le tableau.
- Figure F1 `03-flot-conception-fpga` (SVG à la main) : **corrigée** dans cette session : les contraintes sont saisies avec la description VHDL (*design entry*, p. 35), et non injectées à l'implémentation comme dans la version de l'agent précédent.
- Section « Exercices du TD » absente : aucun TD propre à ce support (les TD 3 et 4, sur le flot FPGA, sont au chapitre 5).
- Label `sec-asic-categories` conservé : il est déjà la cible d'un lien du chapitre 1.

## 6. Vérification

- Chaque diapositive reprise ; les chiffres (20 masques, 5/3/15, 60-70 %, 10 nm, quelques mA) contrôlés sur le texte extrait.
- Liens entre chapitres : `01-…#sec-contexte-integration`, `01-…#sec-evolution-technologies`, `02-…#def-grille-flottante`, `02-…#def-sram-6t`, `05-…#sec-modes-configuration`, `05-…#sec-exercices-td-fpga` : tous définis.

## 7. Validation

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` (15 cartes).
