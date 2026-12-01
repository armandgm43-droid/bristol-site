# Bristol — instructions pour Claude Code

Bristol est la base de connaissances d'Armand pour ses études d'ingénieur (ENSEIRB-MATMECA, filière Électronique, 2026-2027) : cours reconstruits à partir des supports et des notes, flashcards à répétition espacée, TD, TP et annales corrigés. Site statique **Quarto** publié sur GitHub Pages ; application de révision dans `revision/`.

Réponds **toujours en français**.

---

## 1. Début de session (obligatoire)

1. Lis, à la racine du dépôt : `CONTEXTE_PROJET.md` (vision, méthode, règles), `conventions.md` (règles détaillées) et `ETAT_PROJET.md` (état actuel). Selon la tâche : `architecture.md` (technique) et `TODO.md`.
2. Respecte **strictement** leurs règles. En cas de contradiction, ces fichiers font foi, sauf si Armand dit explicitement qu'une décision a changé (alors, mets-les à jour).
3. Résume en quelques lignes l'état du projet et la tâche, et signale toute incohérence entre les fichiers.

Ces fichiers à la racine sont **la source de vérité**. Le projet claude.ai « Bristol » en contient des copies plus anciennes (`claude/ETAT_PROJET.md`, `claude/conventions.md`, `claude/ts227-02-analyse.md`, `CONTEXTE_PROJET.md`) : ne t'y fie pas. `claude/ts227-02-analyse.md` correspond à `matieres/ts227-communications-numeriques/analyses/02-communication-sans-bruit.md`.

## 2. Règles absolues

- **Git** (règle propre à Claude Code, qui tourne directement sur Windows ; `CONTEXTE_PROJET.md` § 15.1) :
  - **lecture libre** : `git status`, `git diff`, `git log` ;
  - **commit seulement avec l'accord d'Armand** : propose d'abord le message (*Conventional Commits*, en anglais : `feat(ts227): add chapter 2`), puis attends son feu vert ;
  - **jamais de push ni d'opération destructrice** (`reset --hard`, `clean`, `push --force`, réécriture d'historique : `rebase`, `commit --amend`…) sans son accord explicite.

  Dans Cowork et claude.ai, l'interdiction de toute commande Git reste en vigueur (la connexion au dossier ne peut pas supprimer les fichiers `.lock` de Git).
- **En cas de doute, pose la question** plutôt que de supposer. Mais seulement pour les points **bloquants** (`conventions.md` § 14) : lecture douteuse des notes, contradiction entre sources, erreur qui touche au sens. Pour les choix de forme, de figures et de rédaction, applique ta réponse par défaut et liste-la dans le rapport d'analyse.
- Les dix règles non négociables (`CONTEXTE_PROJET.md` § 19) :
  1. Ne pas inventer.
  2. Ne pas corriger silencieusement une source (bloc *À vérifier*).
  3. Ne pas supprimer une information importante des notes.
  4. Ne pas générer les flashcards définitives avant la validation du cours.
  5. Ne jamais publier les sources brutes (`sources/`, PDF des enseignants, scans, travaux personnels) ; aucun contenu personnel ou sans rapport avec le cours dans les pages publiées.
  6. Ne pas dépendre d'une conversation : tout ce qui compte va dans les fichiers.
  7. Identifiants stables : fichiers publiés, labels, identifiants de cartes et de blocs `av-…` ne sont **jamais renommés ni réutilisés**.
  8. La maintenabilité avant la rapidité (des dizaines de matières, plusieurs années).
  9. Toujours signaler les incertitudes.
  10. Rendre visible l'origine de chaque contenu (quatre catégories).

## 3. Les quatre catégories (classes figées)

| Origine | Marquage |
|---|---|
| Support officiel | texte normal |
| Notes d'Armand (tableau, oral) | `::: {.notes}` (`✎ Notes de cours`) |
| Notes d'un tiers (camarade, ancienne promo) | `::: {.notes-externes}`, source citée dans chaque bloc |
| Ajout ou reconstruction de Claude | `::: {.complement}` (`+ Complément`) |
| Incertain, coquille, contradiction | `::: {.a-verifier #av-slug}` : **Source** (citée fidèlement), **Problème**, **Proposition** ; une fois tranché et la source corrigée : `.tranche` + ligne **Décision** |

Préférer les blocs aux segments ; ne jamais imbriquer deux catégories ; pas de callouts Quarto pour le contenu de cours. Détail : `conventions.md` § 5 et § 6.

## 4. Méthode

**Workflow d'un chapitre** (`CONTEXTE_PROJET.md` § 11) : réception et inventaire des sources → analyse (rapport `matieres/<matiere>/analyses/NN-slug.md`, lire **toutes** les sources avant d'écrire) → questions bloquantes tranchées par Armand → rédaction → figures → vérification → validation par Armand → flashcards → intégration au site (`_quarto.yml`, fiche matière, `scripts/flashcards.py`).

