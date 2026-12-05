# Bristol — Conventions

> Règles détaillées de rédaction, de mise en forme et de nommage.
> À lire avec `CONTEXTE_PROJET.md` (le *pourquoi*) et `ETAT_PROJET.md` (l'état du projet).
> Ces conventions s'appliquent à **toutes les matières**. Ce qui est propre à une matière (notations, convention de la TF…) va dans sa fiche matière, pas ici.
>
> Dernière mise à jour : 4 décembre 2026 (§ 5.4 : pas de coulisses sur le site ; § 10 : le champ `ref` sert aussi au lien « Voir dans le cours »). Précédentes : 1er décembre 2026 (§ 11 : renvoi vers la règle Git de `CONTEXTE_PROJET.md` § 15.1) ; 31 octobre 2026 (TD corrigés dans des pages à part, § 12) ; 28 octobre 2026 (refonte complète de la direction artistique, § 13 ; classe `.attention` proposée, § 6).

Toute nouvelle convention est **proposée explicitement** avant d'être appliquée, puis ajoutée ici et dans le [journal des conventions](#12-journal-des-conventions).

---

## 1. Langue et style

- Langue : **français**. Les termes techniques anglais usuels sont gardés quand le cours les emploie (*matched filter*, *eye diagram*…), en italique à leur première apparition.
- Ton neutre de manuel. Pas de « on va voir que… » en cascade, pas de familiarités.
- Typographie française : espace insécable avant `: ; ! ?` et dans « », virgule décimale dans le texte (« 0,5 »).
- Dans les formules, la virgule décimale s'écrit `0{,}5` (sinon LaTeX ajoute une espace).
- Unités : espace entre la valeur et l'unité (`10 kHz`, `$10\ \mathrm{kHz}$`).

---

## 2. Nommage des fichiers et dossiers

Règle générale : **minuscules, sans accents, mots séparés par des tirets**. Pas d'espace, pas de majuscule.

| Élément | Format | Exemple |
|---|---|---|
| Dossier de matière | `<code>-<intitule>` | `matieres/ts227-communications-numeriques/` |
| Code de matière (`<code>`) | code officiel en minuscules, ou code court explicite | `ts227` |
| Chapitre | `cours/NN-slug.qmd` | `cours/03-dsp-signaux-codes-en-ligne.qmd` |
| Flashcards d'un chapitre | `flashcards/NN-slug.yml` (même nom que le chapitre) | `flashcards/03-dsp-signaux-codes-en-ligne.yml` |
| Figure (source) | `figures/NN-slug-figure.py` ou `.tex` | `figures/03-dsp-nrz.py` |
| Figure (rendu) | même nom, `.svg` | `figures/03-dsp-nrz.svg` |
| TD, TP, annales (phase 2, provisoire) | `td/tdNN-slug.qmd`, `tp/tpNN-slug.qmd`, `annales/AAAA-session.qmd` | `td/td01-bande-de-base.qmd`, `annales/2025-janvier.qmd` |
| Page d'annale corrigée | `annales/AAAA-AAAA-partiel.qmd` ou `annales/AAAA-AAAA-examen.qmd` (année universitaire du sujet) ; énoncé en images dans `annales/sujets/<annale>-exN.png` (en-tête d'exercice) et `<annale>-exN-qM.png` (question), script `<annale>-decoupe.py` + `normaliser-largeur.py` | `annales/2016-2017-partiel.qmd`, `annales/sujets/2016-2017-partiel-ex4-q2.png` |
| Page de TD corrigé | `td/tdNN-slug.qmd` (même slug que l'énoncé `sources/<code>/td/tdNN-slug.pdf`) ; énoncé en images dans `td/sujets/tdNN-exN.png` et `tdNN-exN-qM.png`, script `td/sujets/decoupe-td.py` ; corrections d'Armand dans `sources/<code>/corriges/tdNN-slug-armand/page-N.jpg` | `td/td02-modulateurs.qmd`, `td/sujets/td02-ex1-q3.png` |
| Sources brutes (hors dépôt) | `sources/<code>/support/…`, `sources/<code>/notes/AAAA-MM-JJ.pdf` | `sources/ts227/notes/2026-09-15.pdf` |
| Jeu de notes non datées d'une autre année ou d'un tiers (hors dépôt) | `sources/<code>/notes/<année>-cours-NN-<enseignant>.pdf`, `sources/<code>/notes/<année>-tableau-cours-NN.pdf` (un fichier par séance numérotée ; `<année>` = année du jeu) ; id : `notes-<année>-cNN`, `tableau-<année>-cNN` | `sources/eana3/notes/2023-cours-04-06-rivet.pdf` (id `notes-2023-c04-06`) |
| Notes sans date de séance (hors dépôt) | `sources/<code>/notes/date-inconnue.pdf`, photos dans `sources/<code>/notes/date-inconnue/feuillet-N-recto.jpg` / `-verso.jpg` | `sources/ts227/notes/date-inconnue.pdf` |
| Rapport d'analyse d'un chapitre | `analyses/NN-slug.md` (même slug que le chapitre ; `.md`, donc non rendu par Quarto) | `matieres/ts227-communications-numeriques/analyses/02-communication-sans-bruit.md` |
| Inventaire des sources d'une matière | `analyses/inventaire-sources.md` | `matieres/auto1-commande-systemes-lineaires/analyses/inventaire-sources.md` |
| Énoncés de TP et fichiers fournis (hors dépôt) | `sources/<code>/tp/…`, fichiers fournis (code, projets logiciels, signaux, archives `.zip` gardées telles quelles) dans `sources/<code>/tp/fichiers/` | `sources/ts227/tp/tp01-modulation-psk.pdf`, `sources/ts227/tp/fichiers/tp01.zip` |
| Corrigés et comptes rendus (hors dépôt) | `sources/<code>/corriges/…` ; ceux d'un tiers préfixés par l'année du jeu : `<année>-tdNN-slug.pdf` ou `<année>-tpNN-slug.pdf` | `sources/eana4/corriges/2023-tp01-diode-mosfet-cr.pdf` |
| Notes d'un tiers sans séance numérotée (hors dépôt) | `sources/<code>/notes/<année>-notes-<sujet>.pdf` ; par chapitre : `<année>-cours-chNN-<slug>.pdf` | `sources/tsig1/notes/2023-cours-ch01-generalites-signaux-systemes.pdf` |
| Version antérieure d'un support officiel (hors dépôt) | même nom + suffixe `-ancienne-version` | `sources/numr1/support/tcpip-partie-1-ancienne-version.pdf` |
| Travaux personnels d'Armand (hors dépôt, **jamais publiés**) | `sources/<code>/travaux/…` (CR de TP, code, rapports de projet) | `sources/auto2/travaux/cr-tp1-ascenseur-grafcet/` |

- `NN` : numéro sur deux chiffres (`01`, `02`…).
- Le slug du chapitre décrit son contenu en 2 à 5 mots.
- **Un fichier publié n'est jamais renommé** (voir `CONTEXTE_PROJET.md`, section 4.3). Si c'est indispensable : redirection + note dans `ETAT_PROJET.md`.
- Les notes manuscrites sont nommées par **date de séance**, un PDF par séance. Si la date est inconnue : `date-inconnue.pdf`, pages dans l'ordre des feuillets (recto puis verso), les photos d'origine étant gardées dans `date-inconnue/`.

---

## 3. Front matter

### 3.1 Chapitre

Chaque chapitre commence par ce bloc YAML. Les champs marqués *obligatoire* doivent toujours être présents.

```yaml
---
title: "DSP des signaux codés en ligne"       # obligatoire
matiere: ts227                                # obligatoire : code de la matière
chapitre: 3                                   # obligatoire : numéro (entier)
enseignants: ["Romain Tajan"]                 # obligatoire
annee: "2026-2027"                            # obligatoire : année universitaire
statut: brouillon                             # obligatoire : voir section 4
date-modified: 2026-10-06                     # obligatoire : AAAA-MM-JJ
sources:                                      # obligatoire : au moins une source
  - id: poly                                  # identifiant court, utilisé pour citer
    fichier: poly_ts227.pdf
    nature: officielle                        # officielle | personnelle | externe
    version: "2025-10-09"
    pages: "60-95"
  - id: notes-2026-09-22
    fichier: notes/2026-09-22.pdf
    nature: personnelle
    seance: 2026-09-22
    pages: "1-6"
---

{{< include /_macros.qmd >}}
```

- `date-modified` est un champ standard de Quarto : il est affiché sur la page.
- L'`id` d'une source sert à la citer dans le texte : `[poly, p. 78]`, `[notes-2026-09-22, p. 3]`.
- **Numéros de page** : toujours ceux **du PDF** (1 à N), jamais les numéros imprimés sur les diapositives (« 36/161 »).
- Notes sans date : `seance: inconnue`, `id: notes` (ou `notes-…` s'il y en a plusieurs), et citation par feuillet : `[notes, f. 1 v°]`.
- La ligne `{{< include /_macros.qmd >}}` suit **toujours** le front matter.

### 3.2 Fiche matière (`index.qmd`)

```yaml
---
title: "TS227 — Introduction aux communications numériques"
subtitle: "Fiche matière"
matiere: ts227
enseignants: ["Romain Tajan"]
annee: "2026-2027"
number-sections: false
---
```

Contenu de la page : voir `CONTEXTE_PROJET.md`, section 6.6. La table des notations et les conventions propres à la matière (signe de la TF, étiquetage des constellations…) y sont obligatoires.

---

## 4. Statuts des chapitres

Le champ `statut` prend une valeur **en minuscules, sans accents**, pour pouvoir être lu par des scripts.

| Valeur du champ | Affichage | Signification |
|---|---|---|
| `brouillon` | Brouillon | Sources reçues, rien n'est encore rédigé |
| `analyse` | Analysé | Rapport d'analyse produit, questions posées |
| `redige` | Rédigé | Cours reconstruit, figures intégrées |
| `verifie` | Vérifié | Relecture et vérifications de Claude faites |
| `valide` | Validé | Relu et validé par Armand |
| `flashcards` | Flashcards générées | Cartes produites à partir du cours validé |

Un retour en arrière est explicite et noté dans `ETAT_PROJET.md`.

Dans les tableaux des fiches matières, le statut s'écrit comme une **pastille** (depuis le 19 octobre 2026) : `[Brouillon]{.statut .brouillon}`, `[Flashcards générées]{.statut .flashcards}` ; la seconde classe est la valeur du champ. Les fichiers de mémoire (`ETAT_PROJET.md`, rapports) gardent les majuscules.

---

## 5. Les quatre catégories

Classes **figées** (déjà stylées dans `assets/bristol.scss`, couleurs tirées des jetons `--cat-…` de `assets/bristol-tokens.css`, voir § 13) :

| Catégorie | Classe | Bloc | Segment dans une phrase |
|---|---|---|---|
| Support officiel | *(aucune)* | texte normal | texte normal |
| Notes de cours | `.notes` | `::: {.notes}` | `[texte]{.notes}` |
| Notes externes (variante des notes de cours) | `.notes-externes` | `::: {.notes-externes}` | `[texte]{.notes-externes}` |
| Complément | `.complement` | `::: {.complement}` | `[texte]{.complement}` |
| À vérifier | `.a-verifier` | `::: {.a-verifier #av-slug}` ; tranché : `::: {.a-verifier .tranche #av-slug}` (§ 5.2) | `[texte]{.a-verifier}` |

### 5.1 Règles d'usage

- **Préférer les blocs.** Une démonstration faite au tableau forme un bloc entier. Les segments sont réservés à quelques mots insérés dans une phrase du support.
- Un bloc peut contenir des équations, des figures, des listes et des environnements (démonstration, exemple…).
- Pour imbriquer, l'enveloppe extérieure prend **plus de deux-points** que l'intérieure :

  ```markdown
  :::: {.notes}
  ::: {.proof}
  On part de l'autocorrélation moyennée…
  :::
  ::::
  ```

- **Notes externes** (`.notes-externes`, étiquette `✎ Notes externes`) : contenu tiré de notes de cours qui **ne sont pas celles d'Armand** (camarade, ancienne promotion, tableau d'une autre année ; nature `externe` dans le front matter). Même rôle que `.notes` (tableau, oral, démonstrations), même famille de style (bleu, symbole ✎), mais filet double et couleur ardoise. Chaque bloc cite sa source (`[notes-2023-c01, p. 2]`). Quand Armand fournit ses propres notes sur le même passage, le contenu passe en `.notes` (ou reste en `.notes-externes` s'il n'apparaît que là).
- Ne jamais imbriquer deux catégories (pas de `.complement` dans `.notes`) : fermer le premier bloc, ouvrir le second.

### 5.2 Bloc *À vérifier*

Chaque bloc *À vérifier* porte un **identifiant** `#av-<slug>`, unique dans la matière. Il permet de le citer dans `ETAT_PROJET.md` et de compter les blocs restants par script.

Contenu obligatoire, dans cet ordre :

```markdown
::: {.a-verifier #av-variance-affine}
**Source** [poly, p. 78] : « $Y \sim \mathcal{N}(a\mu + b,\ b^2\sigma^2)$ ».

**Problème** : la variance d'une transformation affine est $a^2\sigma^2$.

**Proposition** : $Y \sim \mathcal{N}(a\mu + b,\ a^2\sigma^2)$.
:::
```

- Citer la source **fidèlement**, sans la corriger.
- La *Proposition* est facultative si aucune correction fiable n'est possible.
- Une question tranchée par Armand se traite de deux façons :
  - **la source est corrigée** (coquille, erreur de formule, de réponse…) : le bloc **reste visible** et devient un bloc *tranché*, avec la classe `.tranche` et une quatrième partie **Décision**. Une correction de source n'est jamais silencieuse ;
  - **ce n'était pas une erreur** (lecture incertaine confirmée, condition simplement manquante…) : le bloc disparaît, son contenu est réintégré dans la bonne catégorie (texte normal, `.notes` ou `.complement`).
- Dans les deux cas, l'identifiant `av-…` n'est jamais réutilisé, et la décision est notée dans le rapport d'analyse du chapitre (et dans `ETAT_PROJET.md` si elle est importante).
- Un bloc **ouvert** est un bloc `.a-verifier` sans `.tranche` : c'est ce que comptent les scripts.

```markdown
::: {.a-verifier .tranche #av-centre-symetrie-nyquist}
**Source** [poly, p. 41] : « Le point $(\frac{1}{2T_s}, \frac{g_0}{2})$ est un centre de symétrie pour $G(f)$ ».

**Problème** : avec $\frac{1}{T_s}\sum_m G(f - m/T_s) = g_0$, l'ordonnée du centre est $g_0 T_s/2$.

**Proposition** : $(\frac{1}{2T_s}, \frac{g_0 T_s}{2})$.

**Décision** : correction retenue par Armand (2026-10-07).
:::
```

- Rendu d'un bloc tranché (`assets/bristol.scss`, jetons `--cat-verifier…`, clair et sombre) : étiquette **`✓ Corrigé`** au lieu de `? À vérifier`, filet de 2 px au lieu de 4 px, fond deux fois plus pâle, même famille de couleur. Exemple : `demo-conventions.qmd`.

### 5.3 Fautes d'orthographe des sources

- Une faute d'orthographe ou de typographie **sans effet sur le sens** (accord, accent, mot manquant évident dans un titre, nom propre mal orthographié dans les notes) est corrigée **sans bloc**.
- Chaque correction de ce type est **listée dans le rapport d'analyse** du chapitre (source, texte d'origine, texte corrigé).
- Tout ce qui touche au sens (formule, valeur, unité, réponse, définition) reste traité en *À vérifier*.

