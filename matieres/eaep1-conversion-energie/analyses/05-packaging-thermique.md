# EAEP1 ch. 5 — Packaging et thermique : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (2026-11-19).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours` | `sources/eaep1/support/cours-2026-vinassa.pdf` | officielle | p. 91-102 |
| `td` | `sources/eaep1/td/poly-td-2022-2023-vinassa.pdf` | officielle | p. 29-31 (exercice 5) |

## 2. Contenu repris

Boîtiers et modules (p. 92-96), limites thermiques (p. 97), pertes (p. 98), transport de la chaleur (p. 99), analogie et modèles (p. 100-102).

## 3. Blocs *À vérifier* (tranchés)

| id | Question | Décision |
|---|---|---|
| `av-rayonnement-unite` | p. 99 : « P = 0,15 W.cm² » | puissance surfacique 0,15 W·cm⁻² ($\sigma T^4$ à 400 K, $\varepsilon = 1$) |
| `av-analogie-capacite-dq-du` | p. 100 : « $C = dQ/dT$ » côté électrique | $C = \mathrm{d}Q/\mathrm{d}U$ |
| `av-analogie-capacite-plane` | p. 100 : « $C = \varepsilon\,e/S$ » | $C = \varepsilon S/e$ (comme p. 109) |

Décision commune : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

p. 97 : « brulure au touché » → « brûlure au toucher ».

## 5. Choix par défaut

- Tableau des températures limites transcrit intégralement.
- Réseaux p. 102 décrits ; noms Cauer/Foster en *Complément*.
- Exercice 5 : méthode en *Complément* ; seule la question 4 a un résultat numérique (7,3 K/W), les autres dépendent de résultats de l'exercice 4 non fournis.
- Figures : F1 `05-pertes-commutation` (commutation linéaire sur charge inductive, pic $U_{dc}I_0$, cohérente avec $E_{sw} = \frac12 U_{dc}I_0t_{sw}$), F2 `05-reseau-thermique` (schemdraw, capacités ajoutées en gris pointillé).

## 6. Vérification

$\sigma \cdot 400^4 = 1452$ W/m² = 0,145 W/cm² ; $\lambda S\Delta T/e = 400$ W (exemple p. 99) ; $T_C = 86{,}8$ °C.

## Validation et flashcards

Validé le 19 novembre 2026 sur délégation d'Armand (statut `valide`), puis flashcards générées : 16 cartes (`flashcards/05-packaging-thermique.yml`), contrôlées par `python3 scripts/flashcards.py --verifier` (aucune erreur). Statut final : `flashcards`.
