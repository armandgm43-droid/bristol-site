# AUTO2 — TP 4 : commande PIDF d'une enceinte thermique à retard — rapport d'analyse

> 6 décembre 2026. Page : `tp/tp04-pidf-enceinte-thermique.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `poly2` | `tp/tp-automatique-2.pdf` | officielle | 15-20 | énoncé (numéroté « Travail pratique 2 », sections 2.1-2.3, dans le poly ; 4e manipulation du programme p. 3) |
| `script-thermique` | `tp/fichiers/tp-labview-thermique-retard.zip` | officielle | — | `Simulation_enceinte_thermique.m` (paramètres des bancs, formules de a et K0, tracés) et `Implantation_enceinte_thermique.m` |
| `cr-2023-tp4` | `corriges/2023-tp04-pid-systeme-retard-cr.pdf` | externe | 1-5 (scan) | expressions de |G| et Arg G, modules au banc 1 ; étude théorique d'une version antérieure de l'énoncé ; synthèse vierge |

Pas de compte rendu personnel : aucun bloc *Notes de cours*, aucune mesure de séance.

## 2. Plan

Objectif, matériel → Procédé et modèle (tableau 2.1) → Préparation fréquentielle (expressions, tableau des 3 pulsations pour les 2 bancs, comportement de la phase) → Synthèse K1/K2 → Comparaison en simulation (D1, ζ, MG, Mm, Q, règle) + figure → Essai du régulateur lent (causes des écarts) → Notes externes de 2023 → Points à savoir.

## 3. Points *À vérifier* (1 bloc)

- `av-tp04-delta-u0` : CR de 2023, Δu0 = K_bf (r0 − t_amb0/10)/(1 + G_bf K_bf) ; doit être K_hf (r0 − t_amb0/10), nul pour un PIDF filtré.

## 4. Choix appliqués par défaut

- Valeurs données pour les deux bancs ; figure pour le banc 1 seulement.
- Paramètres de synthèse calculés avec les formules exactes du script fourni (I et F à ω_u/5 et 5ω_u, modules compensés).
- K2 : φm négatif → a < 1 (retard de phase) ; on garde le résultat du script et on l'explique (alternative : supprimer la cellule D), conformément à AUTO1 (« si φ'm ≤ 0, pas d'action D »).
- Marges, pic de résonance et dépassements obtenus par simulation (retard exact, sans saturation) ; ζ déduit de D1 et de Q par les formules du second ordre.
- Règle du dilemme rapidité/stabilité (question 8) proposée en *Complément* : ω_u ≈ 0,3/r et vérification de M_m ≥ 0,5 ou d'un pic faible. Marge de module définie dans la page (absente d'AUTO1).
- Cause principale des écarts (question de l'essai) : hypothèse de la saturation de la commande (0-7 V, chauffage seul), chiffrée par simulation (≈ 9,8 V demandés pendant le retard au banc 1), plus les erreurs de modèle.
- Le CR de 2023, sur une version antérieure de l'énoncé, n'est repris que brièvement (Notes externes).

## 5. Corrections sans effet sur le sens

- Titre du tableau 2.1 du poly « Paramètres du modèle dynamique de chacun des paramètres » rendu par « Paramètres optimisés du modèle de chaque banc ».

## 6. Questions bloquantes

Aucune.
