# NUMC1 ch. 5 — Circuits FPGA : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `fpga` | `sources/numc1/support/circuits-fpga-le-gal.pdf` | officielle | p. 1-110 (version 2022-2023, fournie par un ancien élève) |
| `td3` | `sources/numc1/td/td03-vhdl-placement-routage.pdf` | officielle | p. 1-4 |
| `td4` | `sources/numc1/td/td04-vhdl-synthese-additionneur-fpga.pdf` | officielle | p. 1-5 |
| `corrige-2023-td4` | `sources/numc1/corriges/2023-td04-synthese-additionneur-fpga.pdf` | externe | p. 1-3 |

Non exploité en détail : `corriges/2023-td03-vhdl-placement-routage.pdf` (manuscrit, schémas de placement-routage : questions 4 à 6 sans réponse unique).

## 2. Contenu repris

Introduction et classification (p. 3-22), architecture : îlots, LUT, cas d'étude, taille des LUT, interconnexions, CLB, ALM (p. 22-53), blocs DSP et RAM (p. 54-67), configuration et reconfiguration partielle (p. 70-80), fabricants (p. 81-90), flot et VHDL (p. 91-99), SoPC (p. 100-110). Les nombreuses diapositives faites d'extraits de documentation en anglais (datasheets Xilinx/Altera, p. 40, 49-53, 57-65, 76-80, 83-90) sont résumées en quelques phrases ; les graphiques (p. 14, 16-21, 56, 58) sont décrits sans être redessinés.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-antifusible-densite` | densité « faible » (p. 10) vs « extrêmement intégré » (chapitre 3) | pas la même grandeur : garder les deux, chacune avec son sens |
| `av-architecture-xilinx` | Xilinx cité en îlots (p. 25) et en hiérarchique (p. 41) ; titre p. 25 recopié | îlots pour Xilinx, hiérarchie du routage ; hiérarchique pour Altera et Lattice |
| `av-lut-init-beb8` | table du cas d'étude et `INIT = x"BEB8"` incohérents avec $O = E_3E_1 + E_2E_0 + E_1E_0$ | `INIT = x"ECA8"` |
| `av-virtex6-technologie` | Virtex-6 : 0,040 µm/11 niveaux et 0,045 µm/9 niveaux (p. 82) | seconde mention = Spartan-6 vraisemblablement ; garder 0,040 µm |
| `av-vhdl-ams-norme` | VHDL-AMS « IEEE 1076.1999 » (p. 92) | IEEE 1076.1-1999 |

## 4. Corrections de forme (sans bloc)

- Ligatures « ti » perdues dans les diapositives (« Implanta2on », « op;miser », « fonc;on »…) : rétablies.
- p. 82 : « Historique des PFGA » → « FPGA » ; p. 87 : « Zinq » → « Zynq » ; p. 103 : « Xilinx Zinq » → « Zynq ».
- p. 101 : « Les systèmes sur puce programme répond » → « Le système sur puce programmable répond ».
- p. 59 : « Le bloc DSP présent dans les PGA » → « FPGA ».

## 5. Choix par défaut

- Plan : celui du support (p. 3), regroupé en 8 sections.
- Tableaux construits à partir des diapositives p. 9, 10, 15, 82, 102-103.
- Figures : F1 `05-cellule-lut4` (LUT4 + bascule + multiplexeur de sortie ; le multiplexeur est reconstruit, signalé en légende) ; F2 `05-additionneur-mode-arithmetique` (solution du TD 4, question 2-3, vérifiée : $C_{k-1} = 0$ → $A \oplus B$, $AB$ ; $C_{k-1} = 1$ → $\overline{A \oplus B}$, $A + B$).
- *Compléments* : CPLD vs FPGA (routage), méthode de calcul d'`INIT`, volatilité et modes de configuration, JTAG.
- TD 3 : solution des questions 1 à 3 (3 LUT4, 3 LE) par Claude ; questions 4 à 6 laissées aux feuilles fournies ; hypothèse sur les entrées aclr/aload.
- TD 4 : solution complète par Claude ; question 3-4 : **hypothèse** (une LUT2 de plus par bit pour le OU exclusif avec SOUSTRAC, 240 LUT2, 120 octets) — la réponse dépend de la façon de compter cette LUT ; corrigé externe concordant sur 4 et 2 octets, résumé en *Notes externes*.

## 6. Vérification

- `INIT` recalculé par script pour l'équation (`0xECA8`) et pour la table de la diapositive (`0xBEB8`).
- Calculs de capacité : 2 × 16 bits = 4 octets ; 4 × 4 bits = 2 octets ; 96 × 16 bits = 192 octets ; 240 × 4 bits = 120 octets.

## 7. Validation

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` (22 cartes).
