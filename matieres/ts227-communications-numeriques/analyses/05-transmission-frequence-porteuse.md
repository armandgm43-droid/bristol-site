# TS227 — Chapitre 5 — Rapport d'analyse des sources

> Étapes 2 à 8 du workflow (`CONTEXTE_PROJET.md`, section 11), enchaînées le 21 novembre 2026 sur mandat d'Armand (« continue jusqu'à avoir fait tous les cours ») : **validation déléguée** à Claude, blocs *À vérifier* tranchés par Claude.
> Chapitre : *Transmission sur fréquence porteuse*. Fichier : `cours/05-transmission-frequence-porteuse.qmd`. Statut : `flashcards`.
> Compte rendu de session : `session-2026-11-21.md`. Règle appliquée : `conventions.md` § 14.

---

## 0. Résumé

- Support : **p. 139 à 157** du PDF (diapositives 120 à 138/161). Pages utiles : 141-145, 147-150, 152-157 ; écartées : 139-140, 146, 151 (plans).
- **Notes d'Armand** (`notes/date-inconnue.pdf`) : relues (10 pages) — **rien sur ce chapitre** (elles s'arrêtent à la DSP et au filtre adapté, chapitres 2 à 4), conforme à l'inventaire de la section 10 du rapport du chapitre 2.
- **Notes externes 2023** (`notes/2023-notes-cours.pdf`, ancien élève, nature `externe`) : les **p. 9 à 13** couvrent ce chapitre (symboles complexes, exemple QPSK avec porte, développement de $s(t)$, modulateur et démodulateur I/Q avec calcul complet et spectre de la voie I). Intégrées en blocs `.notes-externes`.
- 3 blocs *À vérifier*, **tous tranchés** (1 sur le support, 2 sur les notes externes).
- 6 figures : 3 schémas TikZ (chaîne sur porteuse, modulateur, démodulateur), 3 courbes matplotlib (spectre de l'enveloppe, exemple QPSK, spectre de la voie I).
- 23 flashcards.

Citations : `[poly, p. N]` = page du PDF ; `[notes-2023, p. N]` = page du PDF des notes externes.

---

## 1. Inventaire des sources

| id | Fichier | Nature | Pages utilisées | Remarque |
|---|---|---|---|---|
| `poly` | `sources/ts227/support/poly_ts227.pdf` | officielle | 139-157 | version du 9 octobre 2025 |
| `notes-2023` | `sources/ts227/notes/2023-notes-cours.pdf` | externe | 9-13 | ancien élève, promotion 2023, séance inconnue ; plan du cours 2023 différent (5 parties) |
| `notes` | `sources/ts227/notes/date-inconnue.pdf` | personnelle | — | aucune page sur ce chapitre |

---

## 2. Plan du support pour le chapitre 5

| Partie | Pages PDF | Utiles | Écartées |
|---|---|---|---|
| Introduction | 139-145 | 141 (chaîne), 142 (définitions), 143 (objectifs), 144 (pourquoi), 145 (hypothèses) | 139, 140 (plans) |
| Enveloppe complexe d'un signal passe-bande | 146-150 | 147-150 | 146 (plan) |
| Enveloppe complexe par projections orthogonales | 151-157 | 152-157 | 151 (plan) |

Les p. 142-145, 149-150 et 155 répètent le schéma de la p. 141 (retiré).

---

## 3. Correspondance support ↔ notes externes

| Notes 2023 | Contenu | Support |
|---|---|---|
| p. 9 | symboles complexes $S_k = \lvert S_k\rvert e^{j\varphi_k}$, symboles indépendants, uniformes, $M = 2^{n_b}$, $\Ts = n_b \Tb$, exemple QPSK (énoncé) | p. 142, 160 (ch. 6) |
| p. 10 | chronogrammes de $\mathrm{Re}$ et $\mathrm{Im}$ ; $s_e = g \star s_\delta$ ; solution de l'exemple (porte $\Ts/2$) | aucune |
| p. 11 | $s = \mathrm{Re}(s_e e^{j2\pi f_0 t})$, développement en voies I et Q ; remarque sauts de phase ; schéma système du modulateur | p. 148-149, 153 |
| p. 12 | démodulateur I/Q (oscillateur $\cos$), calcul de $s_I$, spectre (bande de base + $2f_0$) | p. 154-156 |
| p. 13 | filtrage passe-bas, $s_{e,I}$, $s_{e,Q}$, $\frac12 s_e$ ; CAN ; puis filtre adapté | p. 157 ; ch. 6 p. 162 |

---

## 4. Contenu présent uniquement dans les notes externes (blocs `.notes-externes`)

1. Développement détaillé de $s(t)$ en $\sum \lvert S_k\rvert g(t - k\Ts)\cos(2\pi f_0 t + \varphi_k)$ puis en voies I et Q (p. 11).
2. Remarque : sauts de phase → remontées spectrales (p. 11).
3. Schéma système du modulateur, frontière numérique/analogique, soustracteur (p. 11).
4. Exemple QPSK avec porte de largeur $\Ts/2$ (p. 9-10) → `exm-qpsk-porte`, figure.
5. Démodulation détaillée avec oscillateur $\cos$ (facteur $\frac12$), spectre de la voie I, remarques « deux sous-signaux de puissances égales » et « ne pas trop contraindre la conversion CAN » (p. 12-13).

---

## 5. Informations redondantes

Schéma de la p. 141 répété sur 7 diapositives ; p. 149 répète l'équation de la p. 148 ; p. 155 rassemble les schémas des p. 153-154. Fusionnés.

---

## 6. Figures

| Figure | Fichier | Label | Source | Outil |
|---|---|---|---|---|
| Chaîne sur porteuse | `05-chaine-porteuse.tex` | `fig-chaine-porteuse` | poly p. 141 | TikZ |
| Spectres $S_l$ et $S$ | `05-spectre-enveloppe.py` | `fig-spectre-enveloppe` | poly p. 148 (modules) | matplotlib |
| Modulateur I/Q | `05-modulateur-iq.tex` | `fig-modulateur-iq` | poly p. 153 | TikZ |
| Exemple QPSK | `05-exemple-qpsk-porte.py` | `fig-exemple-qpsk-porte` | notes-2023 p. 10 | matplotlib |
| Démodulateur I/Q | `05-demodulateur-iq.tex` | `fig-demodulateur-iq` | poly p. 154 | TikZ |
| Spectre voie I | `05-spectre-voie-i.py` | `fig-spectre-voie-i` | notes-2023 p. 12 | matplotlib |

Rendu des TikZ : `dvisvgm` est absent du poste d'Armand ; rendu par `pdflatex` puis `pdftocairo -svg` (commande en tête de chaque `.tex`).

---

## 7. Incohérences, contradictions et coquilles — blocs *À vérifier*

| Bloc | Source | Problème | Décision |
|---|---|---|---|
| `av-canal-passe-bande-symetrie` | poly p. 145 | $H_c(f) = 1$ si $\lvert f - f_c\rvert \leq B_c/2$ : pas de symétrie hermitienne pour un canal réel | $\big\lvert\lvert f\rvert - f_c\big\rvert \leq B_c/2$ |
| `av-notes2023-symbole-qpsk` | notes-2023 p. 10 | troisième symbole $e^{j3\pi/4}$ au lieu de $e^{j5\pi/4}$ (bits 10) | $e^{j5\pi/4}$ |
| `av-notes2023-demodulation-voie-i` | notes-2023 p. 12 | $\cos^2 = \frac12 + \frac12\cos(2\pi f_0 t)$ (fréquence $2f_0$) ; $g(t - k\Ts)$ omis et $f_c$ pour $f_0$ en première ligne | $\cos(2\pi\,2f_0\,t)$, $g$ rétabli, $f_0$ |

Tous tranchés : **Décision** « proposition retenue, validation déléguée par Armand (2026-11-21) ».

---

## 8. Passages ambigus (non erreurs, traités en *Complément*)

- p. 148 : « De cette approche, on conclut… » : l'approche n'est pas écrite → complément (enveloppe obtenue en gardant les fréquences positives).
- p. 148 : « On retrouve l'expression initiale de $s(t)$ » : expression absente du poly → complément (vraisemblablement $\mathrm{Re}(s_l e^{j2\pi f_c t})$ de l'étage BDB → RF).
- p. 145 : « $z(t) \sim \mathcal{N}(0, \sigma_z^2)$ et est blanc » : un bruit blanc a une variance infinie → complément d'interprétation, sans correction (pas d'erreur qui touche un résultat du chapitre).
- p. 153 : sommateur sans signe et déphaseur $\frac\pi2$ (sens de la rotation non précisé) ; notes 2023 : soustracteur → complément (les deux schémas sont cohérents selon le sens du déphaseur).
- notes-2023 p. 12 : « composante continue à $2f_0$ » cité tel quel, avec précision entre parenthèses.

