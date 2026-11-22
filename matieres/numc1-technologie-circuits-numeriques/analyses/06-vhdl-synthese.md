# NUMC1 ch. 6 — Description VHDL et synthèse : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `vhdl` | `sources/numc1/notes/2023-notes-cours-vhdl.pdf` | **officielle** (voir § 5) | p. 1-68 |
| `td1` | `sources/numc1/td/td01-vhdl-machine-etats.pdf` | officielle | p. 1-2 |
| `td1-correction` | `sources/numc1/corriges/td01-vhdl-machine-etats-correction.pdf` | officielle | p. 1-16 (2021-2022) |

Non utilisés : `corriges/td01-vhdl-machine-etats-correction-ancienne-version.pdf` (même contenu, 2020-2021) ; corrigés externes `2023-td01-machine-etats.pdf`, `2023-td-machine-de-moore.pdf`, `2023-td-m-egal-2.pdf` (manuscrits ; les deux derniers portent sur des exercices sans énoncé dans les sources).

## 2. Contenu repris

Diapositives « Le VHDL pour la synthèse » : principes (p. 4-6), entités (p. 7-11), architectures, processus, équivalences, hiérarchie, processus synchrones (p. 12-20), types, `STD_LOGIC_VECTOR`, `SIGNED`/`UNSIGNED`, conversions (p. 21-34), exemples d'addition et de multiplication (p. 35-46, en extraits), `INTEGER` (p. 47-52), généricité, paquetages, fonctions, attributs (p. 53-67), VHDL synthétisable (p. 68). TD 1 et sa correction en entier (entité, 3 processus, 1 processus, chronogramme, *testbench*).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-vhdl-mux-e4` | multiplexeur implicite : E0, E2, E3, E4 (p. 16-17) | E0, E1, E2, E3 |
| `av-vhdl-clock-clk` | `CLOCK` dans la liste, `CLK` dans le test (p. 19-20) | un seul nom |
| `av-vhdl-intervalles` | bornes de `UNSIGNED`/`SIGNED` en $2^{MSB}$ (p. 31) | $n = \text{msb} + 1$ bits : $[0, 2^n-1]$, $[-2^{n-1}, 2^{n-1}-1]$ |
| `av-vhdl-conversion-valeurs` | "10000001" = 128 et −63 (p. 33, 50) | 129 et −127 |
| `av-vhdl-largeur-produit` | produit sur $P \times Q$ bits (p. 40) | $P + Q$ bits |
| `av-vhdl-coquilles-code` | « ; » manquant (p. 36), `INTEGER = 73` (p. 47), `VARIABLE DEST1 := …` (p. 33, 50) | syntaxe corrigée |
| `av-td1-etats-non-visites` | chronogramme et *testbench* de la correction ne visitent pas STOP (ni PLAY_BWD pour le *testbench*) | séquence complète proposée, figure et *testbench* complétés |
| `av-td1-tb-composant` | `component fsm_v2` mais `uut: fsm` (p. 14-15) | même nom `fsm` |

## 4. Corrections de forme (sans bloc)

- Correction du TD : apostrophes typographiques dans le code (`‘1'`, `‘0’`) → `'1'`, `'0'` ; « dilacération » → « déclaration » ; « simpli er », « spéci é » (ligatures perdues) rétablis.
- *Testbench* : `CLOCK_period` et `clock_period` unifiés (`clock_period` ; le VHDL ne distingue pas la casse).
- Diapositives : « Les fonctions … traitement récurants » → « récurrents » ; « contient contient » → « contient ».

## 5. Choix par défaut

- **Nature de la source `vhdl`** : l'inventaire l'a rangée en `notes/` comme « notes externes » d'un ancien élève, mais le fichier est le diaporama de B. Le Gal (« EN201 : Le VHDL pour la synthèse », 2022-2023), sans annotation manuscrite. Il est traité comme le support FPGA : nature `officielle`, version d'une année antérieure fournie par un ancien élève. Le fichier n'est ni renommé ni déplacé ; la fiche matière et l'inventaire sont mis à jour. **À confirmer par Armand.**
- Diapositive animée `STD_LOGIC_VECTOR` (p. 23-26) : extraits reproduits, analyse des tailles en *Complément* (F, G, H) ; la p. 25 elle-même corrige `F` en `(3 DOWNTO 0)`.
- Code : extraits courts, indentation homogénéisée ; les « … » de la correction conservés.
- Figures : F1 `06-fsm-diagramme` **réécrite** dans cette session (matplotlib, une flèche orientée par transition, priorité dans `pause` en gris) ; F2 `06-chronogramme-testbench` (séquence complétée, *Complément*).
- *Testbench* complété (initialisation des entrées, visite de tous les états, suggestion d'`assert`) : proposition de Claude, en *Complément*.

## 6. Vérification

- Transitions du diagramme comparées au processus d'état futur de la correction (p. 7) ; table des sorties comparée au processus de sorties (p. 8) et aux affectations concurrentes (p. 10).
- $10000001_2$ : 129 (non signé), −127 (complément à 2).

## 7. Validation

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` (25 cartes).
