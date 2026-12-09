# NUME3 — Partiel 2013-2014 (synthèse VHDL) — rapport d'analyse

> 9 décembre 2026. Page : `annales/2013-2014-partiel-synthese-vhdl.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `sujet-2014` | `annales/2013-2014-partiel-synthese-vhdl.pdf` | officielle | 1-2 (scan, lu en image ; texte extrait vide) | énoncé complet de la partie 2, consignes de la partie 1 |

Pas de corrigé officiel ni de copie : toutes les solutions sont en *Complément*.

## 2. Plan de la page

En-tête (module EN201, S. Renaud, 10/01/2014, 1 h, documents autorisés) → Partie 1 (consignes ; feuillet annexe absent) → Partie 2 (contexte, versions A et B retapées en blocs de code, bloc *À vérifier*, lecture commune en *Complément*) → Q1 schémas-blocs (deux figures) → Q2 classement (tableau) → Q3 version C (code) → Points à savoir.

## 3. Bloc *À vérifier* (1)

- `av-ann1314-elseif` : `ELSEIF` (deux versions) au lieu de `ELSIF` ; le sujet affirme que les deux versions sont correctes. Solutions rédigées avec `ELSIF`.

## 4. Choix appliqués par défaut (§ 14.1)

- Énoncé **retapé** (pas d'image du scan), conformément au brief : texte, puces et code fidèles ; majuscules et ponctuation du code conservées, indentation normalisée ; « ARGUMENTEE » accentué (ARGUMENTÉE).
- Partie 1 : seules les consignes figurent ; une phrase visible signale que le feuillet annexe n'est pas disponible (utile au lecteur pour comprendre l'absence des questions).
- Hypothèses de lecture explicitées dans la solution : `nbre` sur 4 bits (0 à 12), `reg_reception` sur 12 bits, liste de sensibilité (`h`, `ordre_reception`) ; remise à zéro asynchrone de `nbre`, `reg_reception` sans remise à zéro.
- Classement : A meilleure que B en surface et en temps (décodeur et validations individuelles de B) ; remarque sur le partage des CE dans les tranches de FPGA formulée prudemment (« en général »).
- Version C : registre à décalage à **bit marqueur** (13 bascules, plus de compteur ni de comparateur), test de front à la place standard ; changement de comportement signalé (`reg_reception` remis à 0 au début de la réception) ; variante plus proche du sujet mentionnée.
- Figures `ann1314-version-a` et `ann1314-version-b` (un script, `ann1314-schemas-blocs.py`), symboles IEC simplifiés.

## 5. Corrections sans effet sur le sens

| Source | Texte d'origine | Texte retenu |
|---|---|---|
| p. 1 | « ARGUMENTEE » | ARGUMENTÉE |
| p. 1 | « Filière : Electronique » | Électronique |

## 6. Questions bloquantes

Aucune.
