# AUTO2 — TP 1 : Commande d'un ascenseur par automate programmable — rapport d'analyse

> Document de travail (`.md`, non rendu). Page : `tp/tp01-ascenseur-grafcet.qmd`. Figure : `figures/tp01-ascenseur-grafcet-arret-urgence.tex` + `.svg`. Date : 5-6 décembre 2026. Pages = pages du PDF.

## 1. Sources utilisées

| id | Fichier (`sources/auto2/`) | Nature | Pages utilisées | Contenu |
|---|---|---|---|---|
| `poly` | `tp/tp-automatique-1.pdf` | officielle | 7-11 | objectif, matériel, maquette (fig. 1.1), tableau 1.1 des E/S, cahier des charges, Grafcet de base (fig. 1.2), Ladder i32/i33 (fig. 1.3), arrêt d'urgence, afficheur BCD |
| `annexe-grafcet` | `tp/annexes-grafcet-ladder.pdf` | officielle | 1-6 | Grafcet (étapes, transitions, divergences/convergences, temporisations), Ladder |
| `annexe-automgen` | `tp/annexes-logiciel-automgen.pdf` | officielle | 1-4 | syntaxe Automgen (`xN`, `/`, `uX`, `s`/`r`), compilation « Go ! », visualisation dynamique |
| `cr-seance` | `travaux/cr-tp1-ascenseur-grafcet/CR_TP1_Ascenseur_Grafcet.pdf` (+ `.tex`) | personnelle | 1-17 | solution complète : mémorisation u101-u105, u150, u110/u120/u130, commande moteur, Grafcet d'arrêt d'urgence (étapes 11-12, 21-22), voyants, afficheur mémorisé, protocole d'essais, limites, Ladder complet |
| `cr-2023-tp1` | `corriges/2023-tp01-ascenseur-grafcet-cr.pdf` | externe | 1-8 | CR manuscrit d'un binôme 2023 (scan lu page par page, captures Automgen agrandies p. 5, 7, 8) |

`tp/fichiers/config-ascenseur.agn` non exploité (fichier de configuration Automgen, aucune information pédagogique supplémentaire attendue).

## 2. Plan de la page

Objectif, matériel, consignes de CR → banc et E/S (`tbl-tp01-es`) → cahier des charges → outils (Grafcet, Ladder, Automgen ; exécution cyclique en *Notes*) → Grafcet de base proposé → préparation : mémorisation, monter/descendre, s'arrêter, commande moteur → arrêt d'urgence (`fig-tp01-grafcet`) → signalisation (voyants, afficheur BCD) → manipulation et protocole d'essais (colonne « Observé » vide) → limites → Points à savoir.

## 3. Blocs *À vérifier*

| id | Objet |
|---|---|
| `av-tp01-u150-2023` | CR 2023 p. 3 : « u150 vaudra 1 si au moins un des étages est demandé » ; leur Ladder (p. 6) code au contraire « aucun étage demandé » (seule lecture cohérente). |

## 4. Choix appliqués par défaut

- Le poly n'a pas de questions numérotées : la « préparation » suit les trois questions du § 1.3.2 du poly, plus l'arrêt d'urgence et l'afficheur.
- La solution du compte rendu de séance est présentée en *Notes de cours* (« Solution du compte rendu »), les explications et pièges en *Complément*, le CR 2023 en *Notes externes* sous chaque question.
- Le protocole d'essais du compte rendu est repris avec la colonne « Observé » **vide** : dans le `.tex`, les résultats sont en commentaire (« à décommenter après vérification ») et le PDF n'en contient pas. Rien n'est donc présenté comme vérifié sur la maquette.
- `seance: 2026-09-23` : date du TP indiquée dans le `.tex` (`\dateTP`).
- Identifiant de source `cr-seance` (pas de prénom, même dans les identifiants).
- Figure : TikZ (style des figures `.tex` d'EANA3), tout en trait plein noir ; origine de chaque partie dans la légende (étapes 0-2 : poly ; étapes 11-12, 21-22 : notes de séance). Les actions o0/o1 sont entre crochets car écrites en Ladder.
- Écart signalé en *Complément* (pas en *À vérifier*, ce n'est pas une erreur de source) : dans la solution 2023, l'action de reprise n'est pas conditionnée par /i12, donc un second arrêt d'urgence pendant la reprise ne stoppe pas la cabine.
- Le complément « à vérifier en visualisation dynamique » (franchissement de u130 avant l'effacement) reste prudent : l'ordre d'évaluation Grafcet/Ladder dans le cycle d'Automgen n'est donné par aucune source.
- Pas de lien vers AUTO1 : aucun chapitre d'AUTO1 ne traite du Grafcet ni du Ladder.

## 5. Corrections sans effet sur le sens (§ 5.3)

- Poly p. 9 : « o2 à 06 » → « o2 à o6 » (tableau des E/S).
- Poly p. 9 : « devra rester allumer » → « reste allumé » (reformulé).

## 6. Questions bloquantes

Aucune.
