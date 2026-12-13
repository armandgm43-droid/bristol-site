# PROJ1 — Sujet E, ventilateur en MLI : rapport d'analyse

> Page : `sujets/sujet-e-ventilateur-mli.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_mli_ventilateur_v3.pdf` (1 p.) ; dossier `E-excitation_ventilateur_mli/ressources/` : TI SLAU508 (p. 1-6), Analog Dialogue 38-02 (3 p., lu en entier), Maxim tutoriel 1784 (p. 1-3), notice Sanyo Denki M0011876B (4 p.), datasheets Si2316DS et Si3445DV (p. 1).
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-e-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-e-chaine`) : figure `fig-sujet-e-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-e-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

- `av-sujet-e-hacheur-cote-masse` : le découpage du sujet place le hacheur côté masse, la notice Sanyo interdit de couper la ligne négative et de régler la vitesse par la tension, Analog Devices réserve la MLI > 20 kHz aux ventilateurs 4 fils. Type de ventilateur fourni inconnu.

## Choix appliqués par défaut

- Mise en garde : le PMOS Si3445DV (|VDS| et |VGS| ≤ 8 V) ne peut pas commuter le bus 12 V (fait de la datasheet, signalé en *Complément*).
- Distinction rapport cyclique / vitesse pour l'exigence n° 4 en *Complément*.
- Loi $\alpha = (V_c - V_b)/(V_h - V_b)$ et pertes de commutation (ordre de grandeur) en *Complément*.

## Questions

**Question bloquante (pour le dimensionnement, pas pour la page)** : quel ventilateur est fourni (2, 3 ou 4 fils, référence) et le hacheur côté masse du découpage est-il imposé ? Voir le bloc `av-sujet-e-hacheur-cote-masse`.

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-e-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
