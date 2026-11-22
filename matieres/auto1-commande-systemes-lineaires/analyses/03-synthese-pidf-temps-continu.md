# AUTO1 ch. 3 — Synthèse d'un régulateur PIDF en temps continu : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 34-72 (p. 73 vide) |
| `cours-ancien` | `sources/auto1/support/note-de-cours-melchior-ancienne-version.pdf` | officielle | p. 61 (nom « PIDnF »), p. 68 |
| `td1-1` | `sources/auto1/td/td01-1-synthese-pi.pdf` | officielle | p. 1-7 (exemple 1, q. 1-8, éléments de correction, Bode et Nichols) |
| `td1-2` | `sources/auto1/td/td01-2-synthese-pd.pdf` | officielle | p. 1-3 (q. 9, exemple 2) |
| `td3` | `sources/auto1/td/td03-suite-cdc-pi-pid.pdf` | officielle | p. 1-4 (q. 1.4-2.3, éléments de correction) |
| `notes-2023-fiche` | `sources/auto1/notes/2023-fiche-synthese.pdf` | externe | p. 6-7 (tableaux I et F) |
| `notes-2023-pd` | `sources/auto1/notes/2023-notes-synthese-pd.pdf` | externe | p. 1 |
| `corrige-2023-pidf-moteur` | `sources/auto1/corriges/2023-td-commande-pidf-moteur.pdf` | externe | p. 4 |

## 2. Contenu repris

