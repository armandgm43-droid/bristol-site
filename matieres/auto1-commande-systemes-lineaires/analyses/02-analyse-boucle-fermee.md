# AUTO1 ch. 2 — Analyse de la commande en boucle fermée : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 14-34 |
| `td2` | `sources/auto1/td/td02-abaque-nichols.pdf` | officielle | p. 1 (scan annoté, sans questions) |
| `td3` | `sources/auto1/td/td03-suite-cdc-pi-pid.pdf` | officielle | p. 1-2 (énoncé, q. 1.1-1.3) |
| `corrige-2023-pidf-moteur` | `sources/auto1/corriges/2023-td-commande-pidf-moteur.pdf` | externe | p. 1 |

v01 comparée à v03 : seuls les intitulés de la p. 15 diffèrent (« Fonction régulation » → « … par rapport aux perturbations de commande / de sortie », « Fonction de sensibilité » → « … relative à la consigne / aux perturbations ») ; les intitulés v03 sont repris.

## 2. Contenu repris

p. 14 (notations, proportionnalité et superposition), p. 15-17 (sept fonctions de transfert et leurs calculs, y compris $U'/P_u$ et $U'/P_s$), p. 18-20 (forme canonique, valeur finale, tableau des erreurs), p. 21-25 (rejet des perturbations de sortie et de commande), p. 26-28 (trois méthodes, marges, degré de stabilité, tableau $D_1$/$M_\varphi$), p. 29 (rapidité, $t_r = 3/\omega_u$), p. 30-32 (pic de commande), p. 33 (filtrage), p. 34 (les quatre actions, repris dans le tableau bilan). Les figures des p. 27-29 (Bode, Nichols, schéma $H$) sont recalculées sur l'exemple du TD 1.

TD : TD 3 exercice 3, q. 1.1 à 1.3 (analyse sans calcul ; la synthèse est au ch. 3) ; TD 2 (abaque de Black annoté).

## 3. Blocs *À vérifier*

| id | Question | Décision |
|---|---|---|
| `av-retard-td2` (levé) | TD 2 : valeur manuscrite du retard, lue « $e^{-0{,}03j\omega}$ » | lecture retenue (chiffres lisibles, pas d'autre lecture plausible ; non recoupée par la position des points sur l'abaque) ; pas une erreur : bloc levé, contenu réintégré en *Complément* avec la mention « lecture la plus probable, à confirmer sur l'original » |

## 4. Corrections de forme

- p. 18 : « pout t tendant vers l'infini » → « pour $t$ tendant vers l'infini ».
- p. 26 : « on vérifie si les conditions établies par Routh soient vérifiés » → reformulé.
- p. 23 : « $S(p)/P_u(p) = G(p)/(1 + B(p))$ » ($B$ pour $\beta$) → $\beta$.

## 5. Choix par défaut

- Figures recalculées (matplotlib) sur l'exemple du TD 1 avec $C_0 = 0{,}023$ : F3 marges dans Bode, F4 $|\beta|$ et $|H|$.
- F5 courbe $D_1(M_\varphi)$ d'une boucle canonique du second ordre (*Complément*, pointillés gris) avec les deux points du tableau du support.
- F6 lieux de Black du TD 2 recalculés ; marges calculées en *Complément*.
- *Compléments* : mnémotechnique du dénominateur commun ; sens du retard $T$ ; cas $i = 0$ du rejet de $p_u$ ; formule $|H(j\omega_u)| = 1/(2\sin(M_\varphi/2))$ et portée de « $\omega_u \approx$ coupure à $-6$ dB » (vers $2\omega_u$ dans l'exemple : ordre de grandeur, pas une erreur).
- TD 3 q. 1.1-1.3 rangées dans ce chapitre (analyse), q. 1.4-2.3 au ch. 3 ; solutions de Claude en *Complément*, corrigé de l'ancien élève en *Notes externes*.

## 6. Vérification (étape 6)

- Toutes les diapositives p. 14-34 reprises.
- Recalculs : marges de l'exemple ($\omega_u = 25{,}1$ rad/s, $M_\varphi = 60{,}5°$, $\omega_{-180} = 67{,}9$ rad/s, $M_G = 15{,}3$ dB) ; boucle fermée ($|H(0)| = -2{,}2$ dB, $\omega_r = 29{,}2$ rad/s, $Q = 2{,}4$ dB, $-6$ dB à 48,9 rad/s) ; second ordre canonique (45° → $z = 0{,}42$, $D_1 = 23{,}4\ \%$ ; 60° → $z = 0{,}61$, $D_1 = 8{,}8\ \%$) ; TD 2 ($\omega_u = 6{,}08$ rad/s, $M_\varphi = 22{,}3°$, avec retard $11{,}9°$, $M_G = 6{,}5$ dB à 9 rad/s).
- Calcul de la p. 25 ($p^{i-j} = p^k$) vérifié ; tableau des erreurs p. 20 vérifié.
- Références croisées contrôlées par script. Rendu Quarto non lancé (Quarto absent du PC).

## 7. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; 31 cartes (`flashcards/02-analyse-boucle-fermee.yml`), statut `flashcards`.
