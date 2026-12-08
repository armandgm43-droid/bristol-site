# AUTO2 — TP 3 : Mise en œuvre d'une chaîne d'assemblage FESTO — rapport d'analyse

> Document de travail (`.md`, non rendu). Page : `tp/tp03-festo-chaine-assemblage.qmd`. Figure : `figures/tp03-festo-grafcet-controle.tex` + `.svg`. Date : 5-6 décembre 2026. Pages = pages du PDF.

## 1. Sources utilisées

| id | Fichier (`sources/auto2/`) | Nature | Pages utilisées | Contenu |
|---|---|---|---|---|
| `poly` | `tp/tp-automatique-2.pdf` | officielle | 7-13 | objectif, matériel, banc FESTO (7 stations), stations de distribution et de contrôle (descriptions, tableaux 1.1 et 1.2), déroulement, lancement FST |
| `annexe-fst` | `tp/annexes-logiciel-fst.pdf` | officielle | 1-3 | codage d'un Grafcet en Ladder sous FST (activations/actions séparées, rebouclage, temporisation testée par son complément), test (Build, Download, RESET, START, online) |
| `annexe-grafcet` | `tp/annexes-grafcet-ladder.pdf` | officielle | 1-6 | rappels Grafcet/Ladder |
| `projet-fst` | `tp/fichiers/fichiers-fst-festo.zip` (`CONTROLE.zip`, `DISTRIBUTION.zip`) | officielle | — | listes d'affectation : T0 = `Timer1`, T1 = `T_Blink1`, T2 = `T_Blink2` déjà utilisées ; T8 `TCOLOR`, T9 `TEJECT`, T11 `TMESUR` libres ; I0.2 = « Safety light barrier » ; I0.6 = vérin d'éjection rentré ; étapes `Step1`… (contrôle), `Step01`… (distribution) ; bras de distribution à deux bobines |
| `seance-festo` | `travaux/tp-festo-station-controle/grafcet-festo-controle.pdf` (+ `.tex`, `ladder-*.tex`, `ladder.py`) | personnelle | 1-8 | Grafcet de la station de contrôle (étapes 1-9), 15 réseaux Ladder, points à vérifier, procédure de test |

Aucun compte rendu d'ancien élève ni corrigé officiel pour ce TP.

## 2. Plan de la page

Objectif, matériel, CR → banc FESTO → déroulement et lancement → programmer un Grafcet sous FST (règles de l'annexe + complément de méthode) → station de contrôle : description et E/S (`tbl-tp03-es-controle`), Grafcet préparé (*Notes*, `fig-tp03-grafcet-controle`), points à vérifier, traduction Ladder (15 réseaux), trame d'essais (colonnes « Observé » et « Valeur retenue » vides) → station de distribution : description et E/S (`tbl-tp03-es-distribution`), Grafcet proposé et traduction FST (*Complément*) → Points à savoir.

## 3. Blocs *À vérifier*

| id | Objet |
|---|---|
| `av-tp03-sens-i02` | Polarité de I0.2 : « zone de levage occupée » (poly) contre « Safety light barrier » (projet FST) ; si l'entrée vaut 1 zone libre, les conditions /I0.2 bloquent l'ascenseur. |

## 4. Choix appliqués par défaut

- Numéro du TP : 3 (programme de la série 2, poly p. 3), bien que l'en-tête du poly dise « Travail Pratique 1 » (numérotation interne à la série 2).
- Le poly annonce p. 3 « module de distribution ou d'assemblage » mais décrit p. 7-13 les stations de **distribution ou de contrôle** ; la page suit la description détaillée. Le matériel (p. 8) ne cite que la station de distribution ; la page écrit « la station du banc FESTO à programmer ».
- Station de contrôle : solution préparée pour la séance en *Notes de cours* (« Grafcet préparé pour la séance ») ; aucun résultat d'essai n'existe, la trame d'essais est donc vide. `seance: inconnue` (fichiers datés du 25 novembre 2026, date de séance non attestée).
- Station de distribution (non faite en séance) : Grafcet proposé en *Complément*, avec ses choix explicités (bras d'abord en position contrôle, vérin maintenu sorti jusqu'à la prise par la ventouse, contrôle de I0.1 avant de repousser, I0.7 testé avant chaque mouvement du bras vers le contrôle).
- Complément « bit de temporisation à 1 pendant le comptage » sous FST : explication de la règle de l'annexe (« tester le complément »), non donnée telle quelle par les sources.
- Figure : TikZ, trait plein noir ; légende avec l'origine (StartP3 : poly ; étapes 1-9 : préparation de séance).
- Les réseaux Ladder sont donnés en tableau (contacts / bobines) plutôt qu'en dessins, pour rester lisibles et faciles à maintenir.
- Pas de lien vers AUTO1 (aucun contenu Grafcet/Ladder) ; liens vers le TP 1 (outils, affectation unique des sorties).

## 5. Corrections sans effet sur le sens (§ 5.3)

- Poly p. 12 : « sortie O.07 » → « sortie O0.7 » (adresse sans ambiguïté d'après le tableau 1.2).
- Poly p. 3 : « BEL HEJ FREJ » (coquille du nom, non reprise dans la page).

## 6. Questions bloquantes

Aucune.
