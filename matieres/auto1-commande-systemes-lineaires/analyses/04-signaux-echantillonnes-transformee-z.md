# AUTO1 ch. 4 — Signaux échantillonnés et transformée en Z : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (« continue jusqu'à avoir fait tous les cours »).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 10 (objectifs « en discret »), p. 12 (plan § 7-13) |
| `table-z` | `sources/auto1/support/table-transformees-z.pdf` | officielle | p. 1 (table principale), p. 2-4 (table détaillée, Z modifiée) |
| `notes-2023-cours-ancien` | `sources/auto1/support/note-de-cours-melchior-ancienne-version.pdf` | **externe** | p. 71-75 (pages manuscrites § 7-9) |
| `notes-2023-tz` | `sources/auto1/notes/2023-table-transformee-z.pdf` | externe | p. 1-2 (démonstrations manuscrites) ; p. 3-6 = copie de `table-z` |
| `corrige-2023-td2` | `sources/auto1/corriges/2023-td02-transformee-z.pdf` | externe | p. 1-3 |

**Nature des pages manuscrites p. 71-91 de `cours-ancien`** : la consigne de la session les décrivait comme du contenu officiel (version antérieure). À la lecture, ce sont des pages de **papier quadrillé manuscrites** (tablette, PDF produit sous iOS en novembre 2023), de la même écriture, avec les mêmes surligneurs, que les corrigés `corriges/2023-td02…` et `2023-td04…` de l'ancien élève ; les p. 1-70 sont tapées (note de cours). La fiche matière les disait déjà « probablement les notes de l'ancien élève ». Choix appliqué : nature `externe`, id distinct `notes-2023-cours-ancien`, contenu en *Notes externes*. Présenter ces pages comme le texte de l'enseignant aurait enfreint la règle de traçabilité. **À confirmer par Armand** (si elles sont en fait de P. Melchior, il suffit de changer la nature et de passer les blocs `.notes-externes` en texte normal).

## 2. Contenu repris

- § 7.1-7.2 (p. 71) : définition de $s^*(t)$, propriétés, peigne, deux représentations de l'échantillonneur → @def-signal-echantillonne, F11.
- § 7.3-7.4 (p. 72) : $S^*(p)$, définition de la transformée en Z, $S(z) = S^*(p)$, $z = e^{Tp}$.
- § 7.5 (p. 72-74) : avance/retard, linéarité, produit, $\mathcal{Z}[F(p)E^*(p)] = F(z)E(z)$ avec sa justification, remarque des blocs en série.
- § 8 (p. 74-75) : réponse fréquentielle d'un filtre numérique.
- § 9 (p. 75) : choix de la fréquence d'échantillonnage, règle et exemple → F12.
- `table-z` p. 1 reproduite (tableau) ; p. 2-4 résumées (définitions, Z modifiée, liste des entrées).
- `notes-2023-tz` p. 1-2 : démonstrations (échelon, Dirac, exponentielle, sinus, sinus amorti).
- TD 2 (corrigé externe, sans énoncé) : séquences finies, deux transformées inverses → section « Exercices du TD », F13.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-produit-transformees-z` | notes p. 73 : « $\mathcal{Z}[S_1S_2] \neq \mathcal{Z}[S_1]\mathcal{Z}[S_2] \neq S_1(z)S_2(z)$ » | corrigé : second signe « $=$ » |
| `av-table-z-te-at` | `table-z` p. 1 : dénominateur $(z - e^{-a})^2$ pour $te^{-at}$ | corrigé : $(z - e^{-aT})^2$ (confirmé par la p. 2 du même document) |
| `av-phase-reponse-discrete` | notes p. 74 : « $\phi = \arg[F(e^{j\omega T})] = e^{j\omega T}$ » | corrigé : $\phi = \operatorname{Arg} F(e^{j\omega T})$ en posant $z = e^{j\omega T}$ |

Lectures douteuses levées (pas d'erreur, choix signalé dans un *Complément*) : indices $f_{c1}$/$f_{c2}$ de la règle p. 75 ; unité de « $f_c = 1{,}6$ » p. 75 (la plage 160-1600 Hz impose 1,6 Hz) ; bornes de l'échelon dans `notes-2023-tz` p. 1 (« $m \leq 0$ » peu lisible, lu $m < 0$).

## 4. Corrections de forme

- Notes p. 71 : « échantillonnée » / « échantillonneur » orthographes variables → uniformisées ; « l'énergie » gardé entre guillemets, interprété en *Complément*.
- Notes p. 75 : « L'échantillonnage ne doit changer » → « ne doit pas changer » (négation manquante évidente).
- Corrigé TD 2 : la seconde partie est intitulée « TD 3 : transformée en z inverse » dans le fichier du TD 2 : signalé dans le texte, pas renommée.

## 5. Choix par défaut

- Notation $T$ (notes, partiels) plutôt que $T_e$ (table, support de synthèse), $\omega_e = 2\pi/T$ ; correspondance donnée dans un *Complément* et dans la fiche matière.
- Figures (matplotlib) : F11 `04-echantillonnage` (signal choisi par Claude) ; F12 `04-choix-te` (plages de $f_e$ ajoutées en gris) ; F13 `04-td2-inverse` (calcul de Claude, *Complément*).
- *Compléments* : origine du contenu ; lecture de « énergie finie » ; transformée unilatérale et avance ; règle d'usage du produit ; utilité de la Z modifiée (déduite de sa définition) ; vérification de la table ; méthode de transformée inverse et rôle réel de `d2c` ; périodicité de $F(e^{j\omega T})$ ; portée de la règle de choix de $f_e$ (référence $f_c$ ou $f_u$, retard du bloqueur, Shannon) ; vérification du TD 2.
- Énoncés du TD 2 reconstitués à partir du corrigé (aucun énoncé fourni).

## 6. Vérification (étape 6)

- Recalculs (Python) : TD 2 q. 4 (résidu 1/0,7, $e^{-aT} = 0{,}3162$, $\omega_0T = 0{,}8861$, $A = 0{,}3416$, $\varphi = -1{,}072$ ; récurrence 0 ; 1 ; 1,4 ; 1,46 ; 1,444 → 1,4286, écart < 0,2 % avec l'expression arrondie) ; TD 2 q. 3 (deux premiers échantillons) ; formule du sinus amorti contre la table ($\varphi = 0$) ; déphasage du bloqueur à $f_e = 100 f_u$ (1,8°).
- Contrôles par script : blocs `:::` équilibrés, `$` appariés, références `@` définies dans la page, liens inter-chapitres vers des labels existants, labels uniques dans la matière, figures présentes. Rendu Quarto non vérifié (Quarto absent).

## 7. Validation et flashcards

Validation déléguée par Armand (2026-11-21) : statut `valide`, puis 15 cartes `flashcards/04-signaux-echantillonnes-transformee-z.yml` (vérifiées par `scripts/flashcards.py --verifier`), statut `flashcards`.
