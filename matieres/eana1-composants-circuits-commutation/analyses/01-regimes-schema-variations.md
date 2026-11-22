# EANA1 ch. 1 — Régimes de commutation et schéma aux variations : rapport d'analyse

> Session du 21 novembre 2026, étapes 2 à 8 (analyse, rédaction, figures, vérification, validation déléguée, flashcards).
> Document de travail (`.md`, non rendu). Pages = pages du PDF.

## 1. Sources

| id | Fichier | Nature | Pages utilisées | Remarque |
|---|---|---|---|---|
| `notes-2023` | `notes/2023-notes-cours.pdf` | externe | 1 | Notes manuscrites d'un ancien élève (promotion 2023), titrées « Composants et circuits de commutation 1/2 ». Page 2 **blanche** (feuille quadrillée vierge). Lue à 200 et 300 dpi. |
| `sujet-2022-2023` | `annales/2022-2023-partiel-p1.jpg` | officielle | 1 | Exercices I (schéma aux variations) et II (schéma instantané) : vocabulaire et enchaînement des questions ; ex. I repris en exemple. |
| `sujet-2017-2018` | `annales/2017-2018-partiel.pdf` | officielle | 1 | Exercices I et II : idem ; ex. II repris en exemple. |

Aucun support officiel. Les autres annales (2013-2014, 2014-2015, 2015-2016, ex. III de 2022-2023, ex. III-IV de 2017-2018) portent sur des sujets sans source de cours (inventaire § 3).

## 2. Contenu de la page de notes et correspondance avec le chapitre

| Passage des notes (p. 1, de haut en bas) | Section du chapitre |
|---|---|
| « $\Delta V_{C_2}$ est à la fois un potentiel et une diff de potentiel » | `sec-potentiel-ddp` |
| (rouge) « Une capacité non soumise à un potentiel se déchargera à travers sa résistance de fuite après un certain temps » | `sec-potentiel-ddp` |
| Exemple : $t = 0^-$ (C déchargé, repos), potentiels de part et d'autre de l'interrupteur ; $t = 0^+$ ($\Delta V_C(0^+) = \Delta V_C(0^-) = 0 \Rightarrow V_{out} = U$, régime impulsionnel) ; $t > 0$ transitoire ; $t = +\infty$ permanent | `sec-exemple-regimes`, `def-regime-*` |
| (rouge) « On s'intéressera surtout aux régimes impulsionnel, transitoire et permanent » ; « régime impulsionnel = régime des transitions instantanées » | `sec-exemple-regimes`, `def-regime-impulsionnel` |
| « Schéma aux variations » : en RI, C ⇔ fil, L ⇔ interrupteur ouvert ; en RP, C ⇔ interrupteur ouvert, L ⇔ fil | `sec-equivalences`, `fig-equivalences-variations` |
| « Tous les potentiels invariants = cc (sauf alim commutée) » ; source $U$ ⇔ fil + $\delta U = U(0^+) - U(0^-)$ ; source $I$ ⇔ interrupteur ouvert + $\delta I = I(0^+) - I(0^-)$ | `sec-equivalences`, `eq-saut` |

Tout le contenu de la page est repris. Rien n'est redondant.

