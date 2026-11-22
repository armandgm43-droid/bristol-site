# EANA2 ch. 4 — Bruit en électronique : outils et types de bruit : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 menées sur mandat d'Armand (19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation. Rédaction par une session précédente (interrompue), relue, complétée (une figure) et vérifiée dans cette session.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `bruit` | `sources/eana2/support/cours-initiation-bruit-taris.pdf` | officielle | p. 1-29 |

Diapositives datées du 13 mars 2014 (support 2014 mis à jour, voir l'inventaire). Pas de notes. Le TP (TINA) n'est pas traité (mandat : pas de TP).

## 2. Contenu repris

- p. 4-6 : définition IEEE, caractère aléatoire, moyenne nulle, notion d'aléatoire (résistance et pile).
- p. 8-12 : valeur moyenne, valeur efficace, puissance dissipée, six signaux usuels (p. 11, valeurs lues sur l'image), VQM, loi normale.
- p. 13-19 : DSP, manipulation (|A|² et |A|), somme de sources non corrélées, deux applications (p. 16-17), bande équivalente de bruit, tableau des quatre grandeurs.
- p. 21-29 : bruit thermique (Johnson 1928, $4kTR$, $4kT$ à 300 K), bruit de grenaille ($2qI$), bruit en $1/f$, synthèse bruit blanc / bruit rose.

Pages non citées : p. 1 (titre), 2-3, 7, 20 (sommaires).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-probabilites-gaussienne` | p. 12 : « 40 % de chance que V(t) = 0 » et « 99 % dans ±3 Ueff » | 0,4 est le maximum de la densité (pas une probabilité) ; 99,7 % dans ±3 $U_{eff}$ |
| `av-bande-bruit-ordre-n` | p. 18 : $B_{noise} = \frac{\pi}{2}\frac{f_0}{Q}$ « pour un circuit d'ordre N > 1 » | formule d'un passe-bande résonant du 2e ordre ; sinon calculer $\int|G|^2$ |

Les deux : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

- p. 11 : la question « Lequel dissipe le plus de puissance ? » est sans réponse dans le support ; réponse passée en *Complément* dans cette session (elle était auparavant écrite comme texte du support : reclassement, pas de changement de sens).
- Aucune autre faute de la source corrigée dans ce chapitre.

## 5. Choix par défaut

- Notations du support conservées : $\overline{V_{eff}^2}(f)$ pour la DSP, $\overline{V_{eff}^2}$ pour la VQM, $B_{noise}$.
- *Complément* : sens de la valeur moyenne ; crête à crête ≈ $6U_{eff}$ ; somme des puissances (3 µV + 4 µV → 5 µV) ; démonstration de $B_{noise} = \frac{\pi}{2}f_{-3dB}$ ; pente du bruit en $1/f$ en DSP et en racine de DSP, fréquence de coin ; VQM d'un bruit rose ($k_v\ln(f_2/f_1)$) ; solutions des deux applications du support (p. 16 : lecture graphique approximative, signalée).
- Figures : bande équivalente du RC (F1, recalculée) ; DSP blanc / $1/f$ / somme (F2, fréquence de coin 1 kHz choisie par Claude) ; **ajout dans cette session** : densité de la loi normale avec ±1, 2, 3 $U_{eff}$ (`04-loi-normale.py/.svg`, F3, recalculée avec les valeurs corrigées du bloc tranché).
- Le partiel (annales) est relié depuis les exercices ; aucune page d'annales créée ou modifiée.

## 6. Vérification (étape 6)

- Recalculs : $4kT = 4 \times 1{,}38 \times 10^{-23} \times 300 = 1{,}656 \times 10^{-20}$ J ; valeurs moyennes et efficaces des six signaux ; probabilités gaussiennes 68,27 / 95,45 / 99,73 % ; $1/\sqrt{2\pi} = 0{,}399$ ; Butterworth d'ordre 2 : $B_{noise} = \frac{\pi}{2\sqrt2}f_{-3dB} \approx 1{,}11 f_{-3dB}$ ; application p. 17 ($f_{-3dB} = 1{,}00$ kHz, $B_{noise} = 1572$ Hz, VQM $4 \times 10^{-11}$ puis $6{,}3 \times 10^{-13}$ V², rapport 64) ; application p. 16 (1 µV et 17 µV pour 10 (µV)²/Hz).
- Formules des p. 12, 15, 18, 23, 26, 28 relues sur le texte extrait ; p. 11 et 16 sur image.

## 7. Validation et flashcards (étapes 7-8)

Validé le 19 novembre 2026 sur délégation d'Armand. 21 flashcards générées (`flashcards/04-bruit-outils-types.yml`). Statut : `flashcards`.
