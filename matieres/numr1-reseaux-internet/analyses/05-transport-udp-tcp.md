# NUMR1 ch. 5 — La couche transport : UDP et TCP : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session, validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-1` | `sources/numr1/support/tcpip-partie-1-v2-3.pdf` | officielle | p. 188-230 ; synthèse p. 239-243 |

Version antérieure (v2.2) : p. 188-230 identiques. Synthèse : identique à tcpip-2 p. 111-115. Aucune note de cours sur ce passage.

## 2. Contenu repris

Partie 7, seconde moitié : couche transport, ports, sockets, ports réservés, trois couples de valeurs (p. 188-192), UDP (p. 193-196), TCP : propriétés (p. 198-201), Send and Wait et fenêtre glissante (p. 202-207), fenêtre sur les octets (p. 208-209), en-tête (p. 210-216), acquittements (p. 217), connexion et libération (p. 218-219), configuration UNIX (p. 221-227), bilan (p. 228-230). Diapositives « pile » (p. 197, 220) fusionnées. Synthèses UDP, TCP, communication (p. 239-243) intégrées.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-sigle-tcp` | p. 188 : « Transport Control Protocol » ≠ p. 198 « Transmission Control Protocol » | *Transmission Control Protocol* |
| `av-sequence-number` | p. 212 : SN = « numéro du dernier octet émis » | numéro du premier octet de données du segment (RFC 793 ; cohérent avec p. 213 et 218) |

Validation déléguée par Armand (2026-11-21).

## 4. Corrections de forme

- p. 190 : « File transfert protocol », « Trivial File transfert protocol » → *File Transfer Protocol*, *Trivial File Transfer Protocol*.
- p. 222 : « Ces fichiers et ces commandes existe » → « existent ».
- p. 228 : « à moindre mesure » → « dans une moindre mesure » ; « de facto » → « de fait ».
- p. 201 : « champs données » → « champ données ».

## 5. Choix par défaut

- Figures : en-têtes UDP et TCP réunis (F1) ; Send and Wait, normal et avec perte (F2, deux diapositives fusionnées) ; fenêtre glissante sur les octets (F3) ; connexion et libération (F4).
- Tableaux : ports réservés, champs TCP, fichiers et commandes UNIX.
- *Compléments* : fenêtre ≥ débit × aller-retour ; Options TCP de taille variable (le support écrit « Options (32 bits) ») ; *three-way handshake*, numéros consommés par SYN/FIN, libération par sens ; vérification du nombre d'adresses IPv6 par mm².
- La phrase « 32000… » pour les ports clients est gardée telle quelle (ordre de grandeur indicatif du support).

## 6. Vérification (étape 6)

- Toutes les diapositives p. 188-230 reprises.
- Recalculs : 20 + 20 = 40 ; 8 + 20 = 28 ; $2^{128}$ = 340 282 366 920 938 463 463 374 607 431 768 211 456 (vérifié) ; $3{,}4 \times 10^{38} / 5{,}1 \times 10^{20} \approx 6{,}7 \times 10^{17}$.

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes et statut `flashcards`.
