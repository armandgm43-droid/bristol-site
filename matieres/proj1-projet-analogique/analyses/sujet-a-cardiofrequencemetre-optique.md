# PROJ1 — Sujet A, cardiofréquencemètre optique : rapport d'analyse

> Page : `sujets/sujet-a-cardiofrequencemetre-optique.qmd`. Date : 2026-12-13. Document de travail (non publié).

## Sources lues

- Officielles : sujet `eel7-proj1-sujet_cardiofrequencemetre_optique_v3.pdf` (1 p., lu en entier, figure du découpage comprise) ; `informations-generales-2026.pdf` (12 p., pour la règle « pas de microcontrôleur », p. 2) ; dossier `A-cardiofrequencemetre_optique/ressources/` : note OSRAM SFH 7050 (11 p., lue en entier), datasheet SFH 7070 (p. 1-7, valeurs maximales et caractéristiques vérifiées sur l'image des pages 5-7), Easy Pulse v1.1 (19 p., parties circuit), « Heart Rate Sensor » (9 p.), IIT Bombay (3 p.), IJRASET (4 p.).
- Personnelles : `travaux/cardiofrequencemetre/cardiofrequencemetre.tex` (rapport de séance du 5 octobre 2026) lu en entier ; captures `travaux/mesures/` non utilisées (prénoms de camarades dans les noms de fichiers).

## Règle propre à PROJ1 : fiche de méthode, pas de solution

Le projet est noté cette année et le site est public. La page ne publie **aucun dimensionnement complet** (pas de schéma final avec toutes les valeurs) : cahier des charges reformulé, chaîne en blocs, rôle de chaque bloc, montages candidats et équations générales avec leurs conditions, ordres de grandeur, composants proposés dans les ressources, pièges, mesures de validation. Les valeurs numériques citées viennent des sources (datasheets, notes d'application) ou sont des ordres de grandeur déduits du cahier des charges (bloc *Complément*).

## Plan de la page

1. Cahier des charges (`sec-sujet-a-cdc`) : tableau des exigences [sujet, p. 1] ; traduction en grandeurs vérifiables (*Complément*).
2. Chaîne de traitement (`sec-sujet-a-chaine`) : figure `fig-sujet-a-chaine`, tableau des blocs.
3. Signal ou capteur, puis bloc par bloc (`sec-sujet-a-blocs`) : faits des ressources en texte normal, montages candidats et équations générales en *Complément*.
4. Pièges fréquents, mesures de validation (tableau), ressources fournies, points à retenir.

## Blocs *À vérifier*

Aucun. Pas de contradiction relevée entre le sujet et les ressources.

## Choix appliqués par défaut

- Rapport de séance : seulement des **remarques de méthode** en *Notes de cours* (« En séance ») : capteur utilisé (SFH 7070), mesurer le photocourant, suiveur après le pont de référence, saturation au démarrage due à un condensateur dans le réseau de gain invisible en simulation, identification du bruit 50/100 Hz par sa période, résistance de tirage du LM393. **Aucune valeur finale** (résistances, condensateurs, gains, coupures) n'est reprise.
- Plage de fréquence cardiaque « 40 à 200 battements par minute » : ordre de grandeur de Claude (*Complément*), à fixer avec l'encadrant.
- Affichage chiffré : renvoi vers la section du sujet B (ressources du dossier B : fréquencemètre moyen et battement par battement).
- `T ≈ 1,1 RC` du monostable 555 : formule de la datasheet du 555 (dossier F), donnée en *Complément*.

## Questions

Aucune question bloquante.

## Vérifications faites

- `:::` équilibrés et précédés d'une ligne vide ; aucune imbrication de catégories ; front matter puis `{{< include /_macros.qmd >}}`.
- Références `@…` et liens vers des labels contrôlés par script (labels EANA1-4 vérifiés par grep) ; liens vers `../fiches/organisation-projet.qmd` et `../fiches/boite-a-outils-analogique.qmd` sans ancre (pages écrites en parallèle).
- Aucune coulisse visible (traçabilité dans `::: {.content-hidden}`), aucun prénom.
- Pages citées : numérotation du PDF (vérifiée par extraction page à page).
- Figure : `figures/sujet-a-chaine.py` → `.svg` (matplotlib, `py -3.12`), redessin du découpage du sujet, ajouts en pointillés gris `#7E889B`.
- Non fait (consigne) : `quarto render` ; à contrôler par Armand avec `quarto preview`.
