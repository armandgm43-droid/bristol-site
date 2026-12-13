# PROJ1 — Sujet F, magnétomètre portatif : rapport d'analyse

> Page : `sujets/sujet-f-magnetometre.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_magnetometre_portatif_v3.pdf` (1 p.) ; dossier `F-magnetometre_portatif/ressources/` : datasheets DRV5053 (p. 1, 5), DRV5056 (p. 1, 4), A1324/25/26 (p. 1, 3), Si721x (p. 1), présentation TI sur les capteurs Hall linéaires (9 p.), gaussmètres rimstar (3 p.) et Fads to Obsessions (3 p.), LF398 (p. 1), MT-090 (p. 1-2), NE555, TLC555, TLC556 (p. 1) ; « A New Perspective on Magnetic Field Sensing » et « Introduction to Hall effect position sensing » survolés.
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-f-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-f-chaine`) : figure `fig-sujet-f-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-f-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

Aucun bloc. Incohérence interne de la page rimstar (« ~3 mV/G » et « 1V is 1300 gauss », soit 0,77 mV/G) : chiffres non repris dans la page.

## Choix appliqués par défaut

- Interprétation du découpage : créneaux qui commandent l'alimentation du capteur → alimentation intermittente pour tenir le budget de 5 mA ; bloc « mémorisation » ajouté en pointillés gris (justifié par la présence du LF398 et de MT-090 dans les ressources).
- Mise en garde : LF398 alimenté en ±5 V minimum, incompatible avec une pile 9 V seule (fait de la datasheet).
- Bargraph par échelle de comparateurs (lien vers le CAN Flash d'EANA2) : proposition de Claude ; aucun pilote de bargraph intégré dans les ressources.
- Interprétation de l'option « mesure ratiométrique (externe) » en *Complément*, à confirmer en séance.

## Questions

Aucune question bloquante. À préciser en séance : sens exact de « mesure ratiométrique (externe) » et capteur fourni.

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-f-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
