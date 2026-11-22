# TS227 — Chapitre 6 — Rapport d'analyse des sources

> Étapes 2 à 8 du workflow (`CONTEXTE_PROJET.md`, section 11), enchaînées le 21 novembre 2026 sur mandat d'Armand (« continue jusqu'à avoir fait tous les cours ») : **validation déléguée** à Claude, blocs *À vérifier* tranchés par Claude.
> Chapitre : *Modulation et démodulation numériques* (avec la conclusion du cours, chapitre 7 du poly). Fichier : `cours/06-modulation-demodulation-numeriques.qmd`. Statut : `flashcards`.
> Compte rendu de session : `session-2026-11-21.md`.

---

## 0. Résumé

- Support : **p. 158 à 177** (diapositives 139 à 158/161) pour le chapitre 6, **p. 178 à 180** pour le chapitre 7 (Conclusion). Pages utiles : 160-162, 164-170, 172-177, 179 ; écartées : 158, 159, 163, 171, 178 (plans), 180 (« Contact : Romain Tajan — THE END »).
- **Notes d'Armand** : rien sur ce chapitre. **Notes externes 2023** : seule la **p. 16** (décision au plus proche voisin sur une QPSK) concerne ce chapitre ; les p. 14-15 (filtre adapté, filtres de Nyquist avec symboles complexes) relèvent des chapitres 2 et 4 et ne sont pas reprises ici.
- **Chapitre 7 intégré** en fin de chapitre (`sec-conclusion-cours`) : une seule diapositive de contenu (p. 179), qui ne justifie pas un chapitre ; aucune page `07-…` créée, la fiche matière l'indique.
- **Efficacité spectrale** : définie au chapitre 2 (décision du 2026-10-07) ; la section `sec-efficacite-spectrale-modulations` y renvoie et reprend la figure de la p. 177.
- 3 blocs *À vérifier*, **tous tranchés** (dont la coquille connue de la M-PSK, `CONTEXTE_PROJET.md` § 18.4).
- 5 figures matplotlib. 27 flashcards.

---

## 1. Inventaire des sources

| id | Fichier | Nature | Pages utilisées | Remarque |
|---|---|---|---|---|
| `poly` | `sources/ts227/support/poly_ts227.pdf` | officielle | 158-180 | version du 9 octobre 2025 |
| `notes-2023` | `sources/ts227/notes/2023-notes-cours.pdf` | externe | 16 | décision au plus proche voisin |
| — | `sources/ts227/tp/tp01-modulation-psk.pdf` | officielle | — | TP M-PSK (phase 2), cité dans la section des exercices |
| — | `sources/ts227/support/ts205-ofdm.pdf` | officielle | — | énoncé de TP OFDM d'un autre module (TS205, 2019/2020) : **non rattaché** (aucun contenu OFDM dans le poly) |

---

## 2. Plan du support

| Partie | Pages | Utiles |
|---|---|---|
| Introduction | 158-162 | 160 (degrés de liberté, définition), 161 ($s_l$), 162 (cas complexe, $r_n$) |
| Les différentes modulations | 163-170 | 164 (familles), 165 (symbole, $s(t)$), 166 (ASK), 167 (PSK), 168 (APK), 169 (QAM), 170 (FSK) |
| Performances | 171-177 | 172 (formules $P_b$), 173-176 (courbes), 177 (efficacité spectrale) |
| Conclusion (ch. 7) | 178-180 | 179 |

**Numérotation** : la coquille connue « p. 153 » de `CONTEXTE_PROJET.md` § 18.4 est citée par son **numéro de diapositive** (153/161) ; c'est la **p. 172 du PDF**, numérotation retenue dans Bristol (`conventions.md` § 3.1).

---

## 3. Contenu présent uniquement dans les notes externes

1. Constellation reçue d'une QPSK, $\pm\frac12 R_g(0)\frac{\sqrt2}{2}$ sur chaque voie, et décision « du plus proche voisin » (p. 16) → bloc `.notes-externes` en `sec-recepteur-complexe`.

