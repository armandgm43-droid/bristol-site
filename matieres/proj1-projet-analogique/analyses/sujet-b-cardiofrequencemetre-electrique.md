# PROJ1 — Sujet B, cardiofréquencemètre électrique : rapport d'analyse

> Page : `sujets/sujet-b-cardiofrequencemetre-electrique.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_cardiofrequencemetre_electrique_v3.pdf` (1 p.) ; `informations-generales-2026.pdf` (p. 2 et 8) ; dossier `B-cardiofrequencemetre_electrique/ressources/` : polycopié `notes2.pdf` « ECG Instrumentation » (10 p., lu en entier), ECE 480 (10 p.), TI SBAA160A (p. 1-3), SLAA280B (p. 1-5), SLAU516 (p. 1-10 et 16-17), SBAA188 (p. 1-6), SLYT235 (p. 1), premières pages des datasheets INA321, INA826, AD8420, OPA2378.
- `notes2.pdf` est un document de cours externe fourni par l'enseignant dans les ressources : traité comme support officiel.
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-b-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-b-chaine`) : figure `fig-sujet-b-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-b-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

Aucun bloc. Écart interne à `notes2.pdf` (p. 8) : le texte donne un passe-bande « 10 to 40 Hz », la figure 16 « 10 − 50 Hz BPF » ; cité tel quel dans la page, sans correction (pas d'erreur de sens pour la méthode).

## Choix appliqués par défaut

- Section « Protection et sécurité du patient » : règles (pile seule, masse de l'oscilloscope reliée à la terre, résistances de protection dans chaque fil) en *Complément* ; seuls les 100 kΩ et le pilote de jambe droite viennent des sources.
- SBAA160A p. 2 indique un bruit d'entrée « less than 30 mVRMS » (vraisemblablement µV) : non repris dans la page.
- Fréquencemètre moyen : expression $\bar v = A \tau_i f$ ajoutée en *Complément*.

## Questions

Aucune question bloquante. À confirmer en séance : jeu d'électrodes fourni (nombre d'électrodes, présence d'une électrode RL).

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-b-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
