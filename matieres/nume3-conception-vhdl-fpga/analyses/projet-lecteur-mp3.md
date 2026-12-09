# NUME3 — Projet : lecteur MP3 sur FPGA — rapport d'analyse

> 9 décembre 2026. Page : `projet/projet-lecteur-mp3.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `enonce` | `support/enonce-projet-en202.pdf` | officielle | 1-7 (texte et figures) | cadre EN202 : durée, exigences, validation du sujet, déroulement, évaluation, rapport, soutenance, carte, XDC, Pmod |
| `tp1` | `tp/tp01-interface-lecteur-mp3.pdf` | officielle | 1-7 (p. 7 blanche) | interface du lecteur, règles synchrones, étapes a-b-c |
| `tp2` | `tp/tp02-vhdl.pdf` | officielle | 1-10 | chaîne audio, intégration IHM |
| `xdc` | `tp/fichiers/fichiers-xdc.zip` | officielle | — | `A7-100T-Master_TP1.xdc` (brochage du TP 1), `Nexys-4-DDR-Master.xdc` (AUD_PWM, AUD_SD, UART_TXD_IN) |
| `uart` | `tp/fichiers/uart-mp3.zip` | officielle | — | ports de `full_UART_recv` |
| `td1-numc1` | `sources/numc1/td/td01-vhdl-machine-etats.pdf` (via la page NUMC1, ch. 6) | officielle | — | FSM du lecteur (déjà publiée dans NUMC1) |
| `seance` | `travaux/lecteur-mp3/` | personnelle | 8 sources, 8 bancs de test | choix de séance, pièges |
| — | `corriges/externe-projet-*/` (code VHDL d'un camarade) | externe | 3 sources, 3 bancs de test | lu ; quasi identique au code de séance pour `cpt_1_599`, `cpt_1_9`, `fsm_MP3` ; **non utilisé** dans la page |
| `notes-2023` | `notes/2023-notes-definition-projet.pdf` | externe | 1-5 (p. 3 blanche) | exemple de définition d'un projet libre (accéléromètre) |
| `mp3-2023` | `corriges/2023-projet-mp3-notes.pdf` | externe | 1-2 | annotations de la figure 4, détection d'appui, calculs des CE |

Fichier `music.zip` et ROM : traités dans la page du TP 2.

## 2. Plan de la page

Objectif → bloc *À vérifier* sur le cadre → Cadre du projet (exigences, déroulement + exemple 2023 en *Notes externes*, évaluation/rapport/soutenance) → Carte (afficheurs à anode commune, XDC + tableau de brochage, compléments ordre des anodes, noms de ports, AUD_SD) → Architecture (figure d'ensemble, tableau des blocs et interfaces, questions du rapport en *Complément*) → Machine d'états (figure reprise de NUMC1, tableaux transitions et sorties + codage, *Complément* Mealy / codage / priorité / piège des boutons, *Notes externes*) → Règles de conception synchrone (+ idiome et pièges) → Étapes conseillées (+ ordre de travail proposé) → Méthode de test (*Notes* de séance, tableau de ce que vérifie chaque banc de test, *Complément* génériques, assert, pièges) → Points à savoir.

## 3. Blocs *À vérifier* (3)

- `av-mp3-sujet-projet` : l'énoncé EN202 décrit un projet à sujet libre ; le lecteur MP3 est imposé par les TP 1-2. Quel cadre s'applique cette année ? (question 7.1)
- `av-mp3-nombre-afficheurs` : « quatre afficheurs 7 segments » (énoncé p. 4, TP 1 p. 1) contre huit partout ailleurs.
- `av-mp3-brochage-xdc` : broches d'anodes de l'énoncé (N6 … M1) = Nexys 4 d'origine ; le fichier fourni (Nexys 4 DDR / A7) utilise J17 … U13.

## 4. Choix appliqués par défaut (§ 14.1)

- **Pas de solution complète du projet noté** (règle propre à NUME3, site public) : aucun fichier VHDL de séance ni du camarade n'est publié, ni un ensemble d'extraits qui en reconstituerait un. Publiés : cadre, architecture, tableau des blocs avec leurs ports (noms des énoncés et des fichiers fournis), FSM (déjà publique dans NUMC1, TD officiel), règles et pièges, ce que doit vérifier chaque banc de test. Seul code publié : un idiome générique de processus synchrone avec raz et CE (8 lignes).
- Page placée dans un dossier `projet/` (nom donné par le brief) ; slug `projet-lecteur-mp3`.
- Figure de la FSM **reprise** de NUMC1 (`../../numc1-technologie-circuits-numeriques/figures/06-fsm-diagramme.svg`) plutôt que redessinée : même machine, pas de doublon à maintenir.
- Figure d'ensemble `projet-lecteur-mp3-architecture` (matplotlib) : synthèse des figures des deux TP ; les liaisons interface → audio (commandes de lecture, volume), demandées par le TP 2 § 6 mais non dessinées par l'énoncé, sont en pointillés gris.
- Tableau de brochage tiré du fichier XDC du TP 1 (seul brochage valable pour la carte utilisée) ; broches audio et UART tirées du fichier générique.
- Remarque sur `AUD_SD` en *Complément* sans affirmer le niveau actif (à vérifier dans le manuel de la carte, non fourni).
- *Notes de cours* limitées à des faits de séance non sensibles (un banc de test par bloc) ; les choix de séance détaillés sont dans la page du TP 1.
- Notes de 2023 (accéléromètre) utilisées comme **exemple de définition de projet** ; les noms d'étudiants inscrits sur le schéma (p. 4) ne sont pas repris.
- Ordre de travail proposé et tableau des bancs de test : *Complément*.

## 5. Corrections sans effet sur le sens

Aucune reprise textuelle corrigée (le texte de l'énoncé est résumé).

## 6. Remarques pour l'intégration

- `scripts/catalogue.ts` ne lit que `cours/`, `annales/`, `fiches/`, `td/`, `tp/` : une page dans `projet/` n'apparaît pas dans le catalogue (accueil) ; il faut l'ajouter à `_quarto.yml` et à la fiche matière, et éventuellement faire lire `projet/` au catalogue.
- La fiche matière annonce « Projet : énoncé du projet EN202 » : à relier à cette page.

## 7. Questions bloquantes

1. **Cadre du projet** (`av-mp3-sujet-projet`) : cette année, le projet noté est-il le lecteur MP3 des TP 1-2, ou un projet libre EN202 (7 séances, rapport, soutenance) ? La page présente les deux ; à trancher pour retirer le bloc.