---

## 9. Compléments ajoutés

C1 lien avec la chaîne du ch. 2 et changement de notations ($A_k$ = module) ; C2 raisons physiques (longueur d'onde, bande, réglementation) ; C3 canal sans déformation, bruit blanc ; C4 démonstrations des rappels TF ; C5 construction de $s_l$, $S(f) = \frac12[S_l(f - f_c) + S_l^*(-f - f_c)]$, bandes ; C6 $h$ réel nécessaire, sauts de phase ; C7 sens de « projections orthogonales », Hilbert ; C8 lecture du modulateur (filtres réels, déphaseur, oscillateur commun) ; C9 étiquetage non Gray de l'exemple ; C10 étapes de la démodulation (formules, facteur 2, coupure $B/2 \leq f_{co} \leq 2f_c - B/2$, cohérence et erreur de phase $s_l e^{-j\theta}$).

---

## 10. Plan retenu

Introduction (pourquoi, hypothèses) → Enveloppe complexe (rappels, définition) → Projections orthogonales (modulateur, exemple QPSK des notes externes, démodulateur) → Exercices et annales → À retenir. Ordre du support conservé.

---

## 11. Choix appliqués par défaut (`conventions.md` § 14)

1. Notes externes 2023 intégrées (nature `externe`, blocs `.notes-externes`) : elles sont la seule source de tableau pour ce chapitre.
2. Exemple QPSK des notes externes présenté en environnement `exm` (énoncé), solution en `.notes-externes`.
3. Figure p. 148 : modules seulement (phases non reproduites), hauteurs relatives ½ ajoutées (rappel $|S_l(f - f_c)|$ en pointillés gris).
4. Spectre de la voie I : gabarit de filtre passe-bas ajouté en pointillés gris.
5. TikZ rendu par `pdflatex` + `pdftocairo` (pas de `dvisvgm` sur le poste).
6. Section « Exercices et annales » : renvois vers les annales 2016-2017 et 2018-2019 (le poly n'a pas d'exercice sur ce chapitre). Les pages d'annales disent encore « chapitre 5 pas encore rédigé » : non modifiées (hors périmètre), à mettre à jour.
7. Statut de la page « Pourquoi » et « Hypothèses » : sections de niveau 3 de l'introduction.

---

## 12. Corrections orthographiques sans bloc (`conventions.md` § 5.3)

| Source | Original | Corrigé |
|---|---|---|
| poly p. 144 | « électro-magnétiques » | « électromagnétiques » |
| poly p. 154 | « est appelé un démodulateur I/Q cohérent » (architecture) | « est appelée » |
| poly p. 148 | « pour tout signal passe bande … correspond » | « à tout signal passe-bande … correspond » |

---

## 13. Questions bloquantes

Aucune posée : validation déléguée ; les trois blocs sont tranchés (section 7).

---

## 14. Vérification (étape 6)

- **Exhaustivité** : p. 139-157 relues en image (p. 141, 145, 147, 148, 153, 154) et en texte ; tout est repris (définitions p. 142, objectifs p. 143, raisons p. 144, hypothèses p. 145, rappels p. 147, enveloppe p. 148-149, transition p. 150, méthodes p. 152, modulateur p. 153, démodulateur et démonstration p. 154-157). Notes externes p. 9-13 reprises (p. 9 haut : 4-PAM non Gray et généralités déjà au ch. 2, non reprises).
- **Formules** : 763 formules des chapitres 5 et 6 et de leurs cartes compilées sans erreur (MathJax 3.2.2, macros de `_macros.qmd`) ; macros utilisées toutes standard ou définies. Recalculs : produits trigonométriques des voies I/Q, facteur 2, relation $S$/$S_l$, $\lambda$ à 1 kHz et 2,4 GHz.
- **Catégories** : support sans marquage ; 5 blocs `.notes-externes` cités ; 3 blocs tranchés complets.
- **Références** : `@…` toutes résolues ; liens vers le ch. 3 et les annales vérifiés contre la liste des labels existants (le renvoi au ch. 2 pointe sur la page, sans ancre) ; labels nouveaux uniques dans la matière ; divs équilibrés ; toutes les équations labellisées sont citées.
- **Figures** : 6 SVG relus en image.
- **Non vérifié** : rendu Quarto (pas de Quarto dans l'environnement de Claude) → à contrôler avec `quarto preview`.

---

## 15. Validation et flashcards (étapes 7 et 8)

Validation **déléguée** par Armand (mandat du 21 novembre 2026) : statut `valide` après vérification, puis 23 cartes (`flashcards/05-transmission-frequence-porteuse.yml`) et statut `flashcards`. `python3 scripts/flashcards.py --verifier` : voir le compte rendu de session.