**Statuts** (front matter, minuscules sans accents) : `brouillon` → `analyse` → `redige` → `verifie` → `valide` → `flashcards`. Un retour en arrière est explicite et noté dans `ETAT_PROJET.md`.

**Fusionner, pas résumer** : garder définitions, théorèmes, démonstrations (surtout celles du tableau), calculs, exemples, remarques de l'enseignant, méthodes, formules **avec leurs conditions d'application**, mises en garde.

**Repères de nommage** (`conventions.md` § 2, § 7, § 10) :
- matière `matieres/<code>-<intitule>/`, chapitre `cours/NN-slug.qmd`, cartes `flashcards/NN-slug.yml`, figures `figures/NN-slug-*.py|.tex` + `.svg` régénérable ;
- labels `sec-`, `eq-`, `fig-`, `def-`, `thm-`… uniques dans la matière, sans numéro ;
- identifiants de cartes `<matiere>-<slug>` ; préfixes réservés : `ts-`, `res-`, `ang-`, `vhdl-`, `cu-`, `latex-`, `it-`, `ru-` (et les paquets provisoires `tsig1p-`, `tsig2p-`) ;
- pages citées = numérotation **du PDF** ; macros LaTeX uniquement dans `_macros.qmd` (inclus après chaque front matter).

**Flashcards** : uniquement à partir d'un cours **validé** ; une notion par carte ; YAML en bloc `|` ; jamais d'astérisque isolé ; formule en ligne sur une seule ligne. Le paquet `revision/cartes/<matiere>.json` est **généré** : ne jamais le modifier à la main.

## 5. Commandes

| Commande | Effet |
|---|---|
| `quarto preview` | aperçu local, **toujours** sur http://localhost:4848 (port fixe : la progression de révision en dépend, ne pas le changer) |
| `quarto render` ou `quarto render chemin/fichier.qmd` | rendu complet dans `_site/`, ou d'une seule page |
| `python scripts/flashcards.py` (`--verifier` : contrôles seuls) | YAML → paquets de l'application ; n'écrit rien au moindre problème |
| `python figures/NN-slug.py` | régénère le `.svg` voisin (matplotlib) |

Le pré-rendu lance `scripts/catalogue.ts` (Deno, fourni avec Quarto) : accueil, page Annales et en-têtes de chapitre sont **générés** (`_generes/`, `assets/catalogue.json`) : ne jamais les modifier à la main. Versions et dépendances : `architecture.md` § 8-9. Publication : GitHub Actions à chaque push sur `main` (`.github/workflows/publier-site.yml`), site public https://armandgm43-droid.github.io/bristol-site/.

## 6. Organisation du dossier

| Chemin | Contenu |
|---|---|
| `CONTEXTE_PROJET.md`, `conventions.md`, `architecture.md`, `ETAT_PROJET.md`, `TODO.md` | fichiers de mémoire du projet (source de vérité) |
| `_quarto.yml`, `_macros.qmd`, `index.qmd`, `annales.qmd`, `demo-conventions.qmd` | configuration et pages du site |
| `matieres/<code>-<intitule>/` | fiche matière, `cours/`, `figures/`, `flashcards/`, `analyses/`, `td/`, `tp/`, `annales/`, `fiches/` ; `matieres/domaines.json` |
| `assets/` | jetons de la DA (`bristol-tokens.css`), thème, polices, filtre Lua, JS |
| `revision/` | application de flashcards (`index.html`, `cartes/*.json`, `sync-config.js` pour Supabase) |
| `scripts/` | `flashcards.py`, `catalogue.ts`, `supabase-bristol.sql` |
| `sources/` | sources brutes : **jamais versionnées ni publiées** (dans `.gitignore`) |
| `_generes/` | fichiers générés par `catalogue.ts`, **versionnés** : ne pas les modifier à la main |
| `_site/`, `.quarto/` | sorties de Quarto, non versionnées |
| `_apercu_tmp/`, `Claude outputs/` | fichiers de travail de Claude, non versionnés |

## 7. Fin de session

1. Lister les décisions prises.
2. Mettre à jour `ETAT_PROJET.md` (date, « En bref », statuts, décisions, journal des sessions) et, si besoin, `TODO.md`, `conventions.md` (avec son journal), `architecture.md`, `CONTEXTE_PROJET.md` (avec le journal des décisions).
3. Proposer un message de commit ; ne commiter qu'avec l'accord d'Armand (§ 2), sans push.
4. Indiquer la prochaine étape et ce qu'Armand doit faire (contrôle avec `quarto preview`, push…).