---

## 4. Figures

| Figure | Fichier | Label | Source |
|---|---|---|---|
| Constellations (4-ASK, BPSK, QPSK, 8-PSK, 8-APK, 4-QAM, 16-QAM, 4-FSK) | `06-constellations.py` | `fig-constellations` | p. 166-170 |
| $P_b$ M-PSK | `06-pb-mpsk.py` | `fig-pb-mpsk` | p. 174 |
| $P_b$ M-QAM | `06-pb-mqam.py` | `fig-pb-mqam` | p. 173 |
| Comparaison M = 4, M = 8 | `06-pb-comparaison.py` | `fig-pb-comparaison` | p. 175-176 |
| Efficacité spectrale | `06-efficacite-spectrale.py` | `fig-efficacite-spectrale` | p. 177 |

Toutes les courbes sont **recalculées** (aucune donnée du support réutilisée), puis comparées à l'image du support : accord visuel (BPSK = QPSK, $8 \cdot 10^{-2}$ à 0 dB ; 8-PSK à $10^{-8}$ vers 15,4 dB ; 4-PAM à $10^{-8}$ vers 15,9 dB ; 16-QAM à $10^{-8}$ vers 15,8 dB ; points d'efficacité 6,8 / 6,8 / 10,0 / 10,5 / 14,8 dB).

---

## 5. Incohérences et coquilles — blocs *À vérifier*

| Bloc | Source | Problème | Décision |
|---|---|---|---|
| `av-exponentielle-porteuse-temps` | p. 160 | « fonction sinusoïdale $e^{j2\pi f_c}$ » : variable $t$ manquante | $e^{j2\pi f_c t}$ |
| `av-pb-mpsk-approximation` | p. 172 (diapo 153) | $2Q(\sqrt{2\log_2 M\sin^2(\pi/M)E_b/N_0})$ donné comme $P_b$ : c'est une approximation de $P_s$ pour $M \geq 4$ ; faux d'un facteur 2 pour $M = 2$ ; contredit les courbes p. 174 | $P_s \simeq$ cette expression ($M \geq 4$), $P_b \simeq P_s/\log_2 M$ (Gray), BPSK/QPSK $Q(\sqrt{2E_b/N_0})$ |
| `av-pb-mfsk` | p. 172 | $P_b = 2Q(\sqrt{E_b/N_0})$ : indépendant de $M$, double de la 2-FSK cohérente orthogonale | $Q(\sqrt{E_b/N_0})$ pour $M = 2$ ; $P_b \leq \frac M2 Q(\sqrt{\log_2 M\, E_b/N_0})$ |

Tous tranchés : **Décision** « proposition retenue, validation déléguée par Armand (2026-11-21) ». Les propositions de `av-pb-mpsk-approximation` et `av-pb-mfsk` viennent des résultats classiques de Proakis (ouvrage cité par le support), présentés comme propositions ; pour la M-PSK, elles sont confirmées par les courbes du support.

---

## 6. Points relevés sans bloc (pas d'erreur)

- p. 165 : « $A_n$ et $\phi_n$ … généralement indépendantes » : faux pour la QAM, mais le support dit « généralement » → complément.
- p. 167 et 169 : la QPSK et la 4-QAM ont deux étiquetages de Gray différents → complément (sans effet sur les performances).
- p. 161 : $k \in K$ au lieu de $\mathbb{Z}$ → complément (ensemble des indices).
- p. 162 : « canal à bande passante infinie » au lieu du canal passe-bande du ch. 5 → complément (dans les deux cas, pas de déformation).
- p. 172 : la QAM n'a pas de formule alors que ses courbes sont tracées (p. 173) → formule usuelle des QAM carrées en complément ; 8-QAM et 32-QAM (non carrées) non redessinées.
- p. 177 : seconde courbe en tirets non légendée → non reproduite, signalé dans la légende.
- p. 168 : rayons de la 8-APK non donnés → choisis (1 et 2), signalé dans la légende.

