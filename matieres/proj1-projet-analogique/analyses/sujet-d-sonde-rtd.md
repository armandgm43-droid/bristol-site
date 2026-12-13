# PROJ1 — Sujet D, sonde RTD : rapport d'analyse

> Page : `sujets/sujet-d-sonde-rtd.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_sonde_rtd_v4.pdf` (1 p.) ; dossier `D-sonde_de_temperature_rtd/ressources/` : Microchip AN687 (8 p., lu en entier), AN679 et AN895 (premières pages), Maxim AN4875 (p. 1-2), CN-0337 (p. 1), page « soustracteur amélioré » (2 p.), premières pages TL431 (TI), TLV431 (TI), MCP600x.
- Pas de travaux personnels.

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-d-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-d-chaine`) : figure `fig-sujet-d-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-d-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

Aucun.

## Choix appliqués par défaut

- Valeurs de la Pt100 à −25, 0, 100, 125 °C, sensibilité moyenne et écarts de linéarité (0,84 °C corde sur −25…125 °C ; ± 0,5 °C meilleure droite ; 0,37 °C corde 0…100 °C) : calculés avec Callendar-Van Dusen et les coefficients ITS-90 d'AN687 (script Python), en *Complément*. C'est un résultat important pour le budget d'erreur (exigences 5 et 6).
- Transfert visé 20 mV/°C et 1,0 V à 0 °C : déduits du cahier des charges (`eq-sujet-d-transfert`).
- Expression générale du gain de mise à l'échelle donnée avec $I$ symbolique, sans valeur de courant retenue.
- Linéarisation (réaction positive, trois points) : pistes en *Complément*.

## Corrections d'orthographe sans effet sur le sens (§ 5.3)

- AN687 p. 2 : « Calendar-Van Dusen » → « Callendar-Van Dusen ».

## Questions

Aucune question bloquante.

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-d-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
