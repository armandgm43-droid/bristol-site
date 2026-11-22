# EAEP1 ch. 7 — Conversion DC/AC : onduleurs : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 133-142 |
| `aide-fourier` | `sources/eaep1/support/aide-decomposition-serie-fourier.pdf` | officielle (scan) | p. 1-2 |
| `td` | `sources/eaep1/td/poly-td-2022-2023-vinassa.pdf` | officielle | p. 32-34 (onduleur A320, rattaché au TD 5) |

## 2. Contenu repris

p. 134 (définition, structures, applications), p. 135 (commandes bipolaire et unipolaire), p. 136 (MLI calculée, spectres), p. 137-139 (micro-onduleur 250 W, résumé), p. 140-141 (triphasé 180° et 120°), p. 142 (bibliographie, non reprise dans le chapitre). Aide Fourier : intégralement (formules et tableau des symétries).

## 3. Blocs *À vérifier*

Aucun.

## 4. Corrections de forme

[td, p. 32] : « quelque soit » → « quel que soit », « Que ce passe-t-il » → « Que se passe-t-il » (non reprises textuellement).

## 5. Choix par défaut

- Exercice A320 (25 questions) : solution complète en *Complément*, vérifiée numériquement. Erreur de calcul détectée et corrigée en cours de vérification (dénominateur $1 + e^{-3}$ et non $1 - e^{-3}$ pour $I_{Max}$) : la simulation de la figure F1 confirme $I_{Max} = 10{,}3$ A.
- Fondamental et harmoniques de la pleine onde et de la commande 180° : *Compléments*.
- Figures : F1 `07-onduleur-commandes` (simulation exacte pas à pas, valeurs du TD), F2 `07-spectres-mli` (série de Fourier, en % du fondamental), F3 `07-triphase-180`.

## 6. Vérification

Décalée 60° : $V_1 = 0{,}780\,U$, $U = 147{,}5$ V pour 115 V, $V = 120{,}4$ V, $d_g = 31\ \%$ ; $I_{Max} = 10{,}30$ A, $I_{min} = 3{,}79$ A, $t_1 = 0{,}527$ ms ; MLI : $V = 120{,}4$ V, $V_1 = 108{,}2$ V, $d_g = 49\ \%$, rangs 3-11 < 1,5 % ; filtre : $|T_1| = 1{,}06$, $|T_{13}| = 0{,}099$, $d_g$ filtré 3,4 %.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 19 cartes (`flashcards/07-onduleurs.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
