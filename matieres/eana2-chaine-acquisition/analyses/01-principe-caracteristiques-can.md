# EANA2 ch. 1 — Principe et caractéristiques de la conversion analogique-numérique : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 menées sur mandat d'Armand (19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation. Rédaction du chapitre par une session précédente (interrompue), relue et vérifiée dans cette session.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `can` | `sources/eana2/support/cours-conversion-analogique-numerique-rivet.pdf` | officielle | p. 1-53 (parties 1 et 2) |

Aucune note d'Armand, aucune note externe, aucun TD pour la partie conversion.

## 2. Contenu repris

- p. 2-3 : objectifs de la matière (trois parties), quatre questions directrices, évaluation (1 h 20 sans document).
- p. 6, 9-12 : monde analogique, transducteurs, capteurs, exemple de la photocellule CdS (p. 10), chaîne capteur → CAN → logiciel.
- p. 13-20 : repères historiques (CNA hydraulique ottoman, Rainey 1921, DATRAC 1954, HS-810, AD562, ADC-12U, surfaces en 65 nm et 7 nm).
- p. 22-28 : discrétisation du temps et de l'amplitude, structure S&H + quantificateur, choix de $T_s$ et $q$, plage de conversion.
- p. 30-31, 53 : Shannon-Nyquist, CD audio, repliement.
- p. 32-46 : résolution, dynamique, quantum, $V_{ref}$, $V_{LSB}$, $\Delta V$, $V_{FSR}$, exemple 011, caractéristique idéale, erreur sans et avec décalage de $V_{LSB}/2$.
- p. 47 : autres grandeurs (bande passante, puissance, temps de conversion, cadence, erreurs).
- p. 48-52 : simulation MATLAB (0,25 GHz échantillonnée à 2 GHz), SNR, SNDR, ENOB, SFDR.

Pages sans contenu propre (non citées) : p. 1 (titre), 4-5, 21, 29 (intercalaires de parties), 7-8 (illustrations « *The Matrix* » : le monde réel analogique relié au système numérique par des convertisseurs ; idée reprise dans l'introduction), 35 (zoom sur un signal échantillonné et quantifié, $V_{FSR}$ et $q$ : illustration de @def-vlsb), 43 (même diapositive que p. 44, étape d'animation).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-photocellule-constante-temps` | p. 10 : « tRC ~ 20-80 µS ; fRC ~ 10-50 kHz » avec $R$ = 50-200 kΩ et $C$ = 20 pF | $t_{RC} \approx 2$-$8$ µs et $f_{RC} \approx 20$-$80$ kHz (recalcul ; facteur 10 sur le temps dans le support). Proposition retenue, validation déléguée par Armand (2026-11-19) |

## 4. Corrections de forme

- p. 10 : « kW » (extraction du symbole Ω) lu « kΩ » ; « uS » → µs.
- Termes anglais conservés en italique quand le cours les emploie (*sampling*, *aliasing*, *Sample and Hold*).

## 5. Choix par défaut

- Plan : contexte, discrétisation, échantillonnage, quantification, autres grandeurs, métriques dynamiques ; le repliement (p. 53, fin de partie 2) est rapproché de Shannon (p. 31).
- Notation $\Ts$ (macro commune) pour la période d'échantillonnage, $f_{sampling}$ et $f_{samp}$ conservés comme dans le support.
- Bit de poids fort noté $D_0$ (convention du support, p. 33).
- *Complément* : absence de support pour le conditionnement analogique (signalée) ; spectre périodique et filtre anti-repliement ; cohérence de @eq-quantum et @eq-vlsb ; démonstration de $SNR = 6{,}02N + 1{,}76$ dB ; trois exercices d'application (pas de TD de conversion).
- Figures (matplotlib, SVG) : repliement (F1, recalculée, $f_{samp} = 1{,}2 f_{in}$) ; caractéristique idéale 3 bits sans et avec décalage (F2, redessinée) ; spectre d'une sinusoïde quantifiée sur 6 bits (F3, simulation de Claude, FFT 4096 points, 131 périodes). Les copies d'écran MATLAB du support (p. 48-51) ne sont pas reproduites : F3 les remplace.
- Les diapositives historiques sont résumées en une liste (portraits et photos non reproduits).

## 6. Manques signalés

- **Conditionnement analogique du signal** (première partie annoncée p. 2) : aucun support dans l'archive. Signalé dans le cours (*Complément*, @sec-objectifs-can) et dans le compte rendu de session.

## 7. Vérification (étape 6)

- Toutes les diapositives p. 1-53 reprises ou justifiées (§ 2).
- Recalculs : $t_{RC}$ et $f_{RC}$ (bloc tranché) ; exemple 011 (0,375 V par les deux formules) ; $q^2/12$, $\frac32 2^{2N}$, 6,02 et 1,76 dB ; SNR idéaux 49,9 / 62,0 / 74,0 dB pour 8 / 10 / 12 bits ; exercices ($V_{LSB} = 4{,}9$ mV ; ENOB $= 10{,}0$ bits ; repliement de 30 kHz en 14,1 kHz à 44,1 kHz) ; F3 : SNDR 37,7 dB ≈ $6{,}02 \times 6 + 1{,}76$.
- Bornes de l'erreur (p. 44-45) vérifiées sur les diapositives ; reprises en détail au chapitre 2.
- Labels uniques dans la matière ; renvois vers le chapitre 2 explicites.
- Rendu Quarto non lancé (Quarto absent du poste de travail de la session) : à vérifier au prochain rendu.

## 8. Validation et flashcards (étapes 7-8)

Validé le 19 novembre 2026 sur délégation d'Armand. 27 flashcards (`flashcards/01-principe-caracteristiques-can.yml`), générées par la session précédente, relues : conformes (`scripts/flashcards.py --verifier` sans erreur). Statut : `flashcards`.
