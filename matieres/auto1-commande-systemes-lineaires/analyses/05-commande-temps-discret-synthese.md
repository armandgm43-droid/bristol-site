# AUTO1 ch. 5 — Commande à temps discret et synthèse fréquentielle d'un régulateur discret : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 10, 12 (objectifs, plan § 10-11, § 13) |
| `synthese-freq` | `sources/auto1/support/synthese-frequentielle-correcteurs.pdf` | officielle | p. 1-8 (scan lu sur image) ; p. 9 = doublon de la p. 1 |
| `notes-2023-cours-ancien` | `sources/auto1/support/note-de-cours-melchior-ancienne-version.pdf` | externe | p. 76-91 (voir rapport du ch. 4, § 1, pour la nature) |
| `notes-2023-fiche` | `sources/auto1/notes/2023-fiche-synthese.pdf` | externe | p. 15 ($w = w'T/2$) |
| `corrige-2023-td4` | `sources/auto1/corriges/2023-td04-boucle-de-commande.pdf` | externe | p. 1-3 |

`synthese-freq` : la pagination imprimée saute de 5 à 8 (PDF p. 6 = abaque des échelles $\nu$, $\nu'$, $\omega$ sur papier log, annoté à la main ; PDF p. 7 = page imprimée 8). La page imprimée **7 semble manquer** (section 2.6 ou figure éventuelle). La p. 6 manuscrite (sur un support officiel, auteur inconnu) n'est pas citée comme texte : elle est seulement redessinée sous forme de courbe calculée (F17).

## 2. Contenu repris

- Schéma de principe et d'étude [synthese-freq, p. 1 ; notes p. 76-78], bloqueur d'ordre zéro, $G_0(p)$, $G_0(z)$ [synthese-freq, p. 7 ; notes p. 80] → F14, F15.
- Fonction de transfert discrète de la boucle et exemple $K/(p(p+4))$, $T = 0{,}1$ s [notes p. 78-80].
- TD 4 (corrigé externe, sans énoncé) → F16.
- Approximation en $\Delta$ : définition, méthodologie (fig. 3), limites [synthese-freq, p. 1-3] ; méthodologie détaillée et exemple PD [notes p. 81-85].
- Transformation en W : définition, démonstration de $\nu$, méthodologie (fig. 4), stabilité [synthese-freq, p. 3-5] ; comparaison des échelles [notes p. 85-87] → F17.
- Tustin : définition [synthese-freq, p. 4] ; échelles [notes p. 88-89] ; $w = w'T/2$ [notes-2023-fiche, p. 15].
- Exemple d'application [synthese-freq, p. 7-8] et version détaillée des notes [p. 89-91].
- § 13 « Exemples / TD » : renvoi aux partiels AU205 corrigés.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-h-exemple-k` | notes p. 80 : $H(z)$, caractère douteux (« 2 » ou « k ») et numérateur sans $K$ | corrigé : $H(z) = \frac{K(0{,}07z + 0{,}06)}{16z^2 + (0{,}07K - 26{,}72)z + (0{,}06K + 10{,}72)}$ |
| `av-h-td4-numerateur` | corrigé TD 4 p. 1 : $H(z)$ sans le facteur $z$ au numérateur | corrigé : $\frac{1{,}26z}{z^2 - 0{,}1z + 0{,}37}$ |
| `av-amplitude-td4` | corrigé TD 4 p. 2 : $A = 0{,}658$, $\varphi = 0{,}41$ | corrigé : $A = 0{,}684$, $\varphi = 0{,}397$ ; $s[mT] = [1 + 1{,}13(0{,}607)^m\sin(1{,}485m - 1{,}088)]u[(m-1)T]$ |
| `av-g0z-exposant-notes` | notes p. 89 : $1{,}96698\cdot10^{-2}$ | corrigé : $10^{-3}$ (support et calcul) |
| `av-coefficient-cz-notes` | notes p. 91 : 1,87693 / 1,877093 | corrigé : 1,8769 (recalcul) |

Non-erreurs (sans bloc) : correcteur du support $0{,}48(1 + w'/2{,}9)/(1 + w'/12{,}3)$ moins précis que celui des notes ($0{,}46$, $2{,}86$, $12{,}59$) mais conforme au cahier des charges à l'arrondi près (marge 59,1°, $|CG_0| = 1{,}02$) : comparaison en *Complément*. Tableau des valeurs du TD 4 (1,37 au lieu de 1,395 en $m = 2$) : arrondi, signalé dans la figure et l'AV.

## 4. Corrections de forme

- Notes : numérotation « 11 - Synthèse fréquentielle » suivie de « 10.1 », « 10.2 », « 10.3 » (sous-sections) ; le plan officiel numérote 11.1-11.3 : les titres du chapitre suivent le plan, sans numéros.
- Notes p. 76 : « on peut considérés » → « considérer ».
- Support : « équation réccurente » → « récurrente » ; « différentiel » → « différentielle » ; « rd/s » → « rad/s » ; « tg », « th » → $\tan$, $\operatorname{th}$.
- Notes p. 79 : première ligne « $\varepsilon^*(p) = E(p) - F(p)S(p)$ » (astérisque mal placé, corrigé à la ligne suivante des notes) : écrite directement sous la forme non échantillonnée $\varepsilon(p) = E(p) - F(p)S(p)$.

## 5. Choix par défaut

- Notations harmonisées : $e$, $s$, $T$ (support : $r$, $y$, $T_e$).
- Figures : F14 `05-commande-numerique` (deux schémas du support redessinés) ; F15 `05-bloqueur` ; F16 `05-td4-reponse` (calcul, *Complément*) ; F17 `05-echelles-w-tustin` (les axes gradués des notes et de l'abaque remplacés par la courbe $\nu'(\omega)$, axe secondaire $\nu$).
- TD 4 placé au ch. 5 (boucle discrète), comme le renvoi des notes depuis le § 8.
- *Compléments* : sources et notations ; échelon $u$ dans $b_0$ ; bloqueur ≈ retard $T/2$ ; vérification de l'exemple $K/(p(p+4))$ ; vérification et lecture du TD 4 (pôles, 4 échantillons par pseudo-période, absence de bloqueur dans son schéma) ; lecture de l'équation récurrente ; vérification de l'exemple $\Delta$ ; pourquoi la transformation en W marche ; critère de stabilité et zéro instable ; lien W/Tustin et `c2d` ; vérifications et comparaison des trois correcteurs.

## 6. Vérification (étape 6)

- Recalculs (Python, numpy/sympy) : $\mathcal{Z}[B_0G]$ de l'exemple ($0{,}0703$, $0{,}0616$, $0{,}6703$) ; TD 4 ($H(1) = 1$, récurrence 0 ; 1,264 ; 1,395 ; 0,944 ; 0,849 ; 1,005 ; 1,056, identification $A$, $\varphi$) ; exemple $\Delta$ (0,22 dB, $-157{,}4°$, $a = 4{,}02$, $C_0 = 0{,}4875$, coefficients 1,8025, 1,75, 0,8929) ; $G_0(z)$ ($1{,}98344\cdot10^{-3}$, $1{,}96698\cdot10^{-3}$, $0{,}97531$), $G_0(w)$ factorisé exactement (zéros $1$ et $-240{,}0$, pôles $0$ et $-0{,}0125$, gain 0,08), $G_0$ à $\nu'_u = 6$ ($0{,}219$ dB, $-159{,}1°$) ; correcteurs des notes (W et Tustin) et du support.
- Contrôles par script identiques au ch. 4. Rendu Quarto non vérifié.

## 7. Validation et flashcards

Validation déléguée par Armand (2026-11-21) : statut `valide`, puis 19 cartes `flashcards/05-commande-temps-discret-synthese.yml`, statut `flashcards`.
