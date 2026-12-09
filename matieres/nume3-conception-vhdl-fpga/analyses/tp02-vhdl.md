# NUME3 — TP 2 : sortie audio, IHM, filtrage et écho — rapport d'analyse

> 9 décembre 2026. Page : `tp/tp02-vhdl.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `tp2` | `tp/tp02-vhdl.pdf` | officielle | 1-10 (figures 1 à 4 et figure du module d'écho lues sur les pages) | énoncé complet, quatre parties |
| `rom` | `tp/fichiers/rom-sinus.txt` | officielle | — | entité `wav_rom`, 44 100 valeurs signées ; analyse par script : sinus de 1 kHz (1 000 périodes), amplitude ±724, atténuation sur les ~300 derniers échantillons |
| `uart` | `tp/fichiers/uart-mp3.zip` | officielle | 4 fichiers | ports, ordre des octets, arrêt du compteur, remise à zéro asynchrone, constantes de débit |
| `music` | `tp/fichiers/music.zip` | officielle | 3 musiques + README | taille (524 288 octets = 2¹⁸ mots de 16 bits), plage des valeurs (−1024 à 1023, petit-boutiste), procédure de chargement |
| `xdc` | `tp/fichiers/fichiers-xdc.zip` → `Nexys-4-DDR-Master.xdc` | officielle | — | AUD_PWM (A11), AUD_SD (D12), UART_TXD_IN (C4) |
| `jack-2023` | `corriges/2023-projet-jack-brouillon-cr.pdf` | externe | 1-2 | calcul de p et du nombre de bits, principe du processus PWM |

Pas de travaux personnels pour ce TP (le projet Vivado de séance ne contient que l'interface) : aucun bloc *Notes de cours*.

## 2. Plan de la page

Objectif → Sortie audio et PWM (figure, *Complément* sur le passe-bas) → Résolution (tâche 1 ; calcul de p en *Complément* ; *Notes externes*) → Module `PWM_mod` (ports, idiome d'une ligne, banc de test) → Lecture d'un sinus en ROM (tâches ; *Complément* : fichier fourni, signé/non signé, compteur, simulation, contraintes) → Liaison série (tâches, figure, *Complément* : modules fournis, RAM, borne, musiques, broche ; bloc *À vérifier*) → Intégration IHM (tableau de commande, volume, position) → Bruit et filtrage (LFSR, saturation, moyenne glissante) → Écho (taille, tampon circulaire, interface `_e`) → Essais à cocher → Points à savoir.

## 3. Bloc *À vérifier* (1)

- `av-tp02-debit-uart` : en-tête « 115 200kbps » et commentaire « (100MHz / 115200bps) - 1 » contre constante `full := 107` (≈ 926 kbit/s, de l'ordre de 921 600 bit/s).

## 4. Choix appliqués par défaut (§ 14.1)

- **Pas de solution complète** : seuls des idiomes (une ligne de comparaison PWM) et des architectures ; pas de module complet.
- $p = \lfloor 10^8/44\,100 \rfloor = 2267$ ; la valeur 2268 du brouillon de 2023 (arrondi) est discutée (écart de fréquence inaudible), sans bloc *À vérifier* : ce n'est pas une source officielle erronée.
- Caractéristiques des fichiers fournis (fréquence du sinus, plage des musiques, ordre des octets) obtenues par lecture des fichiers et présentées en *Complément*.
- Conversion signé → non signé (inversion du bit de signe) ajoutée : la ROM est signée, l'énoncé n'en parle pas.
- Capacité en blocs RAM de l'XC7A100T (135 × 36 Kibit = 4 860 Kibit) : donnée du fabricant, connaissance générale, renvoyée au rapport d'utilisation de Vivado.
- `AUD_SD` : niveau actif non affirmé (manuel de la carte non fourni).
- ISIM (outil de l'énoncé) → simulateur de Vivado.
- Écho : coefficient $\alpha = 1/2$ proposé (non imposé par l'énoncé).
- Figures : `tp02-pwm` (figure 1 redessinée, $p = 12$, compteur et second échantillon ajoutés en gris) ; `tp02-systeme-uart` (figure 4 redessinée avec les noms de ports des fichiers, bloc « mise au format » ajouté en pointillés gris). Les figures 2, 3 et celle du module d'écho, simples, sont décrites dans le texte.
- Les sections 4 et 5 de l'énoncé portent le même titre (« Implantation sur la carte et validation expérimentale ») ; la page titre la section 5 d'après son contenu (liaison série).
- `rand_mod.vhd` (§ 7) absent des fichiers reçus : signalé dans le bloc caché.

## 5. Corrections sans effet sur le sens

| Source | Texte d'origine | Texte retenu |
|---|---|---|
| tp2, p. 3 et 5 | « fichier xcd », « fichier XCD » | fichier de contraintes (XDC) |
| tp2, p. 6 | « nous diviserez » | (reformulé : diviser) |
| tp2, p. 7 | « L'approche plus simple », « dernier échantillons » | la façon la plus simple, derniers échantillons |
| tp2, p. 7 | « le second à une fenêtre » | (reformulé) |
| tp2, p. 9 | « adjoindre quels modules » | (non reproduit) |
| tp2, p. 3 | « Tache » | Tâche |

## 6. Questions bloquantes

Aucune.
