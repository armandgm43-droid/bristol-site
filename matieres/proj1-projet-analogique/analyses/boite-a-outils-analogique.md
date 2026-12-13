# PROJ1 — Rapport d'analyse : fiche « Boîte à outils analogique »

> Document de travail (`.md`, non rendu par Quarto). Page : `fiches/boite-a-outils-analogique.qmd`. 13 décembre 2026.

## 1. Sources lues

Dans `sources/proj1/support/ressources-groupe-d/0-ressources_generales/` (~90 fichiers, 233 Mo) : liste complète parcourue, lecture ciblée (premières pages, recettes et schémas d'application) de :

- recueil TI *Analog Engineer's Circuit Cookbook: Amplifiers* (`cookbook-aop`) : p. 23-34 (soustracteur, INA 2 et 3 AOP), 40-41 (dérivateur), 90-93 (générateur MLI), 97-100 (convertisseur tension-courant), 122-133 (redresseurs), 142-157 (décalage et gain), 205-208, 219-232 (comparateurs à hystérésis), 254 (fenêtre) ; formules en images, relues sur rendu des pages ;
- filtres : SLOA049B (`sloa049`, p. 6-9), MT-222 (`mt-222`) ;
- alimentation simple : AN682 (`an682`), MT-035 (`mt-035`) ;
- amplificateurs d'instrumentation : *How to stay out of deep water* (`deep-water`) ;
- références : SLPY003A (`ref-select`) ; TL431/TLV431 (ressources du sujet D, `ds-tl431`) ;
- fiches techniques AOP passe-partout (LM324, LMV324, MCP600x, MCP60x, TL07x, `ds-aop`), régulateurs (LM78xx, LM317, LP2950, `ds-regul`), 555 (ressources du sujet F, `ds-555`), découplage MT-101, séries E (Vishay) ;
- sujets 2026-2027 : découpages fonctionnels (`sujets`) ;
- rapport d'étape d'Armand (`rapport`) : remarques de méthode seulement.

Cours liés (labels vérifiés par grep) : EANA1 annales 2013-2014 (`sec-ann1314-ex3`) et 2014-2015 (`sec-ann1415-ex2`) ; EANA2 ch. 1 (`sec-vref-lsb`, `sec-repliement`), ch. 3 (`sec-flash`), ch. 4 (`sec-bande-equivalente`) ; EANA3 ch. 1 (`sec-gain-bande`), ch. 4 (`sec-astables`), ch. 5 (`sec-bandgap-widlar-deval`), TD « VDD is not your BFF » (`fig-ldo`) ; EANA4 TP 1 (`sec-tp1-inductive`), TP 4 (`sec-tp45-prep-detecteur`), fiche de révision (`sec-fr-methodes`) ; EAEP1 ch. 4 (`sec-mli`, `sec-driver-low-side`).

## 2. Règle propre à PROJ1 (choix appliqué)

Pas de dimensionnement complet d'un sujet : seulement des montages candidats, des équations générales avec conditions, des ordres de grandeur, des pièges et des mesures de validation. Le rapport d'Armand ne fournit que des remarques « de séance » (référence non tamponnée, AOP non adapté au 0-5 V, hystérésis, diagnostic 50/100 Hz), sans valeur ni schéma.

## 3. Plan

Tableau blocs × sujets · Alimentation et budget · Simple alimentation (choix de l'AOP, référence mi-tension, gain référencé, gain-bande) · Références de tension · Instrumentation · Filtres · Comparateurs · Crête et redressement · Générateurs · Commutation · Source de courant · Adaptation · Validation · Valeurs normalisées · À retenir.

## 4. Blocs *À vérifier*

Aucun : aucune contradiction ni erreur relevée dans les passages utilisés. Remarque (non bloquante, signalée en *Complément*) : la recette « double alternance en simple alimentation » du recueil alimente en fait ses AOP entre +5 V et −0,23 V.

## 5. Choix appliqués par défaut

- Contenu en grande partie en *Complément* : synthèse de méthode et formules réécrites ; les informations directement lues dans les ressources (tableaux de fiches techniques, formules du 555, du TL431, du LM317) en texte normal, citées.
- Formules réécrites avec une numérotation de composants propre à la fiche (figures redessinées) ; Sallen-Key passe-bas et passe-haut, MFB, comparateurs inverseur et non inverseur, triangle : mises en équation refaites et comparées aux notes d'application.
- Tableau « blocs candidats par sujet » : déduction de Claude, présentée comme pistes.
- Ordres de grandeur du budget de charge (5 mA, 29 µA) calculés à partir des sujets : simples ordres de grandeur, pas un dimensionnement.
- Figures TikZ/circuitikz : `figures/boite-a-outils-analogique-{reference,ina,filtres,hysteresis}.tex` + `.svg`.
- Valeurs « MOSFET niveau logique » et facteur de surcommande d'un NPN : règles usuelles, en *Complément*.

## 6. Questions bloquantes

Aucune.