p. 34-36 (quatre actions, forme somme écartée, troncatures, structure PIDF, combinaisons), p. 37-39 (P : trois possibilités), p. 40-43 (I pure, I tronquée, réponse en fréquences, Bode), p. 44-48 (PI : trois méthodes), p. 49-52 (D : caractérisation, $a(\phi_m)$, modules), p. 53-55 (PD : méthode), p. 56-60 (limitations, pic, $n$ avances), p. 61-63 (F), p. 64-65 (méthode PIDF), p. 66-72 (exemple et cinq solutions). La p. 35 (texte d'un autre document collé dans la diapositive) est reprise avec sa phrase ambiguë citée et interprétée en *Complément*.

Ancienne version : même contenu, ordre D/F inversé, nom « PIDnF » (p. 61) repris, p. 68 confirme $\omega_h = 58{,}82$. Le recueil de TD ancien reprend TD 1 et TD 3 sans différence de fond (non cité).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-erreur-statique-p` | p. 38 : $\varepsilon_s = C_0G_0/(1 + C_0G_0)$ | corrigé : $\varepsilon_s = e_0/(1 + C_0G_0)$ |
| `av-notation-pulsations-pd` | p. 54 : $\omega_a$, $\omega_b$ pour les pulsations basse et haute | harmonisé : $\omega_b$ basse, $\omega_h$ haute |
| `av-omega-h-exemple` | p. 66 : $\omega_h = 58{,}82$ rad/s | corrigé : $20\sqrt{8{,}43} = 58{,}1$ rad/s |
| `av-avance-4e-solution` | p. 71 : $\phi'_m = 57{,}3°$ | corrigé : 57,0° ; tableau du support conservé, conclusions inchangées |
| `av-c0-pi-td1` | TD 1-1 q. 6 : $C_0 = 0{,}013$ | corrigé : 0,014 |
| `av-valeurs-td1-70rads` | TD 1-1 q. 8 et TD 1-2 q. 9 : $+10$ dB, $-160°$ à 70 rad/s | valeurs traitées comme données d'énoncé ; vraies valeurs ($+16{,}8$ dB, $-181{,}6°$) et solution exacte données |

Ces décisions tranchent les trois blocs ouverts de la fiche `fiches/fiche-commande-temps-continu.qmd` (non modifiée) : `av-fiche-auto1-erreur-statique-p38` → `av-erreur-statique-p` (même proposition) ; `av-fiche-auto1-valeurs-td1` → `av-valeurs-td1-70rads` (même constat, solution exacte en plus) ; `av-fiche-auto1-arrondis-pidf` → `av-omega-h-exemple` + `av-avance-4e-solution` (mêmes propositions).

## 4. Corrections de forme

- p. 36 : « Différents possibilités » → « Différentes possibilités ».
- p. 53 : « c'est_à-dire » → « c'est-à-dire ».
- p. 57, 59, 66 : « $e_0$ état l'amplitude » → « étant ».
- « Actg » → $\arctan$ partout.
- TD 1-1 q. 7 : « $\operatorname{Arg}[C(j\omega_u)G(j\omega_u)] = -180° + M_\varphi = -$ » (valeur manquante) → $-120°$ (valeur utilisée à la ligne suivante).
- TD 3 : « hâcheur » → « hacheur » ; « artcg » → $\arctan$ ; énoncé $1 + 10^{-2}p$ = correction $1 + j\omega/100$ (même facteur).
- Exemple p. 66 présenté comme « suite TD 3 » : ses données sont celles de l'exemple 2 du TD 1-2 ; les deux renvois sont donnés.

## 5. Choix par défaut

- Figures recalculées (matplotlib) : F7 Bode de $C_I$ et $C_F$ pour trois réglages ; F8 Bode de $C_D$ ($\phi_m = 45°$) ; F9 gain des régulateurs de l'exemple ($n = 1, 2, 4$) ; F10 simulation du TD 3 (*Complément*).
- *Compléments* : lecture de la phrase de la p. 35 ; étape omise du calcul de $a$ ; limite du PI ; pourquoi $n$ cellules réduisent le pic ; étapes de la méthode PIDF ; recalcul de l'exemple ; pic avec action F (majoration, gain réel 5,7 au lieu de 7,3) ; bilan des cinq solutions ; vérifications des TD et réponses aux questions sans corrigé (TD 3 1.5, 1.6, 2.2, 2.3 ; TD 1-2 q. 9 : pic et erreur statique).
- Exercices des TD intégrés dans la section « Exercices du TD » (la matière n'a pas de pages `td/`) : énoncés résumés, éléments de correction du TD en texte normal, vérifications en *Complément*, corrigé de l'ancien élève en *Notes externes*.
- Tableau des cinq solutions : valeurs du support (les écarts sont dans les blocs tranchés).

## 6. Sources externes : écarts non repris

- [corrige-2023-pidf-moteur, p. 4] : identique au TD pour 1.4 et 2.1 ; ses conclusions 1.5-1.6 sont reprises en *Notes externes*.
- [notes-2023-fiche, p. 6-7] : tableaux arrondis au dB (« 0 » pour $+0{,}17$ dB) : repris tels quels, valeurs exactes dans la légende de la F7.

## 7. Vérification (étape 6)

- Toutes les diapositives p. 34-72 reprises.
- Recalculs : TD 1 ($\omega_u = 25{,}3$ rad/s : $-120{,}0°$, $+32{,}7$ dB, $C_0 = 0{,}0232$ ; 18,4 rad/s : $-100{,}6°$, $+35{,}9$ dB ; q. 6 $C_0 = 0{,}0160$ et $0{,}0143$ ; q. 7 $\omega_i = 6{,}70$ rad/s, $C_0 = 0{,}0151$ ; 70 rad/s : $-181{,}6°$, $+16{,}8$ dB ; q. 9 avec les données du TD : $a = 2{,}464$, $\omega_b = 44{,}6$, $\omega_h = 109{,}9$, $C_0 = 0{,}201$) ; exemple PIDF (51,4°, $a = 8{,}43$, $\omega_b = 6{,}89$, $\omega_h = 58{,}1$, $C_0 = 0{,}865$, solutions 1 à 5 : $a$ = 2,561 / 1,580 / 2,117 / 11,62 / 2,842, $C_0 a^n$ = 6,43 / 6,28 / 5,33 / 8,57 / 7,11) ; TD 3 ($|G(j7{,}5)| = 0{,}426$, $-131{,}2°$, $\omega_i = 0{,}524$, $C_0 = 2{,}34$ ; $|G(j15)| = 0{,}146$, $-154{,}8°$, $a = 3{,}162$, $\omega_b = 8{,}43$, $\omega_h = 26{,}7$, $C_0 a = 12{,}7$).
- Simulation TD 3 (RK4) : PI $D_1 = 26{,}5\ \%$, $t_r = 0{,}62$ s ; PID $D_1 = 31{,}6\ \%$, $t_r = 0{,}54$ s, $u(0^+) = 12{,}7$ V.
- Références croisées contrôlées par script ; labels uniques dans la matière. Rendu Quarto non lancé (Quarto absent du PC).

## 8. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; 40 cartes (`flashcards/03-synthese-pidf-temps-continu.yml`), statut `flashcards`.
