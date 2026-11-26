# AUTO3 — Inventaire des sources

> Mise en place de la matière, 19 octobre 2026 (archive `2A.zip`). Document de travail (`.md`, non rendu par Quarto).
> Sources rangées dans `sources/auto3/` (hors dépôt). Pages = pages du PDF.
> Identification faite sur les métadonnées, la première page et les sommaires des PDF ; les PDF manuscrits ont été lus sur des aperçus basse résolution. La lecture fine se fait à l'analyse de chaque chapitre.

## 1. Identification

| | |
|---|---|
| Code | AUTO3 (EEL7-AUTO3 ; ancien code : AU213) |
| UE | EEL7FE-UEC Automatique et Signal |
| Enseignant | Tudor Bogdan en 2026-2027 (précision d'Armand, 26 novembre 2026) ; support rédigé par Rachid Malti (Université de Bordeaux) |
| Année | 2026-2027 (support en anglais, « Introduction to Optimization », 129 p.) |
| Organisation (version antérieure) | 9 séances de cours et TD intégrés, 1 examen |

## 2. Fichiers

### `support/` — support officiel

| Fichier | Pages | Taille |
|---|---|---|
| `support/cours-1-2-ancienne-version.pdf` | 26 | 4,8 Mo |
| `support/cours-3-4-ancienne-version.pdf` | 35 | 3,6 Mo |
| `support/introduction-optimisation-malti.pdf` | 129 | 3,4 Mo |

### `corriges/` — corrigés et comptes rendus

| Fichier | Pages | Taille |
|---|---|---|
| `corriges/2024-2025-corrige-examen.pdf` | 6 | 4,3 Mo |
| `corriges/2025-2026-corrige-examen.pdf` | 6 | 6,9 Mo |

### `annales/` — sujets d'examen

| Fichier | Pages | Taille |
|---|---|---|
| `annales/2021-2022-partiel.pdf` | 2 | 0,2 Mo |
| `annales/2021-2022-test.pdf` | 4 | 0,1 Mo |
| `annales/2022-2023-partiel.pdf` | 2 | 0,4 Mo |
| `annales/2022-2023-test.pdf` | 3 | 0,2 Mo |
| `annales/2023-2024-test.pdf` | 12 | 0,2 Mo |

## 3. Plan proposé

Plan tiré de l'« Outline » du support 2026-2027 (`slides`).

1. **Introduction et rappels mathématiques** — motivation, exemples ; fonctions, vocabulaire, convexité
2. **Optimisation sans contrainte : conditions d'optimalité et moindres carrés** — conditions d'optimalité ; moindres carrés linéaires
3. **Méthodes itératives d'optimisation** — zéros de fonctions non linéaires, méthode de Newton, descente de gradient, Gauss-Newton
4. **Optimisation sous contraintes** — contraintes d'égalité (multiplicateurs de Lagrange), d'inégalité, mixtes (conditions KKT)

## 4. Choix appliqués par défaut

- Nommage : minuscules sans accents, mots séparés par des tirets ; nom d'origine dans l'archive : § 6.
- Documents d'un ancien élève (dossier « S7 » de l'archive, promotion 2023, même auteur que `notes-2023` d'EANA3) : nature `externe`, préfixe `2023-` ; notes dans `notes/`, TD et comptes rendus de TP manuscrits dans `corriges/`.
- Versions antérieures d'un support officiel : gardées avec le suffixe `-ancienne-version`.
- Fichiers fournis pour les TP (code, projets logiciels, signaux) : `tp/fichiers/`, archives `.zip` conservées telles quelles.
- Travaux personnels d'Armand : `travaux/`, jamais publiés.

## 5. Questions

Aucune question bloquante à l'inventaire. Le plan proposé (§ 3) a été **adopté par Armand le 19 novembre 2026** et appliqué sans changement de découpage.

**Précision du 19 novembre 2026.** Les deux fichiers `support/cours-1-2-ancienne-version.pdf` et `support/cours-3-4-ancienne-version.pdf` (dossier « S7 » de l'ancien élève) mêlent des diapositives imprimées de la version antérieure (officielles) et des pages manuscrites de l'ancien élève (externes). Ils sont cités sous deux identifiants chacun : `cours-1-2` / `notes-2023-c12` et `cours-3-4` / `notes-2023-c34`, avec les pages du PDF.

## 6. Correspondance des noms

Chemin dans `2A.zip` (sans le préfixe `2A/`) → chemin dans `sources/auto3/`.

| Nom d'origine | Fichier rangé |
|---|---|
| `EEL7FE-UEC Automatique et Signal/EEL7-AUTO3 Optimisation/Annales dexam-20261019.zip :: 24_25_corr.pdf` | `corriges/2024-2025-corrige-examen.pdf` |
| `EEL7FE-UEC Automatique et Signal/EEL7-AUTO3 Optimisation/Annales dexam-20261019.zip :: 25_26 corr.pdf` | `corriges/2025-2026-corrige-examen.pdf` |
| `S7/S7/Optimisation/Optimisation Cours 1-2.pdf` | `support/cours-1-2-ancienne-version.pdf` |
| `S7/S7/Optimisation/Optimisation Cours 3-4.pdf` | `support/cours-3-4-ancienne-version.pdf` |
| `EEL7FE-UEC Automatique et Signal/EEL7-AUTO3 Optimisation/pres_optim.pdf` | `support/introduction-optimisation-malti.pdf` |
