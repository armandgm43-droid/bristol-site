# NUME3 — TP 1 : interface d'un lecteur MP3 — rapport d'analyse

> 9 décembre 2026. Page : `tp/tp01-interface-lecteur-mp3.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `tp1` | `tp/tp01-interface-lecteur-mp3.pdf` | officielle | 1-7 (p. 7 blanche), figures 1 à 4 lues sur les pages | cahier des charges, entité, modules, règles, étapes |
| `tp1-ancien` | `tp/tp01-interface-lecteur-mp3-ancienne-version.pdf` | officielle | 1-7 | comparaison : titre (« Lecteur MP3 »), un accord, figure 4 (schéma RTL de Vivado) ; texte identique |
| `xdc` | `tp/fichiers/fichiers-xdc.zip` → `A7-100T-Master_TP1.xdc` | officielle | — | noms des ports, brochage, ordre des anodes |
| `seance` | `travaux/lecteur-mp3/sources/*.vhd`, `sim/*_tb.vhd` | personnelle | 8 + 8 fichiers | choix de séance (*Notes de cours*), pièges |
| `mp3-2023` | `corriges/2023-projet-mp3-notes.pdf` | externe | 1-2 | calcul des CE, détection d'appui |
| — | `corriges/externe-projet-*/` | externe | 6 fichiers | lu, non utilisé (identique au code de séance) |

## 2. Plan de la page

Objectif, matériel → Cahier des charges (tableau du codage, fonctionnement, CE) → Entité et ports (tableau ; 2 blocs *À vérifier*) → Découpage (figure redessinée, tableau des modules, renvoi aux règles synchrones, bloc *À vérifier*, *Notes*) → Préparation : signaux d'activation (tableau, idiome compteur modulo), compteurs (bornes, valeur initiale du volume), boutons (synchroniseur, détecteur de front, rebonds ; figure ; idiome complet), FSM (renvoi), transcodage (codes, symboles, conversion binaire → décimal), multiplexage (figure, affectation des entrées, point décimal) → Manipulations → Essais à cocher → Différences avec l'ancienne version → Points à savoir.

## 3. Blocs *À vérifier* (3, plus 2 dans la page du projet)

- `av-tp01-largeur-segments` : « Bus de 8 bits » pour Sept_Segments, contre 7 bits sur la figure 3, `S[6:0]` + `DP` sur la figure 4 et dans l'XDC.
- `av-tp01-noms-ports` : noms imposés (`Bouton_haut`, `Raz`…) différents de ceux de l'XDC fourni et de la figure 4 (`Bouton_UP`, `SW[0]`…).
- `av-tp01-nombre-blocs` : « associer les 7 blocs » contre « 8 modules ».
- Renvoyés à la page du projet : `av-mp3-nombre-afficheurs` (« quatre afficheurs ») et `av-mp3-brochage-xdc` (broches de la Nexys 4 d'origine), qui portent sur le même texte de l'énoncé.

## 4. Choix appliqués par défaut (§ 14.1)

- **Pas de solution complète** (projet noté, site public) : aucun fichier de séance publié. Publiés : dimensionnements (CE, tailles de compteurs), tables de codes 7 segments (connaissances standard), deux idiomes génériques autorisés par le brief (compteur modulo avec impulsion de validation ; synchroniseur + détecteur de front), affectations du multiplexeur tirées de la figure 4 officielle. Le contenu de `Trans` (table de 599 lignes) et l'architecture des autres blocs de séance ne sont décrits qu'en une phrase.
- *Notes de cours* (« en séance ») : faits lus dans le code de séance, sans résultat de simulation ni de carte (aucun n'est disponible) : deux compteurs dans `gestion_freq`, FSM à trois processus, compteurs saturants, valeurs initiales à la déclaration, `detec_impulsion` à une bascule, `Trans` par table avec zéros de tête éteints. Chacun est suivi d'un *Complément* qui le compare au cahier des charges (volume initial 5 et entrée raz ; appui long ; zéros de tête affichés dans « 5.001 »).
- Écarts du code de séance relevés mais **non publiés** (sans intérêt pour le lecteur ou trop proches d'une correction de copie) : `detec_impulsion.vhd` sans `end` d'entité ; banc de test de `cpt_1_599` dont le composant n'a pas le port `CE_affichage` ; banc de test de la FSM qui remet `reset` à 0 sans attente ; `DP` constant à 1 dans `mux8`. Les trois derniers sont repris sous forme de pièges **généraux** dans la page du projet et ici.
- Préparation corrigée entièrement en *Complément* (pas de corrigé officiel).
- Figure 4 **redessinée** (`tp01-architecture`) avec les cinq `detec_impulsion` regroupés ; deux figures reconstruites (`tp01-multiplexage`, `tp01-detection-front`), échelles de temps compressées et signalées dans les scripts.
- Valeur initiale du volume (5) déduite de « 5.001 » ; bornes des compteurs : choix laissé ouvert (saturer ou reboucler), l'énoncé ne tranche pas.
- Symboles `[`, `]`, `-` : segments choisis par Claude (a-d-e-f, a-b-c-d, g).
- Rebonds : ordre de grandeur « quelques millisecondes » donné comme connaissance générale.
- Liste d'essais à cocher (simulation et carte) en *Complément*.

## 5. Corrections sans effet sur le sens

| Source | Texte d'origine | Texte retenu |
|---|---|---|
| tp1, p. 1 | « TP Inteface Lecteur » | interface (titre de page reformulé) |
| tp1, p. 3 | « comprit entre 1 et 9 » | compris |
| tp1, p. 3 | « machin d'états » | machine d'états |
| tp1, p. 3 | « perception rétienne » | persistance rétinienne (reformulé) |
| tp1, p. 3 | « Avant tout chose » | Avant toute chose |
| tp1, p. 5 | « signaaux » | (reformulé) |
| tp1, p. 5 | « description VDHL » | (reformulé) |
| tp1, p. 5 | « Il est donc conseillé que réutiliser » | (reformulé : les réutiliser) |
| tp1, p. 4 | « Les fréquences ont été définies préalablement à la page 1 du document » (elles sont p. 3) | renvoi non reproduit |

## 6. Questions bloquantes

Aucune propre au TP (voir la question 7.1 du rapport du projet).
