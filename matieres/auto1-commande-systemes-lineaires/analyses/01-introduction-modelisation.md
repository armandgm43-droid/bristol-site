# AUTO1 ch. 1 — Introduction, objectifs de la commande et rappels de modélisation : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand (mandat du 19 novembre 2026).

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `cours-v03` | `sources/auto1/support/note-de-cours-melchior-v03.pdf` | officielle | p. 1-13 (p. 13 vide) |
| `cours-ancien` | `sources/auto1/support/note-de-cours-melchior-ancienne-version.pdf` | officielle | p. 2-10 (comparaison seulement) |
| `notes-2023-fiche` | `sources/auto1/notes/2023-fiche-synthese.pdf` | externe | p. 1, 14 |

## 2. Contenu repris

p. 2 (systèmes dynamiques, classes, périmètre du cours) ; p. 3-4 (boucle ouverte : script Matlab, schéma Simulink, courbes) ; p. 5 (schéma de la boucle fermée, légende de la figure 1) ; p. 6-8 (signaux d'entrée, simulations avec $C = 1$ et avec un régulateur issu du cahier des charges, repères 1-6, A, B) ; p. 9 (objectifs, régulation/asservissement, six spécifications) ; p. 10 (démarche, temps discret) ; p. 11-12 (plan). Les § 2 et 3 (« voir cours AU103 ») n'ont aucun contenu dans la note de cours : la section de rappels reprend les formules du second ordre des notes externes (p. 14), seules disponibles.

Ancienne version : même texte (« au contraire » en plus p. 2), plan de la partie discrète placé avant le § 4 (p. 10). Rien de plus.

## 3. Blocs *À vérifier*

Aucun. Les courbes des p. 4, 7 et 8 ne sont pas reproduites numériquement : le régulateur de la p. 8 n'est pas donné et les niveaux de la p. 7 ne se déduisent pas du procédé de la p. 3 sans hypothèse sur le schéma de simulation ; elles sont décrites qualitativement (pas d'erreur identifiée, donc pas de bloc).

## 4. Corrections de forme

- p. 11 et 74 (plan) : numérotation « 5.2 Commande Proportionnelle / 5.2 PI / 5.3 PD / 5.4 PIDF » différente du corps (5.2 P, 5.3 I, 5.4 D, 5.5 F, 5.6 PIDF) : le chapitre 3 suit le corps ; pas de bloc (sans effet sur le contenu).

## 5. Choix par défaut

- Titre ajusté : « Introduction, objectifs de la commande et rappels de modélisation » (le plan proposé disait « … modélisation et représentations fréquentielles », contenus absents de la note de cours) ; slug `01-introduction-modelisation`.
- F1 `01-boucle-fermee` : schéma redessiné (matplotlib), avec $u'$ de la p. 14.
- F2 `01-reponses-boucle-fermee` : simulation de Claude (*Complément*) avec le procédé de la p. 3, $C = 1$ et un PI ($\omega_u = 40$ rad/s, $M_\varphi = 45°$) ; échelle de temps 0 / 0,4 / 0,8 s au lieu de 0 / 5 / 10 s (procédé rapide). Repères 1 à 6 remplacés par des annotations en clair.
- Paramètres du procédé de la p. 3 ($\omega_n$, $z$) calculés en *Complément*.
- Formules du second ordre : bloc *Notes externes* + conditions d'application en *Complément*.

## 6. Vérification (étape 6)

- Toutes les diapositives p. 2-12 reprises (p. 13 vide).
- Recalculs : $\omega_n = \sqrt{844{,}5} = 29{,}06$ rad/s, $z = 0{,}86$ ; simulation : $C = 1$ donne $s = 0{,}5 / 1{,}0 / 1{,}5$ (erreur 50 %, chaque échelon de perturbation ajoute 0,5) ; PI : $\omega_i = 18{,}07$ rad/s, $C_0 = 2{,}307$, $D_1 = 19{,}9\ \%$, $u(0^+) = 2{,}31$.
- Formules du second ordre des notes externes : conformes aux formules classiques ($D_1$, $z(D_1)$, $\omega_p$, $t_1$, $Q$, $\omega_r$).
- Références croisées : contrôlées par script (aucune référence `@` manquante, liens inter-chapitres vers des labels existants). Rendu Quarto non lancé (Quarto absent du PC) : à faire par Armand (`quarto preview`).

## 7. Validation (étape 7) et flashcards (étape 8)

Validé le 19 novembre 2026 sur délégation d'Armand ; 12 cartes (`flashcards/01-introduction-modelisation.yml`), statut `flashcards`.
