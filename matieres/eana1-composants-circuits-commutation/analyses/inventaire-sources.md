# EANA1 — Inventaire des sources

> Mise en place de la matière, 19 octobre 2026 (archive `2A.zip`). Document de travail (`.md`, non rendu par Quarto).
> Sources rangées dans `sources/eana1/` (hors dépôt). Pages = pages du PDF.
> Identification faite sur les métadonnées, la première page et les sommaires des PDF ; les PDF manuscrits ont été lus sur des aperçus basse résolution. La lecture fine se fait à l'analyse de chaque chapitre.

## 1. Identification

| | |
|---|---|
| Code | EANA1 (EEL7-EANA1) |
| UE | EEL7FE-UEA Circuits et Systèmes Analogiques |
| Enseignants | à compléter |
| Année | 2026-2027 |

## 2. Fichiers

### `notes/` — notes de cours

| Fichier | Pages | Taille |
|---|---|---|
| `notes/2023-notes-cours.pdf` | 2 | 0,4 Mo |

### `annales/` — sujets d'examen

| Fichier | Pages | Taille |
|---|---|---|
| `annales/2013-2014-partiel.pdf` | 4 | 3,1 Mo |
| `annales/2014-2015-partiel.pdf` | 2 | 0,4 Mo |
| `annales/2015-2016-partiel.pdf` | 3 | 0,7 Mo |
| `annales/2017-2018-partiel.pdf` | 2 | 0,4 Mo |
| `annales/2022-2023-partiel-p1.jpg` |  | 1,8 Mo |
| `annales/2022-2023-partiel-p2.jpg` |  | 2,0 Mo |

## 3. Plan proposé

**Aucun support officiel reçu** (le dossier Moodle de l'archive est vide). Plan à établir quand le support ou les notes d'Armand arriveront.

### 3.1 Plan retenu (21 novembre 2026, validation déléguée par Armand)

Lecture complète des notes (`notes-2023`) : **une seule page écrite** (p. 1, titrée « Composants et circuits de commutation 1/2 ») ; la p. 2 est blanche. Le contenu forme un seul chapitre :

| N° | Fichier | Chapitre | Sources | Statut |
|---|---|---|---|---|
| 1 | `cours/01-regimes-schema-variations.qmd` | Régimes de commutation et schéma aux variations | `notes-2023` p. 1 ; annales 2017-2018 et 2022-2023 (ex. I-II) pour le vocabulaire et les exemples | Flashcards générées |

**Sujets des annales sans aucune source de cours** (pas de chapitre créé : il serait entièrement rédigé par Claude, contraire au principe « rien d'inventé ») ; ils deviendront des chapitres quand un support ou des notes arriveront :

| Sujet | Annales | Chapitre envisagé |
|---|---|---|
| Diodes en commutation (caractéristique linéarisée $V_D$, $R_D$) | 2013-2014 ex. I, 2017-2018 ex. III | 2 — Diodes en commutation |
| Transistor bipolaire commandé à travers un condensateur (bloqué/saturé) | 2013-2014 ex. II, 2014-2015 ex. I, 2015-2016 ex. I | 3 — Transistor en commutation |
| Multivibrateurs et temporisation : LM555, astable à AOP (trigger), oscillateur à portes CMOS, monostable à portes NOR | 2013-2014 ex. III, 2014-2015 ex. II, 2015-2016 ex. II, 2017-2018 ex. IV | 4 — Multivibrateurs |
| Pompe de charge à diodes | 2022-2023 ex. III | 5 — Pompe de charge (ou rattachée au ch. 2) |

Les corrigés de ces exercices existent déjà dans les pages d'annales (solutions de Claude).


## 4. Choix appliqués par défaut

- Nommage : minuscules sans accents, mots séparés par des tirets ; nom d'origine dans l'archive : § 6.
- Documents d'un ancien élève (dossier « S7 » de l'archive, promotion 2023, même auteur que `notes-2023` d'EANA3) : nature `externe`, préfixe `2023-` ; notes dans `notes/`, TD et comptes rendus de TP manuscrits dans `corriges/`.
- Versions antérieures d'un support officiel : gardées avec le suffixe `-ancienne-version`.
- Fichiers fournis pour les TP (code, projets logiciels, signaux) : `tp/fichiers/`, archives `.zip` conservées telles quelles.
- Travaux personnels d'Armand : `travaux/`, jamais publiés.

## 5. Questions

Aucune question bloquante à l'inventaire. Le plan proposé (§ 3) est à valider avant l'analyse du premier chapitre.

**2026-11-21** : plan du § 3.1 établi et adopté par Claude (validation déléguée par Armand). Question non bloquante pour Armand : dispose-t-il d'un support ou de notes de 2026-2027 pour les sujets du § 3.1 sans source ?

## 6. Correspondance des noms

Chemin dans `2A.zip` (sans le préfixe `2A/`) → chemin dans `sources/eana1/`.

| Nom d'origine | Fichier rangé |
|---|---|
| `S7/S7/Composants et circuits de commutation/Note de cours.pdf` | `notes/2023-notes-cours.pdf` |