**Ce qui manque dans les notes** (signalé dans le cours, sans question, conventions § 14.2) : le schéma du circuit de l'exemple (non recopié) ; le circuit d'où vient $C_2$ ; la suite du cours (« 1/2 » : la partie 2 n'existe pas dans les sources).

## 3. Blocs *À vérifier*

Deux points de lecture ont été examinés ; tous deux sont des **non-erreurs**, blocs levés (contenu réintégré en *Notes externes*), validation déléguée par Armand (2026-11-21). Aucun bloc ne reste dans le chapitre, ni ouvert ni tranché.

| id | Point | Décision |
|---|---|---|
| `av-indice-delta-vc2` | Indice de « $\Delta V_{c_2}$ » (1re ligne) : « 2 » ou « z » ? | Lu « 2 » (même tracé que le « 2 » du titre « 1/2 ») ; noté $\Delta V_{C_2}$. Non-erreur : bloc levé. |
| `av-source-courant-invariante` | Équivalent dessiné de la source de courant $I$ : interrupteur ouvert, ou fermé ? | Interrupteur ouvert (lame écartée du contact, même tracé que l'inductance en RI) ; cohérent avec la dualité tension/courant (source de courant éteinte = circuit ouvert). Non-erreur : bloc levé. |

Les identifiants `av-indice-delta-vc2` et `av-source-courant-invariante` sont consommés et ne seront pas réutilisés.

## 4. Corrections de forme (sans bloc, conventions § 5.3)

| Source | Texte d'origine | Texte retenu |
|---|---|---|
| notes p. 1, titre | « Composants et circuits de commutations » | « … de commutation » (intitulé de la matière) |
| notes p. 1 | « diff de potentiel », « cc », « alim », « RI », « RP » | « différence de potentiel », « court-circuit », « alimentation », « régime impulsionnel », « régime permanent » |
| notes p. 1 | « ΔVc (t) = 0 avant t = 0⁻ » | repris tel quel (sens : jusqu'à $0^-$) |

## 5. Choix par défaut (conventions § 14)

- **Plan** : un seul chapitre (la page de notes forme un tout : régimes puis schéma aux variations) ; ordre des notes conservé, avec la propriété de continuité placée avant le schéma aux variations, qui en découle.
- **Circuit de l'exemple** : reconstruit comme hypothèse (source, interrupteur, $C$ série, $R$ à la masse), le plus simple compatible avec toutes les affirmations des notes ; présenté en *Complément* et dessiné entièrement en pointillés gris.
- **Compléments ajoutés** : sens de la remarque sur $\Delta V_{C_2}$ ; modèle de la résistance de fuite ; régime permanent continu et formule du premier ordre (`eq-transitoire-premier-ordre`) ; propriété de continuité (`prp-continuite`) et sa justification énergétique ; lecture des équivalences par la superposition ; méthode en quatre étapes (`eq-superposition-variations`), calquée sur l'enchaînement officiel des questions des partiels ; schéma instantané (terme officiel des sujets, absent des notes).
- **Notations** : $\Delta$ pour une différence de potentiel, $\delta$ pour un saut (comme les notes et le sujet 2022-2023 ; le sujet 2017-2018 note le saut $\Delta V_s$ : correspondance dans la fiche matière).
- **Exemples** : deux exercices de partiel affichés par l'image de leur énoncé (découpes existantes de `annales/sujets/`), solution résumée en *Complément* avec renvoi au corrigé détaillé de la page d'annale. Pas de nouvelle page d'annale.
- **Figures** : deux figures matplotlib (`01-regimes-chronogramme`, `01-equivalences-variations`) ; dans la seconde, les mentions « $\delta U = 0$ : court-circuit » et « $\delta I = 0$ : circuit ouvert » sont ajoutées (légende).
- **Enseignant** : inconnu (« À compléter »), les notes ne le nomment pas.

## 6. Vérification (étape 6)

- Tout le contenu de la page 1 est présent (§ 2) ; catégories : notes en `.notes-externes` avec citation de page, ajouts en `.complement`, aucune imbrication de catégories.
- Résultats recalculés : RC série ($V_{out}(0^+) = U$, $V_{out}(\infty) = 0$) ; exemple 2022-2023 ($\delta V_{out} = \delta V_{in}/4$, $V_{out}(0^+) = 10{,}25$ V) ; exemple 2017-2018 ($V_s(0^-) = 4$ V, $\Delta V_C(0^-) = -4$ V, $V_s(0^+) = 16$ V) : identiques aux corrigés des pages d'annales.
- Références : labels uniques dans la matière (contrôle par script sur tous les `.qmd` d'EANA1), toutes les références `@…` internes résolues, liens vers les annales et images existants ; blocs `:::` équilibrés.
- Flashcards : `python3 scripts/flashcards.py --verifier` sans erreur (15 cartes EANA1).

## 7. Validation (étape 7)

Validation **déléguée par Armand** (2026-11-21, consigne « continue jusqu'à avoir fait tous les cours ») : statut passé à `valide`, puis à `flashcards` après génération des 15 cartes. À relire par Armand en priorité : le circuit supposé de l'exemple (§ 5) et la section sur le schéma instantané (entièrement en *Complément*).
