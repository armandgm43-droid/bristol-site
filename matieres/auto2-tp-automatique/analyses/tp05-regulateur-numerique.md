# AUTO2 — TP 5 : introduction à la commande numérique (moteur Parvex) — rapport d'analyse

> 6 décembre 2026. Page : `tp/tp05-regulateur-numerique.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `poly2` | `tp/tp-automatique-2.pdf` | officielle | 21-25 | énoncé (numéroté « Travail pratique 3 », sections 3.1-3.4, dans le poly ; 5e manipulation du programme p. 3) |
| `script-parvex` | `tp/fichiers/tp-labview-moteur-parvex.zip` | officielle | — | `Implantation_commande_numerique.m` (squelette : G, Kz = 0) |

Aucun compte rendu (ni personnel, ni de 2023) : toutes les réponses sont en *Complément*, colonnes de mesure vides.

## 2. Plan

Objectif, matériel → Banc et modèles (k/p) → Régulateur continu (PI, ω_i = ω_u, K0, T(p), D1) → Discrétisation en Δ (K_Δ(z) pour 3 périodes et 2 disques, D1 prévus, condition) → Synthèse en W (G0(z), G0(w), ν_u, PI pseudo-continu, K_z(z), D1) + figure → Conclusion (retard T_e/2) → Points à savoir.

## 3. Points *À vérifier*

Aucun bloc.

## 4. Choix appliqués par défaut

- Régulateur « le plus simple » : PI (intégration nécessaire dans le régulateur pour D_u ; intégration pure exclue car marge nulle).
- Valeurs pour les deux disques ; remarque : K0 k identique, donc même réponse en boucle fermée.
- Prévisions de D1 par simulation de la boucle discrète exacte K(z)·G0(z) (valeurs aux instants d'échantillonnage) ; dans la conclusion, approximation demandée par le poly (retard T_e/2) et valeurs exactes de la boucle discrète en complément.
- Condition de la discrétisation directe reliée à la règle de choix de f_e d'AUTO1 (ch. 4).
- Figure `tp05-discretisation` (deux panneaux : Δ pour 3 périodes ; Δ contre W à 300 ms).

## 5. Remarques sur l'énoncé, non reprises sur la page (sans effet sur le fond)

- La description parle d'interagir avec « le banc d'essai thermique » (copie du TP 4) : non reproduit.
- Le N.B. renvoie à « la question 1 de la partie 2 » pour remplacer `Kz = 0;` : il s'agit de la partie 3.2 ; reformulé sans numéro.
- L'objectif cite la transformation de Tustin, qu'aucune question n'utilise : objectif repris tel quel.

## 6. Questions bloquantes

Aucune.