---

## 7. Compléments ajoutés

C1 $K$ et lien avec l'association bits → symboles du ch. 2 ; C2 renvois cas complexe (Nyquist, filtre adapté, modèle $R_n$) ; C3 optimalité du plus proche voisin, médiatrices ; C4 origine de @eq-signal-module, dépendance $A_n$/$\phi_n$, Gray ; C5 ASK sur la voie I ; C6 géométrie de la PSK, distance $2\sin(\pi/M)$, enveloppe constante ; C7 lecture de l'étiquetage 16-QAM (deux $\sqrt M$-ASK), QPSK = 4-QAM ; C8 FSK : bande croissante avec $M$, orthogonalité ; C9 lien ASK ↔ ch. 4 ; C10 formule QAM carrée ; C11 lecture des courbes ; C12 points d'efficacité ($\eta = \log_2 M$), capacité de Shannon $(2^\eta - 1)/\eta$, $-1{,}6$ dB ; C13 arbitrages de conception.

---

## 8. Plan retenu

Introduction (définition, cas complexe et récepteur) → Familles (ASK, PSK, APK, QAM, FSK) → Performances ($P_b$, courbes) → Efficacité spectrale → Conclusion du cours (ch. 7) → Exercices, annales et TP → À retenir.

---

## 9. Choix appliqués par défaut

1. Chapitre 7 du poly intégré en section finale du chapitre 6 (une diapositive ; ni nouveau fichier, ni nouvelle entrée de barre latérale).
2. Une seule figure de constellations (8 panneaux) au lieu de cinq figures du support.
3. Formules corrigées affichées dans le texte, formules d'origine citées dans le texte et dans les blocs tranchés.
4. Courbes 8-QAM, 32-QAM non redessinées (constellations non précisées) ; 64-QAM ajoutée à la figure QAM (présente sur la figure d'efficacité).
5. TP 1 (M-PSK) seulement signalé (phase 2). `ts205-ofdm.pdf` non rattaché.
6. Les pages d'annales 2018-2019 et 2019-2020 disent encore « chapitre 6 pas encore rédigé » : non modifiées (hors périmètre), à mettre à jour.

---

## 10. Corrections orthographiques sans bloc

| Source | Original | Corrigé |
|---|---|---|
| p. 160 | « degrés de libertés » | « degrés de liberté » |
| p. 165 | « Quelque soit » | « Quel que soit » |
| p. 167 | « la phase aléatoire émis » | « émise » |
| p. 168 | « un ensemble de valeurs discrète » | « discrètes » |
| p. 162 | « vis à vis » | « vis-à-vis » |

---

## 11. Vérification (étape 6)

- **Exhaustivité** : p. 158-180 relues en image (162, 165-170, 172-177, 179) et en texte ; tout repris. Notes externes p. 16 reprises.
- **Formules** : compilées sans erreur (voir rapport du ch. 5, même passe : 763 formules) ; recalculs : $P_b$ ASK = ch. 4 ; $P_s$ PSK et cas $M = 2$ ; borne FSK et $M = 2$ ; QAM carrée pour $M = 4$ ($Q(\sqrt{2E_b/N_0})$) et $M = 16$ ($\frac34 Q(\sqrt{0{,}8\,E_b/N_0})$, égale à la 4-ASK) ; $E_b/N_0$ à $P_b = 10^{-3}$ ; limite de Shannon $\ln 2 = -1{,}59$ dB ; écarts en dB de la lecture des courbes.
- **Références et labels** : comme au ch. 5 ; liens vers les ch. 2, 4, 5 et les annales vérifiés.
- **Non vérifié** : rendu Quarto.

---

## 12. Validation et flashcards

Validation **déléguée** (mandat du 21 novembre 2026) : statut `valide`, puis 27 cartes (`flashcards/06-modulation-demodulation-numeriques.yml`), statut `flashcards`.
