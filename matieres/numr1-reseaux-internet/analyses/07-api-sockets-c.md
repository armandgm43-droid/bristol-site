# NUMR1 ch. 7 — Programmation réseau en C : processus et API sockets : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session, validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-2` | `sources/numr1/support/tcpip-partie-2-v2-5.pdf` | officielle | p. 61-104 |
| `tp-sockets` | `sources/numr1/tp/tp-sockets-v6-7.pdf` | officielle | p. 4, 9-11 |

Le TP n'a pas de page propre (consigne) : il n'alimente que la section « Les exemples dans le TP » (point de départ du projet, outils `netstat`, `telnet`, `curl`). Les programmes personnels d'Armand (`sources/numr1/travaux/`) ne sont pas utilisés (jamais publiés).

## 2. Contenu repris

Partie 9 (p. 62 : `fork()`), partie 10 « API sockets » (p. 64-74 : pile, attributs, types, appels par mode, dialogue, descripteurs de fichier, règle d'or et ses deux exemples), partie 10 « Librairies C » (p. 76-91 : `gethostbyname`, structures, `socket`/`close`, `getservbyname`, `inet_ntoa`, ordre des octets, `sendto`/`recvfrom`, `bind`, `connect`, `read`/`write`, `listen`, `accept`), exemples 1 à 3 (p. 92-102, code reproduit en entier), conclusion (p. 104). Pages de titre (p. 61, 63, 75, 103) fusionnées ; diapositives « Client et serveur UDP/TCP » (p. 82, 86) fusionnées dans le tableau des appels (p. 67). Les deux parties numérotées « PARTIE 10 » dans le support (p. 63 et 75) sont traitées comme deux sections.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-type-getservbyname` | p. 79 : résultat de `getservbyname()` rangé dans un `char *` | `struct servent *`, port par `ntohs(s_port)` |
| `av-inet-ntoa-sin-addr` | p. 80 : `inet_ntoa(int in_addr)` et `sa.sin_addr = htonl(…)` | `inet_ntoa(struct in_addr)`, affectation de `sa.sin_addr.s_addr` |
| `av-prototypes-sockets` | p. 77, 84, 85, 89 : structures sans « ; », prototypes fermés par « }; », noms de paramètres différents, `sizeof(struct sock_addr)` | « }; » / « ); », noms du prototype, `sizeof(struct sockaddr_in)` |

Validation déléguée par Armand (2026-11-21).

## 4. Corrections de forme

- p. 81 : « Network to Host to Short », « Network to Host to Long » → *Network to Host Short*, *Network to Host Long*.
- p. 90 : le texte nomme « lgr-file » le paramètre appelé `taille_file` dans le prototype → `taille_file`.
- p. 62 : « Pid_t » → `pid_t` (type C en minuscules, comme dans l'exemple 3).
- p. 73-74 : « Erreur d'ouverture » (apostrophe typographique dans une chaîne C) → apostrophe droite ; « Que se passe-t-il lorsque que » → « lorsqu'on ».
- Code des exemples : indentation homogénéisée (sans changement du code), déclarations réparties sur plusieurs diapositives réunies.

## 5. Choix par défaut

- Code en blocs ```c, reproduit tel quel (C K&R, `bcopy`, `gethostbyname`) ; les défauts mineurs sont commentés en *Complément* plutôt que corrigés (envoi du caractère nul par `sizeof(msg)`, `<unistd.h>` absent).
- Figure : place de l'API *sockets* (F1, fusion de p. 64 et 66).
- Tableaux : appels par mode (p. 67), cinq appels universels (p. 70).
- *Compléments* : héritage des descripteurs après `fork()` et bonnes pratiques ; réponse à la question du `printf()` après `close(1)` (redirection) ; rôle de `sockaddr`/`sockaddr_in` ; *big endian* et usage de `htons`/`ntohs` ; lecture commentée des exemples 1 et 2 (serveur itératif).

## 6. Vérification (étape 6)

- Toutes les diapositives p. 61-104 reprises.
- Contrôles : `0xC0A80164` = 192.168.1.100 (C0 = 192, A8 = 168, 01 = 1, 64 = 100) ; `sizeof("USER TOTO\n")` = 11 ; cohérence des prototypes avec les appels des exemples.

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes et statut `flashcards`.
