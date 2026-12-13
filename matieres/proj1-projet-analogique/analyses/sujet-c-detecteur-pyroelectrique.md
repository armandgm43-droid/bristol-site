# PROJ1 — Sujet C, détecteur pyroélectrique : rapport d'analyse

> Page : `sujets/sujet-c-detecteur-pyroelectrique.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_detecteur_pyroelectrique_v3.pdf` (1 p.) ; dossier `C-capteur_mouvement_pyroelectrique/ressources/` : TI SNAA301A (14 p., lu en entier), SBOA286 (5 p.), note Murata (12 p.), TIDA-010027 et TIDA-00759 (première page), fiches RE200B (Glolab p. 3 ; fiche 2 p., valeurs vérifiées sur l'image de la p. 1), D203B (6 p.), ZRE200GE et ZNCL10IL (survolées), premières pages des régulateurs LP2950, MCP1702, NCP16x, MAX8880 et des AOP MCP600x, MCP604x, TLV854x.
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-c-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-c-chaine`) : figure `fig-sujet-c-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-c-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

Aucun.

## Choix appliqués par défaut

- Budget de 28,5 µA (500 mA·h / 2 ans) : calcul en *Complément* (`eq-sujet-c-budget`), autodécharge de la pile non comptée.
- Mise en garde : les bandes des notes d'application (0,6-0,7 Hz à 6-11 Hz) diffèrent de la bande imposée (0,2 Hz à 20 Hz ± 50 %) ; signalé comme piège, pas comme erreur.
- Valeurs du NCP16x et du LP2950 onsemi : l'extraction de texte donne « mA » au lieu de « µA » ; seule la valeur TI du LP2950 (75 µA) est citée, le NCP16x est décrit sans chiffre.
- Méthode du sens de passage (bascule) en *Complément* ; seul le principe (ordre des impulsions) vient de SNAA301A p. 8.

## Questions

Aucune question bloquante.

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-c-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
