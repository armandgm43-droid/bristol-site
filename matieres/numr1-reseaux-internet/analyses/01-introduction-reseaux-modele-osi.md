# NUMR1 ch. 1 — Introduction aux réseaux et modèle OSI : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session (mandat d'Armand : « continue jusqu'à avoir fait tous les cours »), validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-1` | `sources/numr1/support/tcpip-partie-1-v2-3.pdf` | officielle | p. 2-60 ; synthèse p. 234 ; conclusion p. 232 (plan, fusionnée) |
| `notes-2023` | `sources/numr1/notes/2023-notes-cours.pdf` | externe | p. 1-2 |

Version antérieure (`tcpip-partie-1-ancienne-version.pdf`, v2.2) : p. 1-60 identiques à la v2.3, sauf la p. 4 (la v2.3 ajoute « Par O. Villain » aux deux dernières parties). Rien à reprendre.

## 2. Contenu repris

p. 3-4 (objectifs, plan du module), p. 6-14 (rôle des réseaux, étendue PAN/LAN/MAN/WAN, topologies, unités, ordres de grandeur, normalisation), p. 16-24 (ISO, genèse et définition du modèle OSI, terminologie, couches, avantages, protocole), p. 25-29 (7 couches, routeur, bus de terrain), p. 30-39 (rôle de chaque couche), p. 40-45 (service, entité, protocole, primitives, SAP, SDU/PCI/PDU, rendement), p. 46-60 (encapsulation, désencapsulation, exemple de transmission en 13 diapositives d'animation, fusionnées en une figure et une liste).

Pages de titre et de plan (p. 2, 5, 15) : fusionnées. Synthèse « modèle OSI » (p. 234, identique à tcpip-2 p. 106) : intégrée (définition, unités par couche).

Notes externes : p. 1 (résumé des couches) et p. 2 (service, primitives, SAP, jargon). La dernière ligne de la p. 2 est une remarque personnelle sans rapport avec le cours, visant l'enseignant : **non reprise** (contenu non publiable).

## 3. Blocs *À vérifier*

Aucun. La juxtaposition, dans les notes de 2023, des primitives et de « objectif : limiter la taille des données de contrôle » est rapportée telle quelle, avec un *Complément* qui rappelle que le support associe cette remarque au rendement (p. 45) : ce n'est pas une erreur de la source officielle.

## 4. Corrections de forme

- p. 45 : « Une des conséquence » → « Une des conséquences » ; « par rapport au données utiles » → « aux données utiles ».
- p. 30 : « c'est à dire » → « c'est-à-dire » (texte reformulé).

## 5. Choix par défaut

- Plan du chapitre : celui des parties 1 à 3 du support (objectifs, introduction aux réseaux, modèle OSI), plus deux sections pour service/entité/protocole et encapsulation.
- Tableaux pour l'étendue des réseaux, les débits, les 7 couches et les primitives (au lieu des listes des diapositives).
- Figures (matplotlib, SVG) : topologies (F1, p. 9-10), OSI avec routeur (F2, p. 26-27 ; flèches de dialogue entre homologues ajoutées en pointillés gris), exemple d'encapsulation (F3, p. 48-60, côté émission seul). Le schéma « service, entité, protocole » (p. 40) est décrit en texte ; le schéma machine A / réseau / machine B (p. 13) est résumé en une phrase.
- *Compléments* : baud et bit/s ; intérêt des trois couches des bus de terrain ; mesure chiffrée du rendement (exemple TCP/IP, renvoi au ch. 5) ; place de la remarque sur la taille des données de contrôle.
- Le plan du module (p. 4) renvoie aux chapitres de Bristol.

## 6. Vérification (étape 6)

- Toutes les diapositives p. 2-60 reprises ou fusionnées (animations p. 48-60).
- Cohérence : unités par couche (p. 31, 33, 35, 234) ; relations PDU/SDU/PCI (p. 44) ; exemple numérique du *Complément* (100/140 = 71 %).
- Labels uniques dans la matière, références des cartes : contrôlés par `scripts/flashcards.py --verifier` en fin de session.

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes (`flashcards/01-introduction-reseaux-modele-osi.yml`) et statut `flashcards`.
