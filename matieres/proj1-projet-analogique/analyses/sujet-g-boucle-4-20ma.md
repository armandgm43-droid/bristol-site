# PROJ1 — Sujet G, interface de boucle 4-20 mA : rapport d'analyse

> Page : `sujets/sujet-g-boucle-4-20ma.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_interface_boucle_4-20_mA_v2.pdf` (1 diapositive, identique au fichier du dossier G) ; dossier `G-interface_boucle_4-20mA/ressources/` : Maxim tutoriel 722 (p. 1-4), TI SLYT491A (7 p., lu en entier), XTR117 (p. 1), TIDA-01504 (p. 1-8), TIDA-00648 (p. 1-5 et 12-14), INA132 (figure 7, p. 9).
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-g-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-g-chaine`) : figure `fig-sujet-g-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-g-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

- `av-sujet-g-amplitude-mli` : amplitude de la MLI non fixée par le sujet (« 3,3 V / 5 V ? ») et loi d'entrée non explicite ; proposition : loi proportionnelle 0,6 V → 4 mA, 3,0 V → 20 mA et remise en forme de la MLI.

## Choix appliqués par défaut

- Le sujet n'a pas de description générale : phrase de présentation en *Complément*.
- Loi $I = U/150\ \Omega$ : déduite (0,6/4 = 3,0/20), en *Complément*, marquée « à confirmer ».
- Budget de tension appliqué au bus de 9 V : formule générale de la charge maximale, sans valeur.
- Préférence pour une structure discrète (AOP + transistor) plutôt que le XTR117, en accord avec les informations générales p. 2 ; à discuter avec l'encadrant.

## Questions

**Question (non bloquante pour la page)** : amplitude de la MLI et loi d'entrée attendues (bloc `av-sujet-g-amplitude-mli`).

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-g-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