### 5.4 Ce que voit le lecteur : pas de coulisses (4 décembre 2026)

Décision d'Armand : les pages publiées ne montrent **aucun détail de fabrication**. L'origine du contenu reste visible par les quatre catégories (règle 10) ; le reste de la traçabilité est gardé **dans les fichiers**, invisible sur le site.

**Masqué sur le site, gardé dans le `.qmd`** :

- les citations de source entre crochets (`[poly, p. 78]`, `[notes, f. 1 v°]`, `[sujet-2016]`) : on continue à les écrire (§ 3.1), le filtre `assets/citations.lua` les retire au rendu (`citations-visibles: true` dans le front matter pour les afficher sur une page) ;
- les **coulisses** : état des scans et photos (redressés, éclairage égalisé, annotations ou flèches d'étudiant effacées), noms de fichiers et identifiants de sources, « aucun corrigé officiel », « solutions rédigées par Claude », « vérifié par le calcul (Python, SymPy…) », « à relire », « signaler toute erreur », énoncé reconstitué, renvois à `ETAT_PROJET.md`, aux rapports ou aux décisions déléguées, historique de validation, section « Sources » et remarques internes des fiches matières. On les enveloppe dans un bloc caché :

  ```markdown
  ::: {.content-hidden}
  Aucun corrigé officiel. Énoncés extraits du scan [sujet-2013-hf] ; flèches au stylo effacées des figures 4 et 5.
  :::
  ```

  Ce bloc n'est pas une catégorie : il peut contenir n'importe quoi et ne s'imbrique pas dans un bloc de catégorie (fermer le bloc, ouvrir le bloc caché, rouvrir).

**Reste visible**, en une ou deux phrases courtes, seulement ce qui sert au lecteur : renvois vers les chapitres, les TD ou un autre sujet qui contient le même exercice (avec lien), mise en garde de notation, différence d'énoncé utile pour réviser. Liens de navigation en texte normal ; remarque de fond de Claude en `.complement`. Les étiquettes des catégories suffisent : pas de « (Claude) », « solution de Claude » dans le texte.

Les blocs *À vérifier* restent visibles (leur ligne **Source** perd seulement la citation entre crochets). Dans la ligne **Décision**, la partie de fabrication est un segment caché : `**Décision** : proposition retenue[, validation déléguée par Armand (2026-11-19)]{.content-hidden}.`

Autres règles d'écriture :

- pas d'identifiant `av-…` en clair dans le texte : un lien vers le bloc, `voir la [correction](#av-slug)` (ou `../cours/NN-slug.qmd#av-slug`) ;
- pas de prénom dans le texte visible : « Mesures en séance », « notes de cours », « correction faite en séance » (la catégorie *Notes de cours* dit déjà d'où vient le contenu) ;
- les commentaires HTML `<!-- … -->` sont retirés au rendu par `assets/citations.lua` ;
- un `:::` est toujours précédé d'une ligne vide (sinon, après une liste, il est lu comme du texte).

---

## 6. Environnements de cours

On utilise les environnements natifs de Quarto. Les titres s'affichent en français grâce à `lang: fr`.

| Contenu | Syntaxe | Numéroté |
|---|---|---|
| Définition | `::: {#def-slug}` | oui |
| Théorème | `::: {#thm-slug}` | oui |
| Propriété | `::: {#prp-slug}` | oui |
| Lemme | `::: {#lem-slug}` | oui |
| Corollaire | `::: {#cor-slug}` | oui |
| Exemple | `::: {#exm-slug}` | oui |
| Exercice | `::: {#exr-slug}` | oui |
| Démonstration | `::: {.proof}` | non |
| Remarque | `::: {.remark}` | non |
| Solution d'exercice | `::: {.solution}` | non |

- Le nom de l'environnement s'écrit en titre de niveau 2 à l'intérieur du bloc :

  ```markdown
  ::: {#def-cyclostationnaire}
  ## Processus cyclostationnaire

  Un processus est cyclostationnaire de période $\Ts$ si…
  :::
  ```

- Ne pas utiliser les *callouts* Quarto (`.callout-…`) pour le contenu de cours : leurs couleurs se confondraient avec les quatre catégories.
- **Proposition (28 octobre 2026, à valider par Armand)** : classe `::: {.attention}` pour une mise en garde importante de l'enseignant (« Attention », encadré ambre à bordure complète, icône triangle). Elle est déjà stylée (`assets/bristol.scss`) mais **n'est utilisée dans aucun cours** tant qu'elle n'est pas validée. Elle ne remplace pas les catégories : son contenu garde sa catégorie d'origine (un bloc `.attention` peut être placé dans un bloc `.notes`).
- Chaque chapitre se termine par une section `## À retenir` : liste des résultats et formules, **avec leurs conditions d'application**, et liens vers leur label.

---

## 7. Labels et références croisées

### 7.1 Format

`<préfixe>-<slug>`, en minuscules, sans accents, mots séparés par des tirets.

| Préfixe | Objet |
|---|---|
| `sec-` | section |
| `eq-` | équation |
| `fig-` | figure |
| `tbl-` | tableau |
| `def-`, `thm-`, `prp-`, `lem-`, `cor-`, `exm-`, `exr-` | environnements (section 6) |
| `av-` | bloc *À vérifier* (ancre simple, pas une référence Quarto) |

Exemples : `eq-bennett`, `fig-diagramme-oeil-nrz`, `def-filtre-adapte`, `sec-critere-nyquist`.

### 7.2 Règles

- Un label est **unique dans toute la matière** (pas seulement dans le chapitre), pour que les liens entre chapitres et les références des flashcards restent sans ambiguïté.
- Le slug décrit l'objet, **pas sa position** : pas de numéro de chapitre ni d'ordre (`eq-bennett`, pas `eq-3-12`).
- **Un label n'est jamais renommé** : les flashcards et les autres chapitres pointent dessus.
- Toute section de niveau 2 reçoit un label `{#sec-…}`. Les sections de niveau 3 en reçoivent un si on y renvoie.
- On ne labellise une équation que si elle est citée ailleurs, reprise dans « À retenir » ou visée par une flashcard.

### 7.3 Références

- Dans le même chapitre : `@eq-bennett`, `@def-filtre-adapte`, `@sec-critere-nyquist` (lien et numéro générés par Quarto).
- Vers un autre chapitre (Quarto ne résout pas `@` entre pages d'un site) : lien Markdown explicite, `[formule de Bennett](03-dsp-signaux-codes-en-ligne.qmd#eq-bennett)`.

---

## 8. Écriture mathématique

- En ligne : `$…$`. Centrée : `$$…$$`, suivie si besoin de son label : `$$ … $$ {#eq-slug}`.
- Macros communes : définies **uniquement** dans `_macros.qmd`, jamais redéfinies dans une page. Une nouvelle macro y est ajoutée et listée ci-dessous.

| Macro | Rendu | Usage |
|---|---|---|
| `\Ts` | $T_s$ | durée symbole |
| `\Tb` | $T_b$ | durée bit |
| `\E` | $\mathbb{E}$ | espérance |
| `\sinc` | $\operatorname{sinc}$ | sinus cardinal |
| `\TF` | $\operatorname{TF}$ | transformée de Fourier |

- Unité imaginaire : $j$. Différentielle : `\mathrm{d}t`. Indices textuels en romain : `E_\mathrm{b}` seulement si le support le fait ; sinon on suit le support (`E_b`).
- Convention de signe de la TF, définition de $\sinc$ (avec ou sans $\pi$) : **propres à chaque matière**, fixées dans la fiche matière.
- Toute formule importante est accompagnée de ses **conditions d'application** juste après (ou dans l'environnement qui la contient).

---

## 9. Figures

- Inclusion : `![Légende.](../figures/03-dsp-nrz.svg){#fig-dsp-nrz}`.
- Format publié : **SVG**. Les sources (`.py`, `.tex`) sont versionnées à côté du rendu ; une figure doit pouvoir être régénérée.
- Légende : une phrase de description, puis l'origine, selon `CONTEXTE_PROJET.md`, section 9.3 :
  - « D'après le support [poly, p. X]. »
  - « D'après les notes de cours [notes-AAAA-MM-JJ, p. Y], redessinée. »
  - « Reconstruite : … ajouté (en pointillés gris). »
- Éléments ajoutés par rapport à la source : **pointillés gris `#7E889B`** (la couleur de la catégorie *Complément* en mode clair, jeton `--cat-complement`). Les figures SVG gardent cette valeur fixe : elles ne changent pas avec le mode sombre, où elles sont posées sur un fond blanc (jeton `--figure-bg`, § 13).
- Courbes Python : matplotlib, police sans empattement, texte en français, axes titrés avec unités, export `svg`.

---

## 10. Flashcards

### 10.1 Fichier

Un fichier YAML par chapitre : `flashcards/NN-slug.yml`, même nom que le chapitre.

```yaml
matiere: ts227
chapitre: 3
cours: cours/03-dsp-signaux-codes-en-ligne.qmd
ids-retires: []          # identifiants supprimés : ne jamais les réutiliser
cartes:
  - id: ts227-bennett-conditions
    type: formule
    question: |
      Expression de la formule de Bennett, et hypothèses nécessaires ?
    reponse: |
      $$\Gamma_{s_l}(f) = \frac{|H(f)|^2}{\Ts} \sum_m R_A[m]\, e^{-j2\pi f m \Ts}$$
      Symboles formant un processus stationnaire à temps discret, mis en forme
      par un filtre linéaire invariant $h(t)$, au rythme $1/\Ts$.
    ref: eq-bennett
    source: officiel     # facultatif : officiel | notes | complement
    tags: [dsp]          # facultatif
```

| Champ | Obligatoire | Contenu |
|---|---|---|
| `id` | oui | identifiant persistant (10.3) |
| `type` | oui | voir 10.2 |
| `question` | oui | recto |
| `reponse` | oui | verso |
| `ref` | oui | label du passage du cours dans le chapitre du fichier (`eq-…`, `def-…`, `sec-…`). Vers un autre chapitre : `NN-slug.qmd#label`. Sert aussi au lien « Voir dans le cours » de l'application (depuis le 4 décembre 2026) : choisir le label le plus précis |
| `source` | non | catégorie d'origine du contenu : `officiel`, `notes`, `notes-externes`, `complement` |
| `tags` | non | mots-clés libres |

La matière et le chapitre sont déclarés **une fois en tête de fichier** et valent pour toutes les cartes.

### 10.2 Types

`definition`, `formule`, `condition`, `propriete`, `methode`, `raisonnement`, `piege`, `relation`, `resultat`, `exercice`.

### 10.3 Identifiants

- Format : `<matiere>-<slug>`, par exemple `ts227-bennett-conditions`.
- **Pas de numéro de chapitre** : comme les labels, l'identifiant décrit la notion visée (slug de 2 à 5 mots), pas sa position.
- Un identifiant est **unique dans toute la matière**, tous chapitres confondus.
- Une carte **modifiée garde son identifiant**. Une carte supprimée voit son identifiant ajouté à `ids-retires` du fichier où elle se trouvait ; il n'est **jamais réutilisé**, dans aucun chapitre de la matière.
- Une carte qui change de chapitre passe dans le fichier du nouveau chapitre et garde son identifiant (sans l'ajouter à `ids-retires`).
- Les préfixes des paquets hérités (`ts-`, `res-`, `ang-`, `vhdl-`, `cu-`, `latex-`) sont réservés à ces paquets.

### 10.4 Rédaction

- Une seule notion par carte ; la question oblige à **retrouver** la réponse.
- Réponse courte ; le lien vers le cours sert à approfondir.
- Mise en forme autorisée (celle de l'application de révision) : `**gras**`, `*italique*`, `` `code` ``, `$…$`, `$$…$$`.
- En dehors du code et des formules, **jamais d'astérisque isolé** sur une ligne (il serait pris pour de l'italique).
- En YAML, écrire `question` et `reponse` en bloc `|` : les antislashs du LaTeX n'ont alors pas à être doublés.
- Les macros de `_macros.qmd` (`\Ts`, `\Tb`, `\TF`…) s'écrivent dans les cartes **comme dans le cours** : l'application de révision ne les connaît pas, mais `scripts/flashcards.py` les développe à la conversion.
- Une formule en ligne `$…$` tient sur **une seule ligne** (l'application ne reconnaît pas une formule en ligne coupée) ; le script le contrôle.
- Sauts de ligne, comme en Markdown : les lignes d'un même paragraphe sont jointes par le script. Une nouvelle ligne commence devant une ligne `- …` (liste) et autour d'un bloc `$$…$$` ; une ligne vide sépare deux paragraphes.
- Typographie du cours : espace insécable avant `: ; ! ?`.

### 10.5 Conversion vers l'application

`python scripts/flashcards.py` produit un paquet par matière, `revision/cartes/<matiere>.json`, au format de l'application : `key` ← `id`, `chap` ← « Ch. NN — titre » (titre du front matter du chapitre), `front` ← `question`, `back` ← `reponse`, `deck` ← titre de la fiche matière. Les cartes sont écrites dans l'ordre des chapitres, puis dans l'ordre des fichiers. Le fichier de la matière est ajouté à `revision/cartes/index.json` s'il n'y figure pas.

Le script **n'écrit rien** au moindre problème : champ obligatoire manquant ou inconnu, identifiant non conforme, en double ou présent dans un `ids-retires` de la matière, préfixe hérité, type ou source inconnus, `ref` introuvable dans le chapitre visé, astérisque isolé, formule en ligne coupée. `--verifier` fait les contrôles sans écrire. Détails : `architecture.md` § 7.

Le paquet généré est le **contenu complet** de la matière : ne jamais le modifier à la main (la modification serait écrasée au lancement suivant).

---

## 11. Git

- Messages au format *Conventional Commits*, en anglais : `feat:`, `fix:`, `docs:`, `refactor:`, `chore:`.
- Portée facultative entre parenthèses : `feat(ts227): add chapter 2`.
- Un commit = une étape logique. Les sources brutes ne sont jamais commitées (`sources/` est dans `.gitignore`).
- Qui peut lancer quelles commandes Git (Claude Code ou Cowork) : `CONTEXTE_PROJET.md` § 15.1.

---

## 12. Journal des conventions

| Date | Convention | Remarque |
|---|---|---|
| 2026-10-06 | Classes `.notes`, `.complement`, `.a-verifier` figées | Celles proposées dans le contexte, déjà stylées |
| 2026-10-06 | Identifiant `#av-slug` obligatoire sur les blocs *À vérifier* | Nouveau : suivi et comptage |
| 2026-10-06 | Front matter des chapitres (section 3) avec `id` par source | Nouveau : `id` pour citer les sources |
| 2026-10-06 | Statuts en minuscules sans accents | Lisibles par script |
| 2026-10-06 | Labels uniques dans la matière, sans numéro | |
| 2026-10-06 | Flashcards en YAML, un fichier par chapitre, matière et chapitre en tête de fichier, `ids-retires` | Proposition du contexte, précisée |
| 2026-10-06 | Identifiants de cartes `<matiere>-<slug>`, uniques dans la matière, sans numéro de chapitre | Modifie la proposition du contexte (`<matiere>-c<NN>-<slug>`) |
| 2026-10-06 | Macros dans `_macros.qmd` (et non `_macros.tex`) | Fichier existant |
| 2026-10-06 | Pas de callouts Quarto pour le contenu ; section « À retenir » en fin de chapitre | |
| 2026-10-07 | Pages citées : numérotation du PDF | Rapport d'analyse TS227 ch. 2, Q8 |
| 2026-10-07 | Notes sans date : `date-inconnue.pdf`, `seance: inconnue`, citation par feuillet | Rapport ch. 2, décision 13.1 |
| 2026-10-07 | Rapports d'analyse dans `matieres/<matiere>/analyses/NN-slug.md` | Rapport ch. 2, Q14 |
| 2026-10-07 | Blocs *À vérifier* tranchés : classe `.tranche` + **Décision**, toujours visibles quand la source est corrigée | Modifie la règle « un bloc levé disparaît » ; rendu `✓ Corrigé` à styler |
| 2026-10-07 | Fautes d'orthographe sans effet sur le sens corrigées sans bloc, listées dans le rapport d'analyse | Nouveau (§ 5.3) |
| 2026-10-07 | Direction artistique unique « fiche bristol » pour le site et l'application ; jetons dans `assets/bristol-tokens.css` ; mode sombre | Nouveau (§ 13) |
| 2026-10-07 | Choix par défaut appliqués par Claude (forme, figures, rédaction) et listés dans le rapport ; questions à Armand réservées aux points bloquants | Nouveau (§ 14), décision d'Armand après la vérification du ch. 2 de TS227 |
| 2026-10-07 | Flashcards : macros écrites comme dans le cours (développées par le script), formules en ligne sur une ligne, sauts de ligne façon Markdown ; conversion par `scripts/flashcards.py` | Précise § 10.4 et § 10.5 (remplace « écrire la forme développée ») |
| 2026-10-07 | Paquet TS227 provisoire (préfixe `ts-`) abandonné ; le préfixe reste réservé | Question ouverte 5 |
| 2026-10-08 | Classe `.notes-externes` (étiquette `✎ Notes externes`, filet double bleu ardoise, jetons `--cat-notes-ext…`, clair et sombre) ; valeur `notes-externes` du champ `source` des cartes | Demande d'Armand (EANA3 : notes d'anciennes promotions) |
| 2026-10-08 | Nommage des jeux de notes non datées d'une autre année : `<année>-cours-NN-<enseignant>.pdf`, id `notes-<année>-cNN` | Proposé à l'inventaire EANA3 (7 oct.), appliqué par défaut |
| 2026-10-19 | Refonte allégée de la DA (§ 13) : page de lecture sur le bureau sans feuille ombrée, filets réduits, trait rouge court, *Source Sans 3* à la place d'*Atkinson Hyperlegible*, accueil en cartes (§ 13.7), statuts en pastilles (§ 4) | Demande d'Armand (« en travaux », « trop dur ») ; choix validés par Armand (esprit fiche gardé, application incluse, police changée) |
| 2026-10-19 | Sources : dossiers `tp/` (avec `tp/fichiers/`) et `travaux/` (travaux personnels, jamais publiés) ; préfixe `<année>-` pour les corrigés et notes d'un tiers ; suffixe `-ancienne-version` ; inventaire `analyses/inventaire-sources.md` par matière | Rangement de l'archive `2A.zip`, choix d'Armand (dossier `travaux/`) et choix par défaut |
| 2026-10-20 | Annales corrigées : sujet affiché **en images découpées question par question**, solution (bloc *Complément*) sous chaque question ; images régénérables par script ; sujets reproduits dans le recueil de TD traités comme des annales | Demande d'Armand (TSIG1) |
| 2026-10-31 | **TD corrigés dans des pages à part** (`td/tdNN-slug.qmd`), comme les annales : énoncé découpé question par question, sous chaque question la correction d'Armand (`.notes`), le corrigé d'un tiers (`.notes-externes`), les explications de Claude (`.complement`). Les chapitres ne contiennent plus les corrections de TD, seulement une section « Exercices du TD » qui renvoie aux pages ; les labels `exr-…` des exercices sont déplacés dans les pages de TD (flashcards : `ref: ../td/tdNN-slug.qmd#exr-…`) | Demande d'Armand (EARF1, pilote) ; à étendre aux autres matières |
| 2026-10-28 | **Refonte complète de la DA** (§ 13) : design system « Bristol 2026 » (neutres zinc, accent bleu, *Geist* et *Geist Mono* auto-hébergées, icônes Lucide), accueil généré par `scripts/catalogue.ts` (§ 13.7, remplace les compteurs écrits à la main), en-tête de contexte et « Pour continuer » sur les chapitres, page Annales, application de révision en mode concentration ; quatre catégories inchangées (couleurs reprises) ; classe `.attention` proposée (§ 6) | Demande d'Armand (« trop austère ») ; choix de mise en œuvre par défaut |
| 2026-12-04 | **Pas de coulisses sur le site** (§ 5.4) : citations `[id, p. N]` masquées au rendu (`assets/citations.lua`) ; détails de fabrication dans `::: {.content-hidden}` ; seuls les renvois et mises en garde utiles restent visibles | Décision d'Armand |
| 2026-12-04 | Flashcards : le champ `ref` sert aussi au lien « Voir dans le cours » de l'application (adresse de la page et ancre calculées par `scripts/flashcards.py`) ; choisir le label le plus précis | Tâche « lien Voir dans le cours » du `TODO.md` ; choix de mise en œuvre par défaut |

---

## 13. Direction artistique

**Refonte complète du 28 octobre 2026** (demande d'Armand : interface trop austère et trop « site universitaire »). Elle remplace la DA « fiche bristol » (7 et 19 octobre 2026 : papier chaud, *Literata*, trait rouge). Direction : *Modern SaaS × Editorial Minimalism × Bento UI × Academic Productivity* (références : Linear, Notion, Raycast, shadcn/ui, Vercel). Une seule DA pour le site et l'application de révision. Ce qui ne change pas : les quatre catégories (§ 5, formes, étiquettes et classes figées), les règles de contenu.

### 13.1 Source unique : les jetons

- Couleurs, polices, échelle typographique, espacements, rayons, ombres, durées et icônes : **une seule fois**, en variables CSS, dans `assets/bristol-tokens.css`.
- `assets/bristol.scss` (thème Quarto) et `revision/index.html` n'écrivent **aucune couleur en dur** : ils utilisent `var(--…)`. Seule exception : `$primary` passé à Bootstrap pour ses calculs internes.
- Ajouter ou changer un jeton = le modifier dans ce fichier (les blocs clair et sombre sont écrits plusieurs fois : `architecture.md` § 4.2), puis le signaler ici.
- Exception assumée (inchangée) : les figures SVG gardent leurs couleurs fixes ; en mode sombre, elles sont posées sur un fond blanc (`--figure-bg`, `--figure-pad`).

### 13.2 Palette

| Rôle | Jetons | Clair | Sombre |
|---|---|---|---|
| Fond de page | `--bg` | `#FAFAFA` | `#09090B` |
| Surfaces (cartes, panneaux) | `--surface`, `--surface-2`, `--surface-3` | `#FFFFFF` / `#F4F4F5` / `#E4E4E7` | `#111113` / `#18181B` / `#27272A` |
| Texte | `--text`, `--text-secondary`, `--text-muted`, `--text-subtle` | `#18181B` / `#3F3F46` / `#71717A` / `#A1A1AA` | `#FAFAFA` / `#D4D4D8` / `#A1A1AA` / `#71717A` |
| Bordures | `--border`, `--border-strong` | `#E4E4E7` / `#D4D4D8` | `#27272A` / `#3F3F46` |
| Accent (liens, actif, focus) | `--accent`, `--accent-text`, `--accent-soft`, `--ring` | `#2563EB` | `#3B82F6` (liens `#6EA8FE`) |
| États | `--success`, `--warning`, `--danger` | vert, ambre, rouge | versions claires |

- `--text-subtle` est **décoratif** (contraste < 4,5) : jamais pour un texte à lire.
- Un seul accent, le bleu. L'action principale d'une page est en **encre pleine** (bouton noir en clair, blanc en sombre) ; le bleu sert aux liens, à l'élément actif et au focus.
- Pas de dégradé spectaculaire, pas de *glassmorphism* (seule la barre de navigation est translucide, flou léger), ombres presque invisibles (`--shadow-xs` à `--shadow-lg`).

### 13.3 Typographie, espacements, mouvement

| Rôle | Jeton | Valeur |
|---|---|---|
| Interface et lecture | `--sans` | *Geist* (variable, auto-hébergée dans `assets/fonts/`, SIL OFL) |
| Codes de matières, numéros de section, raccourcis, code | `--mono` | *Geist Mono* |
| Texte des cours | `--font-size-reading`, `--line-height-reading` | 17 px, interligne 1,72 ; largeur `--measure` 46 rem |
| Interface | `--text-base` | 15 px ; échelle `--text-xs` (12) … `--text-4xl` |
| Titres | graisse 600-650, `--tracking-tight` (-0,022 em) ; H1 de page 36 px ; H2 28 px ; H3 22 px ; numéros de section en *Geist Mono* atténué |
| Petites étiquettes (« Sur cette page », « Cours ») | `--text-xs`, capitales, `--tracking-caps` |
| Espacements | `--space-1` … `--space-11` | multiples de 4 px (0,25 → 5 rem) |
| Rayons | `--radius-xs` … `--radius-lg` | 4 / 6 / 10 / 14 px |
| Mouvement | `--dur-fast`, `--dur`, `--ease` | 150 et 200 ms ; tout est coupé si `prefers-reduced-motion` |

### 13.4 Les quatre catégories

Formes, étiquettes et symboles **inchangés** (§ 5) : filet plein bleu `✎ Notes de cours` (3 px), filet double ardoise `✎ Notes externes` (5 px double), filet gris pointillé `+ Complément` (2 px), filet orange `? À vérifier` (3 px ; 1,5 px et `✓ Corrigé` si tranché). Couleurs reprises dans la nouvelle palette, mêmes familles :

| Catégorie | Jetons | Clair | Sombre |
|---|---|---|---|
| Notes de cours | `--cat-notes`, `--cat-notes-bg` | `#2F54C8` | `#8EA8F5` |
| Notes externes | `--cat-notes-ext`, `--cat-notes-ext-bg` | `#51607E` | `#A9B6CF` |
| Complément | `--cat-complement`, `--cat-complement-ink`, `--cat-complement-bg` | `#7E889B` (inchangé, = pointillés des figures) / `#5B6170` | `#7F8797` / `#B4BAC6` |
| À vérifier | `--cat-verifier`, `--cat-verifier-bg` | `#C2410C` | `#FB923C` |

### 13.5 Composants

- **Environnements de cours** (§ 6) : encadré complet à bordure fine, icône Lucide et teinte très légère par type — définition (livre, bleu), théorème/propriété/corollaire (sigma, violet), exemple (ampoule, vert d'eau), exercice (crayon, bleu ciel) ; jetons `--env-…`. Les catégories gardent un filet à gauche : les deux systèmes ne se confondent pas. Démonstration : filet fin à gauche, `∎` final ; solution et remarque : même forme, sans `∎`.
- **À retenir** : la section `## À retenir {#sec-retenir-…}` (§ 6) s'affiche en panneau de synthèse (icône signet).
- **Cartes** : surface blanche, bordure `--border`, rayon 10-14 px, ombre `--shadow-xs` ; au survol, bordure plus marquée, ombre `--shadow-md`, déplacement de 1 px.
- **Boutons** : principal (encre pleine), secondaire (surface + bordure), discret (sans bordure), danger. Hauteur 36 px.
- **Pastilles de statut** (§ 4) : point coloré + libellé, bordure fine (vert : validé, bleu : vérifié, ambre : rédigé, gris : brouillon).
- **Icônes** : Lucide uniquement, en masques CSS (`<span class="i i-book">`), couleur `currentColor`.
- **Focus** : anneau `--ring` de 2 px sur tout élément au clavier.

### 13.6 Mode sombre

Inchangé dans le principe : suit le système, ou le choix du bouton (soleil/lune) mémorisé dans `localStorage` « `quarto-color-scheme` », **commun au site et à l'application**. Changement : la carte de révision n'est plus un papier clair en mode sombre ; elle suit la surface sombre.

### 13.7 Navigation et pages

- **Barre de navigation** (site et application, même dessin) : marque « Bristol » (carré bleu en forme de fiche + mot), **Matières**, **Annales**, **Révisions** ; à droite, mode sombre et recherche (champ « Rechercher… », Ctrl/⌘ K, aussi `/`). « Conventions de lecture » passe dans le pied de page. Les liens de `revision/index.html` sont à garder alignés sur `website.navbar`.
- **Accueil** (`index.qmd`) : introduction courte, champ de recherche, 4 tuiles (Reprendre, Flashcards, Annales, Matières), bibliothèque des matières (filtres par domaine, filtre texte instantané). Les matières qui ont du contenu sont des cartes (code en mono, domaine, nom, état, ressources disponibles) ; les autres sont une liste compacte « En préparation ». Tout est **généré** par `scripts/catalogue.ts` (`architecture.md` § 4.4) : plus de compteur écrit à la main. Classement par domaine : `matieres/domaines.json`.
- **Reprise et progression** : seulement à partir de ce que le navigateur a réellement enregistré (dernier chapitre ouvert, cartes dues de l'application). Sans historique, la tuile le dit ; **jamais de progression fictive**.
- **Chapitre** : en-tête de contexte (code et nom de la matière en lien, « Chapitre N sur M », état du contenu : *Validé*, *Vérifié, en attente de validation*, *Rédigé, non encore vérifié*), barre de progression de lecture, sommaire à droite, précédent/suivant en cartes, section **« Pour continuer »** (flashcards du paquet de la matière, avec le nombre de cartes issues du chapitre ; annales de la matière ; retour à la matière). La révision d'un seul chapitre n'existe pas encore dans l'application : le lien ouvre le paquet de la matière.
- **Fiche matière** : accès rapides en tête (commencer le cours, annales, fiches, flashcards) ou état vide si rien n'est encore rédigé.
- **Annales** (`annales.qmd`) : toutes les annales corrigées, groupées par matière.
- **Application de révision** : liste des paquets en tableau (nouvelles / en cours / à revoir), paquets vides repliés, résumé du jour ; séance en **mode concentration** (barre du site masquée, carte centrée, réponse révélée sous la question, barre de progression de la séance, 4 réponses colorées avec l'intervalle, raccourcis rappelés). Liens profonds : `revision/index.html#reviser=<paquet>.json` (lance la séance), `#paquet=<paquet>.json` (ouvre le paquet). Planification SM-2, stockage et fusion des paquets : **inchangés**.

---

## 14. Questions à Armand et choix par défaut

Règle fixée par Armand le 7 octobre 2026, valable pour tous les chapitres suivants.

### 14.1 Choix appliqués sans question

Pour les **choix de forme, de figures et de rédaction**, Claude applique lui-même sa réponse par défaut, sans attendre de validation. Exemples :

- plan du chapitre, ordre des notions, découpage en sections ;
- catégorie d'un passage quand elle découle des règles (§ 5 et `CONTEXTE_PROJET.md` § 7) ;
- compléments d'explication (bloc *Complément*) : étape de calcul, hypothèse implicite, nom usuel d'une notion ;
- présentation des quiz en exercices, fautes d'orthographe sans effet sur le sens (§ 5.3) ;
- figures : outil, forme choisie pour une illustration, paramètres d'une simulation, normalisation des axes, fusion ou omission d'une figure redondante.

Chaque choix est **listé dans le rapport d'analyse du chapitre** (section « Choix appliqués par défaut »), avec sa justification, pour qu'Armand puisse le revoir à la validation. Un choix qui concerne une figure est aussi signalé dans sa légende (§ 9).

### 14.2 Questions bloquantes

Claude ne pose à Armand que les questions **bloquantes** :

- **lecture douteuse des notes** : mot, indice, signe, exposant ou schéma illisible ou ambigu ;
- **contradiction entre sources** (support, notes, TD…) ;
- **erreur qui touche au sens** : formule, valeur, unité, réponse de quiz, définition.

Ces points passent toujours par un bloc *À vérifier* tant qu'ils ne sont pas tranchés (§ 5.2). Les règles de fond ne changent pas : ne rien inventer, ne rien corriger silencieusement (`CONTEXTE_PROJET.md` § 19). Une information manquante qui ne relève d'aucun de ces trois cas est signalée dans le cours (bloc *Notes de cours* ou *Complément* selon le cas) et dans le rapport, sans question.

