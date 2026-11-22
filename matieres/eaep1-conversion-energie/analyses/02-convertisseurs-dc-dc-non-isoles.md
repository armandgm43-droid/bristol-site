# EAEP1 ch. 2 — Convertisseurs DC/DC non isolés : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 18-42 |
| `td` | `sources/eaep1/td/poly-td-2022-2023-vinassa.pdf` | officielle | p. 2-14 (partiels 2017-2018 et 2018-2019, exercice 1) |
| `be` | `sources/eaep1/td/be-2024-vinassa.pdf` | officielle | p. 1-5 (cité pour l'ESR et la partie 2) |

Notes 2023 : la page « Chap 2 » est vide.

## 2. Contenu repris

Toutes les diapositives p. 19-42 : hypothèses, buck (continue, critique, discontinue, plan de sortie, ondulations), boost (idem, limitation par $R_L$), hacheur réversible (p. 30-35), buck-boost (p. 36-38), Ćuk, SEPIC, Zeta (p. 39-40), flyback (p. 41-42). TD : exercice 1 renvoyé aux annales corrigées (même contenu) ; Ćuk (partiel 2018-2019, [td, p. 4]) intégré en exercice avec solution *Complément* ; SEPIC renvoyé à `td/td01-sepic.qmd` (non modifié).

## 3. Blocs *À vérifier* (tranchés)

| id | Question | Décision |
|---|---|---|
| `av-boost-graphe-ondulation` | p. 29 : graphe de $\Delta I_L(\alpha)$ en parabole de max $U_eT/4L$ alors que $\Delta I = \alpha U_e/(LF)$ | formule retenue à $U_e$ fixée ; la parabole correspond à $U_s$ fixée, max $U_sT/4L$ |
| `av-buckboost-imin-discontinu` | p. 37 : $i_{L1} = \frac{U_e}{L}t + I_{min}$ en discontinu | $I_{min} = 0$ |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

Aucune faute d'orthographe touchant le texte repris. Le support écrit « rapport de transformation continu » en conduction discontinue (p. 22, 27, 37) : rendu par « rapport de conversion », même sens.

## 5. Choix par défaut

- Notations du cours ($U_e$, $U_s$, $F$, $T_r$) ; correspondances avec le poly de TD ($V_e$, $V_s$, $K$, $f$) dans la fiche matière.
- *Compléments* : démarche type, démonstrations de $L_c$ (buck, boost), expressions de $M$ en discontinu en fonction de $x = LFI_s/U_e$, facteur 8 de $\Delta U_s$, modèle du boost avec $R_L$ (maximum $\sqrt{R/R_L}/2$, concorde avec la figure p. 28), $|M|$ du Ćuk, du SEPIC et du flyback.
- Hacheur réversible (p. 30-33, schémas seulement) : résumé en texte.
- Figures : F1 `02-schemas-hacheurs` (schemdraw), F2 `02-buck-chronogrammes` (matplotlib, valeurs normalisées), F3 `02-plans-sortie` (recalcul des trois plans, formules du *Complément*).

## 6. Vérification

Recalculs : $M$ des trois hacheurs (égalité des aires), $L_c$ du buck et du boost, maximum 0,125 des courbes critiques (buck $\alpha = 0{,}5$, boost $M = 2$, buck-boost $|M| = 1$), continuité discontinu/continu à la limite critique, ondulations, Ćuk $M = -\alpha/(1-\alpha)$.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 29 cartes (`flashcards/02-convertisseurs-dc-dc-non-isoles.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
