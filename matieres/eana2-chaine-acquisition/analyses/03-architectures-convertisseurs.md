# EANA2 ch. 3 — Architectures des convertisseurs : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 menées sur mandat d'Armand (19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation. Rédaction par une session précédente (interrompue), relue et vérifiée dans cette session.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `can` | `sources/eana2/support/cours-conversion-analogique-numerique-rivet.pdf` | officielle | p. 69-149 (partie 4) |
| — | `sources/eana2/support/ressources/adc-survey-murmann.zip`, `lien-video-adc-basics.txt` | officielle | citées seulement (p. 70-71, 143) ; archive et vidéo non exploitées |

## 2. Contenu repris

- p. 70-72 : relevé de Murmann, vidéos, panorama des architectures.
- p. 74-90 : CNA (1 bit, chaîne de résistances, pondéré, R-2R, capacitif, segmenté, entièrement décodé, sigma-delta, synthèse, concepts de circuit, projet HERMES).
- p. 92-98 : « toute mesure est une comparaison », Flash, exemple 2 bits, difficultés, bilan, Flash à deux niveaux.
- p. 100-104 : simple rampe, double rampe, bilan, travaux de recherche de l'enseignant (interface MEMS, 1,04 µW).
- p. 106-116 : pipeline (sous-gammes, concept, schéma, exemple 12 bits 10 GS/s, bilan).
- p. 118-124 : SAR (principe, recherche dichotomique, $N$ cycles, exemple, bilan).
- p. 126-130 : suréchantillonnage, OSR, mise en forme du bruit, sigma-delta (spectre commercial, exemple 32 bits), bilan.
- p. 132-136 : entrelacement (principe, four à pizza, avantages et désappariements, raies, étalonnage, randomisation).
- p. 138-147 : tableau comparatif, plan SNDR / cadence, applications, FoM, graphiques d'énergie, d'ouverture et de $FoM_S$.
- p. 148-149 : limites de performance (repris au chapitre 2), conclusion.

Pages non citées : intercalaires (p. 69, 73, 91, 99, 105, 117, 125, 131, 137), p. 140 (photos de conférence IEEE ICSICT 2024, sans contenu technique), p. 150 (page de fin).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-cna-capacitif-signe` | p. 79 : $V_{out} = \frac{1/jC\omega}{1/j2C\omega}V_{ref}$ sans signe moins, alors que le schéma indique une sortie négative | $V_{out} = -2V_{ref}$ (montage inverseur) |
| `av-gain-flash-deux-niveaux` | p. 97 : amplificateur de résidu « ×2^N » | ×$2^{N/2}$ (cohérent avec le pipeline p. 114, ×$2^k$) |
| `av-pipeline-bits-par-etage` | p. 106 : « *Up to 1 bit per stage* » alors que p. 106 et 114 montrent des étages de $k$ bits | « de $k$ bits jusqu'à un seul bit par étage » |
| `av-osr-definition` | p. 127 : $OSR = f_s/2f_0$ incompatible avec les graduations « $f_0/2$ » et « $f_s/2 = OSR\cdot f_0/2$ » | formule gardée, $f_0$ = fréquence maximale du signal utile ; bord de bande en $f_0$, $f_s/2 = OSR\cdot f_0$ |

Les quatre : proposition retenue, validation déléguée par Armand (2026-11-19).

## 4. Corrections de forme

- p. 76 : CNA pondéré, « 8.75V » et « 9.375 max. » : les deux valeurs sont reprises et expliquées (code 1110 et code 1111) en *Complément*, sans bloc.
- p. 117 : « *Successive Approximate* » → approximations successives.

## 5. Choix par défaut

- Ordre du support conservé (CNA puis CAN), tableau comparatif p. 138 repris en tableau (@tbl-comparaison-architectures).
- *Complément* : monotonie et coût du CNA à chaîne ; vérification de l'exemple pondéré ; fonctionnement du R-2R (@eq-r2r) ; code thermomètre et comparateur de dépassement ; disparition de $R_1C_1$ en double rampe ; gain du suréchantillonnage (3 dB et 9 dB par doublement) ; lecture des FoM ; explication usuelle de la décroissance de $FoM_S$ (question « *Why?* » du support, p. 147, sans réponse dans la source) ; trois exercices.
- Figures : double rampe (F1, recalculée) ; recherche SAR 3 bits pour $V_{in} = 0{,}70\,V_{ref}$ (F2, valeur choisie par Claude) ; DSP du bruit de quantification avec et sans mise en forme, $OSR = 8$ (F3, Complément). Les schémas de circuits (chaîne, R-2R, Flash, pipeline, entrelacement) sont décrits en texte : leur redessin est laissé pour une session ultérieure (voir compte rendu), ils ne portent pas d'information absente du texte.
- Graphiques de Murmann (p. 139-147) : décrits avec leurs valeurs lisibles (enveloppe $0{,}27$ pJ $+ 0{,}188$ aJ$\cdot 4^{ENOB}$, $FoM_S = 185$ dB, $FoM_W = 5$ fJ, gigue 67 fs et 1000 fs, −10 dB/décade), non reproduits.

## 6. Vérification (étape 6)

- Recalculs : pondéré 9,375 V et 8,75 V ; R-2R (exercice 0,625 mA, pas 62,5 µA, pleine échelle 0,9375 mA) ; Flash 2 bits ($D_{out} = 10$) ; 256 et 32 comparateurs ; double rampe (1,25 V, 1 mV) ; $V_{RMS}$ suréchantillonné $\sqrt{10/24} = 0{,}645$ ; F3 : bruit en bande $1/OSR = 12{,}5$ % (−9 dB) et $\pi^2/(3\,OSR^3) = 0{,}64$ % (−22 dB) ; FoM (98 fJ/pas, 159 dB).
- Formules des p. 79, 97, 106, 126, 127, 142 relues sur le texte extrait du PDF.

## 7. Validation et flashcards (étapes 7-8)

Validé le 19 novembre 2026 sur délégation d'Armand. 27 flashcards générées (`flashcards/03-architectures-convertisseurs.yml`). Statut : `flashcards`.
