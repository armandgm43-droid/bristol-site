# EANA2 ch. 5 — Bruit des composants, rapport signal à bruit et facteur de bruit : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 menées sur mandat d'Armand (19 novembre 2026) ; bloc *À vérifier* tranché par Claude sur délégation. Rédaction par une session précédente (interrompue), relue, complétée (une figure) et vérifiée dans cette session.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `bruit` | `sources/eana2/support/cours-initiation-bruit-taris.pdf` | officielle | p. 30-44 |
| `td-bruit` | `sources/eana2/td/td-bruit.pdf` | officielle | p. 1-4 (sans corrigé) |
| — | `sources/eana2/tp/tp-bruit.pdf` | officielle | non traité (TP sous TINA, hors mandat) |

## 2. Contenu repris

- p. 31-38 : modèles de bruit (résistance, diode, application p. 33, bipolaire, MOS, AOP avec l'exemple OPA227, synthèse « à retenir »).
- p. 40-43 : SNR, facteur de bruit, amplificateur bruyant, mise en cascade et formule de Friis.
- p. 44 : volumes horaires (TD 1 h 20, TP 2 h 50 sous TINA).
- TD : exercice 1 (source commune, charges résistive et active), exercice 2 (miroir de courant, deux cas chiffrés), exercice 3 (amplificateur à AOP), rappel des modèles (p. 4).

Pages non citées : p. 30, 39 (sommaires).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-bruit-base-notation` | p. 34 : « $\overline{i_{rbb}^2}(f) = 2qI_B$ » (indice de la résistance d'accès sur le bruit de grenaille de base) | $\overline{i_b^2}(f) = 2qI_B$. Proposition retenue, validation déléguée par Armand (2026-11-19) |

## 4. Corrections de forme

- TD : « Expimer » → « Exprimer » ; « Opérationel » → « Opérationnel » ; « tension bruit » → « tension de bruit » ; « Quels sont les conditions » → « Quelles sont les conditions ».

## 5. Choix par défaut

- Les exercices du TD sont rattachés à ce chapitre (modèles de composants) et rédigés dans le chapitre, comme le prévoyait la rédaction précédente ; pas de page `td/` créée (hors mandat de cette session).
- Solutions du TD rédigées par Claude (*Complément*), $r_{ds}$ négligée sauf mention ; question 4 de l'exercice 3 : le bruit $e_n$ de l'AOP est gardé dans l'expression (seuls les générateurs de courant sont négligés par l'énoncé), puis négligé à la question 6 comme le demande l'énoncé.
- Exercice 2 : les $g_m$ de l'énoncé ne suivent pas la loi quadratique (rapports 4 et 40 au lieu de 5 et 50) ; valeurs utilisées telles quelles, remarque dans la solution (pas une erreur bloquante : données d'énoncé).
- Exercice 3, question 6 : $B_{noise} = \frac{\pi}{2} \times 1$ MHz (« type ordre 1 » de l'énoncé) ; le résultat avec 1 MHz brut est donné en regard.
- *Complément* : équivalence Thévenin-Norton des modèles de résistance ; passage au générateur de base du bipolaire ($2kT/g_m$) ; $\gamma = 2/3$ et bruit en $1/f$ du MOS ; racines de DSP de l'OPA227 ; lecture du facteur de bruit ; hypothèse $N_{in2} = N_{in3} = N_{in}$ de Friis ; exemple d'ordre des étages.
- Figures : contributions au bruit de l'inverseur (F1, calcul de Claude) ; **ajout dans cette session** : chaîne de trois étages de Friis (`05-friis-chaine.py/.svg`, redessinée d'après p. 43). Les schémas petits signaux bruités (p. 31-36) et les figures du TD sont décrits en texte.

## 6. Vérification (étape 6)

- Recalculs : résistance 10 kΩ, 10 MHz (40,7 µV) ; OPA227 ($\sqrt{9 \times 10^{-18}} = 3$ nV/√Hz, $\sqrt{6{,}4 \times 10^{-25}} = 0{,}8$ pA/√Hz) ; $\sqrt{4kT \cdot 1\,\mathrm{k\Omega}} = 4{,}07$ nV/√Hz ; facteur de bruit de l'amplificateur (SNR$_{in}$/SNR$_{out}$) ; Friis à partir de $N_{out}$ ; exemple (2,9 soit 4,6 dB ; 10,1 soit 10,0 dB) ; TD 1 (dérivations) ; TD 2 ($I_0$ = 5 et 0,5 mA, $I_1$ = 25 mA, $Y$ = 0,833 et 0,980, $K_{miroir}$ = 2,33 et 12,52, $\overline{i_{out}^2}$ = 7,7 × 10⁻²² et 4,1 × 10⁻²¹ A²/Hz, rapport 5,4) ; TD 3 ($1{,}67 \times 10^{-13}$ V²/Hz, $2{,}63 \times 10^{-7}$ V², 513 µV, SNR 42,8 dB ou 44,8 dB sans $\pi/2$).
- Formules p. 34, 38, 41-43 relues sur le texte extrait ; énoncé du TD relu.

## 7. Validation et flashcards (étapes 7-8)

Validé le 19 novembre 2026 sur délégation d'Armand. 21 flashcards générées (`flashcards/05-bruit-composants-facteur-bruit.yml`). Statut : `flashcards`.
