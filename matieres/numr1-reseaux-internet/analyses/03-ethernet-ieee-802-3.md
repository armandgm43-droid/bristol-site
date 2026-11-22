# NUMR1 ch. 3 — Les normes Ethernet IEEE 802.3 : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session, validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-1` | `sources/numr1/support/tcpip-partie-1-v2-3.pdf` | officielle | p. 83-133 |

Version antérieure (v2.2) : p. 83-133 identiques. Aucune note de cours sur ce passage.

## 2. Contenu repris

Partie 6 entière : historique (p. 85-86), introduction et principes de CSMA/CD (p. 87-94), trame IEEE 802.3 champ par champ (p. 95-103, schéma de trame répété sur 8 diapositives : fusionné en une figure et un tableau), sous-couche MAC (p. 104-106), couche physique (p. 107), collisions (p. 108-113), différences 802.3/Ethernet et conclusion (p. 114-115), supports 10 Mb/s (p. 117-133). Pages de titre (p. 83-84, 116) fusionnées ; photographies (p. 123-124, 127-128, 131-132) signalées sans reproduction.

## 3. Blocs *À vérifier*

| id | Question | Décision |
|---|---|---|
| `av-syntaxe-adresse-mac` | p. 99 : deux syntaxes d'adresse identiques (« 08:00:20:05:B3:A7 ou 08:00:20:05:B3:A7 ») | une seule syntaxe retenue ; validation déléguée (2026-11-21) |

## 4. Corrections de forme

- p. 98 : « Start Frame Delimitor » → « Start Frame Delimiter » ; « e 46 à 1500 » (étiquette tronquée du schéma) → « de 46 à 1500 ».
- p. 101 : « dans l trame » → « dans la trame ».
- p. 95 et suivantes : « Taille du champs » → « taille des champs ».

## 5. Choix par défaut

- Figures : trame 802.3 (F1, avec longueurs totales reportées sous la trame et la variante Ethernet en légende) ; collision (F2) **reconstruite en diagramme espace-temps** à partir des deux diapositives animées p. 109-110 (mêmes étapes numérotées 1 à 6).
- Tableaux : historique des normes, champs de la trame, comparaison des trois supports à 10 Mb/s (synthèse de p. 117-130).
- *Compléments* : décompte des 26 octets et des longueurs 64/1518 ; broadcast `FF:FF:FF:FF:FF:FF` (repris du ch. 4, p. 180) ; vérification numérique RTD/*Slot Time* et rôle de la taille minimale de trame ; tirage aléatoire de $R$ (*backoff* exponentiel binaire), que le support ne précise pas.
- « Ethernet (DIX) » dans la section des différences : le support oppose « Ethernet » à 802.3 ; l'identification à Ethernet V2 (DIX, p. 85) est faite par Claude.

## 6. Vérification (étape 6)

- Toutes les diapositives p. 83-133 reprises ou fusionnées.
- Recalculs : 7+1+6+6+2+4 = 26 ; 64 + 8 = 72 ; 1518 + 8 = 1526 ; 9,6 µs × 10 bit/µs = 96 bits = 12 octets ; 50 µs = 500 bits ≈ 62,5 octets ; 64 octets = 512 bits = 51,2 µs ; plus long chemin 5 × 500 m = 2,5 km.

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes et statut `flashcards`.
