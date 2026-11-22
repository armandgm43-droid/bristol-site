# NUMC1 ch. 1 — Technologies et familles logiques : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand du 19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation d'Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `techno` | `sources/numc1/support/technologies-familles-logiques-2024.pdf` | officielle | p. 1-22 (tout ; 2 diapositives par page, diapositives 1-5 et 11-49) |
| `td-bicmos` | `sources/numc1/td/tcin-td02-bicmos.pdf` | officielle | p. 1 (cinq schémas, sans questions) |

Aucune note de cours (ni d'Armand ni d'un tiers) pour ce chapitre. Les diapositives 6 à 10 manquent dans le polycopié (numérotation 5 → 11), sans perte apparente de contenu (le tableau de la diapositive 11 suit la diapositive 5).

## 2. Contenu repris

Toutes les diapositives : contexte More Moore (p. 1-2), caractéristiques et tableau des familles du commerce (p. 3), rappels MOS (p. 4-5), CMOS : principe, NAND/NOR, construction, propagation, Elmore, consommation statique et dynamique (p. 5-10), trois états, portes de transmission, pseudo-NMOS, Dynamic-MOS (p. 10-12), bipolaire en commutation, TTL (partie active, totem-pole, inverseur, NAND-NOR, dérivées), ECL et ECL100k (p. 12-17), BiCMOS (p. 18), SOI, FD-SOI, FinFET, multi-grilles, SiGe, OFET (p. 19-22). Les schémas de transistors détaillés (TTL, ECL100k, BiCMOS Intel) sont décrits en texte ; seules les portes NAND/NOR sont redessinées.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-fuite-sous-seuil-signe` | p. 8 : $(1 - e^{V_{DS}q/kT})$, signe de l'exposant | correction : $(1 - e^{-qV_{DS}/kT})$ |
| `av-ttl-courant-iih` | p. 14 : $\beta_r \approx 0{,}01$ (texte) mais $I_{IH} = \beta_R I \cong 15\ \mu$A (schéma, $I = 0{,}73$ mA) | correction : $\approx 7\ \mu$A avec $\beta_r = 0{,}01$ ; 15 µA ⇔ $\beta_R \approx 0{,}02$ ; retenir l'ordre de grandeur |

## 4. Corrections de forme (sans bloc, `conventions.md` § 5.3)

- p. 3 : « Low-Power Schottkey » → « *Low-Power Schottky* » ; p. 16 : « Shottky » → « Schottky ».
- p. 22 : « organic ligth emitting transistor » → « *light* ».
- p. 4-5 : deux notations du paramètre de transconductance ($K_N = \frac12\mu C_{ox}W/L$ p. 4, $K_n = \mu C_{ox}$ p. 5) : pas une erreur, expliqué en *Complément*.

## 5. Choix par défaut

- Plan du chapitre : ordre du support. Le TD « TCIN-EEPROM NAND NOR » (`td/tcin-td01-propagation-cmos-eeprom.pdf`), prévu ici par l'inventaire, porte en réalité sur les **mémoires non volatiles** (titre « Les mémoires numériques non volatiles ») : il est traité au chapitre 2 (ajustement mineur du plan).
- Figures : portes NAND/NOR redessinées (SVG écrit à la main, F1) ; chronogramme Dynamic-MOS (matplotlib, F2, formes d'onde de sortie reconstruites).
- *Compléments* : lecture du tableau des familles, règle de construction (pull-down / pull-up dual), calcul $6RC$ avec le modèle d'Elmore, justification de $E = C_L V_{DD}^2$, transmission dégradée d'un MOS seul, réponses « à compléter » du pseudo-NMOS et de l'inverseur TTL, rôle de la diode Schottky, nuance sur le « pas de tension de seuil » du FD-SOI.
- TD 2 (BiCMOS) : aucune question écrite ; énoncé reconstitué (« comparer les cinq inverseurs ») et analyse rédigée par Claude (*Complément*), avec un renvoi à l'annale 2019-2020.
- Liens vers les annales corrigées existantes (Elmore : 2016-2017, 2017-2018, 2019-2020 ; Dynamic BiMOS : 2019-2020).

## 6. Vérification (étape 6)

- Toutes les diapositives reprises (contrôle page par page sur le texte extrait et les aperçus).
- Recalculs : $(5-2{,}1)/4 = 0{,}725$ mA ; $(5-0{,}9)/1{,}6 = 2{,}56$ mA ; $(5-0{,}9)/4 = 1{,}03$ mA ; $0{,}01 \times 0{,}73 = 7{,}3$ µA (d'où le bloc) ; condition de blocage de $Q_4$ : $0{,}7 + 0{,}2 - 0{,}2 = 0{,}7 < 1{,}4$ V ; énergie dynamique $\frac12 CV^2$ par transition ; Elmore $6RC$ pour les deux fronts ; cohérence des deux notations $K_N$, $K_n$.
- Catégories : le support en texte normal ; aucune note ; compléments et solution de TD en *Complément*.
- Labels uniques dans la matière (contrôlés avec ceux des annales et des autres chapitres).

## 7. Validation (étape 7)

Validé le 19 novembre 2026 sur délégation d'Armand ; statut `valide`, puis `flashcards` après génération des cartes (étape 8).
