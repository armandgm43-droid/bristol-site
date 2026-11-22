# NUMR1 ch. 6 — L'architecture client/serveur et les sockets : rapport d'analyse

> 21 novembre 2026. Document de travail. Étapes 2 à 8 dans la même session, validation déléguée par Armand.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `tcpip-2` | `sources/numr1/support/tcpip-partie-2-v2-5.pdf` | officielle | p. 2-60 ; synthèse p. 116-117 |
| `tp-sockets` | `sources/numr1/tp/tp-sockets-v6-7.pdf` | officielle | p. 8 (une phrase en *Complément*) |

Le pied de page de la partie 2 porte « pk/enseirb-matmeca/2025 v2.3 » ; le nom du fichier (v2.5) est la version de référence. La version antérieure de la partie 1 (`tcpip-partie-1-ancienne-version.pdf`, v2.2, p. 231-288) contenait une version de P. Kadionik de l'architecture client/serveur et des *sockets*, remplacée par la partie 2 d'O. Villain : non utilisée (consigne : version de référence seulement).

## 2. Contenu repris

Partie 8 : présentation (p. 2), introduction et modèle (p. 4-6), exemples messagerie et SNCF (p. 7-8), middleware (p. 9-10, 28), conception du client et quatre exemples (p. 11-15), conception du serveur, exemple du capteur, serveur parallèle et intégrité (p. 16-20), dialogues, POP3, HTTP (p. 21-24), sécurité, TLS (p. 25-27), *sockets* (p. 29-31), mode non connecté (p. 32-40, animation fusionnée), mode connecté et parallèle (p. 41-42), bonnes pratiques (p. 43-44), mode connecté pas à pas (p. 45-56, animation fusionnée en une liste), serveurs séquentiel et parallèle (p. 57-60). Synthèses client/serveur UDP et TCP (p. 116-117, identiques à tcpip-1 p. 244-245) intégrées à la figure F1.

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-content-type-http` | p. 24 : `Content-Type: application/json` pour un corps HTML | exemple gardé ; `text/html` signalé |
| `av-ssl-tls` | p. 26 : « https et SSL1.3 » (p. 27 : TLS1.3) | HTTPS et TLS 1.3 |
| `av-sens-listen` | p. 48 : « N : nombre de connexions simultanées » ≠ p. 90 « nombre maximum de demandes de connexion autorisées dans la file » | définition de la p. 90 |

Validation déléguée par Armand (2026-11-21).

## 4. Corrections de forme

- p. 39-40 : « Revcfrom( ) » → `recvfrom()`.
- p. 57 : la diapositive titrée « Serveur parallèle » montre la situation de départ commune (cinq clients, `listen(5)`), suivie de « Serveur séquentiel (suite) » puis « Serveur parallèle (suite) » : présentée comme situation commune aux deux architectures.
- p. 52 : la *socket* du client est aussi étiquetée « Socket A » ; le texte parle de « *socket* du client » pour éviter la confusion avec la *socket* d'écoute A du serveur.

## 5. Choix par défaut

- Figures : enchaînement des appels UDP et TCP (F1, d'après p. 32 et 41) ; serveur parallèle par `fork()` (F2, p. 60). Les animations p. 34-40 et 45-56 sont fusionnées en listes numérotées ; les schémas p. 57-59 sont décrits en texte.
- Tableau des commandes POP3 (p. 22) ; requête et réponse HTTP (p. 24) en blocs de texte.
- *Compléments* : format JSON de la réponse `time.now` ; méthode `GET`, code `200 OK`, lecture jusqu'à `\r\n\r\n` (TP, p. 8) ; raison du conseil « une requête par connexion ».
- Les mots de passe et identifiants d'exemple du support (`oscar02`, `mikado`) sont repris tels quels (données fictives du support).

## 6. Vérification (étape 6)

- Toutes les diapositives p. 2-60 reprises ou fusionnées.
- Cohérence des listes d'appels avec les synthèses p. 116-117 et le tableau p. 67 (ch. 7).

## 7. Validation et flashcards

Validé le 21 novembre 2026 sur délégation d'Armand ; statut `valide`, puis cartes et statut `flashcards`.
