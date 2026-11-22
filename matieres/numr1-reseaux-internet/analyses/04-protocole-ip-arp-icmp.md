# NUMR1 ch. 4 — Les protocoles d'Internet : IP, ARP, RARP, ICMP : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session, validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-1` | `sources/numr1/support/tcpip-partie-1-v2-3.pdf` | officielle | p. 134-187 ; synthèse p. 235-238 |

Version antérieure (v2.2) : p. 134-187 identiques. Synthèse : identique à tcpip-2 p. 107-110. Aucune note de cours sur ce passage.

## 2. Contenu repris

Partie 7, première moitié : pile Internet et modèle OSI (p. 135-136), interconnexion (p. 137-140), services (p. 141), IP (p. 143), adressage et classes (p. 144-154), sous-réseaux et exemple de l'école (p. 155-159), fonctions d'IP, routage, fragmentation (p. 160-166), datagramme IP (p. 167-174), ARP (p. 176-181), RARP (p. 182), ICMP (p. 184-186). Les diapositives « pile » répétées (p. 142, 175, 183, 187) sont fusionnées en une phrase. Synthèses IP, ARP/RARP, ICMP (p. 235-238) intégrées aux sections correspondantes.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-sigle-atm` | p. 143 : « ATM (Asynchronous Transfer Protocol) » | *Asynchronous Transfer Mode* |
| `av-rfc-ppp` | p. 143 : « PPP (RFC 1353) » | RFC 1661 (qui remplace la RFC 1331) |
| `av-reseau-mit` | p. 149 : « 16.0.0.0 : MIT » | 18.0.0.0 (16.0.0.0 : DEC) |
| `av-plage-classe-d` | p. 152 : classe D « 224 à 231 » | 224 à 239 (préfixe `1110`) |
| `av-plage-classe-e` | p. 153 : classe E « 239 à 254 », préfixe `11110` p. 147 | 240 à 255, préfixe `1111` |
| `av-format-arp-octets` | p. 176 : « @ IP émetteur (octets 4,5) », « @ matérielle cible (octets 2,5) » | octets 2,3 et 2-5 |

Toutes : proposition retenue, validation déléguée par Armand (2026-11-21). Les corrections de `av-reseau-mit` et `av-rfc-ppp` reposent sur des connaissances générales du domaine (attributions d'adresses, numéros de RFC), pas sur une autre source du cours.

## 4. Corrections de forme

- p. 141 : « Transfert de fichiers : tfp, tftp » → « ftp, tftp » (inversion de lettres dans un nom de protocole, sans ambiguïté).
- p. 169 : « high troughput » → « high throughput » ; « Définition d'un qualité » → « d'une qualité ».
- p. 170 : « fantômes dans des boucles de routage.. » → un seul point.
- p. 157 : « contigüe » → « contiguë » (p. 158) ; p. 144-145 : reformulation sans changement de sens.

## 5. Choix par défaut

- Figures : classes d'adresses (F1, plages D et E corrigées, préfixe E noté `1111`, signalé en légende), fragmentation (F2, valeurs FO ajoutées en gris), en-tête IP (F3, tailles en bits ajoutées). Schémas d'interconnexion (p. 137-140) et de sous-réseaux (p. 156) décrits en texte.
- Tableaux : pile Internet, classes, champs de l'en-tête IP, format ARP (tailles en octets d'après HLEN/PLEN, au lieu du schéma en mots de 32 bits), types ICMP.
- *Compléments* : façons de compter les bits du *netid* (7 / 16 / 24 contre 7 / 14 / 21) et calcul des 254 machines ; ET logique avec le masque ; sens usuel de MTU (*Maximum Transmission Unit*) ; unités de 8 octets du champ FO appliquées à l'exemple (FO = 75, 150) ; réponse à la question du checksum (TTL décrémenté) ; `ping` et `traceroute` reliés aux types ICMP 8/0 et 11.
- La question « Est-ce suffisant ? » (p. 181) renvoie au ch. 5 (ports).

## 6. Vérification (étape 6)

- Toutes les diapositives p. 134-187 reprises.
- Recalculs : masque 255.255.254.0 (16 + 7 + 9 bits) ; $2^9 = 512$ ; $65\,536 - 2$ ; fragments $20 + 600 = 620$ ; FO $600/8 = 75$, $1200/8 = 150$ ; plages binaires des classes (`11100000` = 224, `11101111` = 239, `11110000` = 240).

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes et statut `flashcards`.
