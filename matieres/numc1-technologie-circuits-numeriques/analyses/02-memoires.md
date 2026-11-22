# NUMC1 ch. 2 — Mémoires : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `memoires` | `sources/numc1/support/memoires-2024.pdf` | officielle | p. 1-10 (tout ; 2 diapositives par page, diapositives 2-20) |
| `td-eeprom` | `sources/numc1/td/tcin-td01-propagation-cmos-eeprom.pdf` | officielle | p. 1-2 (TD « Les mémoires numériques non volatiles », en-tête « TD3 ») |

Aucune note de cours ni corrigé pour ce chapitre. Le TD, prévu au chapitre 1 par l'inventaire, porte sur les mémoires (ajustement mineur déjà signalé au rapport du chapitre 1). Son nom de fichier (« propagation-cmos-eeprom ») vient de l'inventaire et n'est pas modifié.

## 2. Contenu repris

Toutes les diapositives : classification (p. 1), architecture matricielle, RAM/SAM, lignes de bit simples et différentielles, chronogramme de lecture (p. 2-3), SRAM 6T et DRAM 1T (p. 4), SRAM vs DRAM (p. 5), grille flottante (p. 5), flash NOR/NAND, MLC (p. 6), PROM à NVRAM (p. 6), SSD, disque dur, bandes magnétiques (p. 7-8), PCRAM, RRAM, MRAM (p. 8-9), plan densité-prix et tableau bilan (p. 10, lus sur un aperçu à 150 dpi). Les images (structures de condensateurs DRAM, *layout* SRAM, photos) sont décrites en texte.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-endurance-flash` | endurance flash : 10k-100k (p. 6), ~1M pour le SSD (p. 7), $10^4$ (p. 10) | retenir $10^4$-$10^5$ par cellule ; ~1M cité tel quel pour le SSD |
| `av-td-eeprom-taille` | TD : « mémoire 24 bits » (méthode) mais 12 bits à la question 3 | travailler sur 12 bits ; « 24 bits » = reste d'une ancienne version |

## 4. Corrections de forme (sans bloc)

- p. 9 : « filament ionique de fable résistance » → « faible ».
- p. 5 : « rafraichissement » → « rafraîchissement ».

## 5. Choix par défaut

- Plan : ordre du support ; les deux tableaux (SRAM/DRAM, NOR/NAND) mis en forme à partir de listes.
- Interprétation du chronogramme DRAM (RAS, CAS, $t_{RCD}$, CL, DDR) en *Complément* : le support ne l'explique pas.
- *Compléments* : volatilité, bistable SRAM, rafraîchissement et lecture destructive DRAM, HEI et effet tunnel, origine des noms NOR/NAND, mémoires à résistance.
- Figures : F1 `02-colonnes-nand-nor` et F2 `02-matrice-td-nand` (SVG écrits à la main, scripts Python sans dépendance), solutions du TD ; vérifiées contre la table de l'énoncé (transistor dessiné = cellule non programmée = 1 en NAND, = 0 en NOR).
- TD : solutions rédigées par Claude (*Complément*), aucun corrigé ; décodeur NOR décrit en texte (pas de figure) ; renvoi à l'annale 2016-2017 (matrice NAND).
- Tableau bilan (p. 10) : valeurs relues à 150 dpi ; endurance SRAM/DRAM/disque $> 10^{15}$, RRAM $10^5$.

## 6. Vérification

- Diapositives toutes reprises ; tableau p. 10 relu cellule par cellule.
- Matrice NAND : D2 = 1 seulement à l'adresse 2, D1 à l'adresse 0, D0 aux adresses 0 et 3 : conforme à la table et à la figure.
- Labels uniques dans la matière (contrôle par script sur tous les `.qmd` de NUMC1).

## 7. Validation

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` (22 cartes).
