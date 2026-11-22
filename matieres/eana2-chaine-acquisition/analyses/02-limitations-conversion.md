# EANA2 ch. 2 — Limitations de la conversion : rapport d'analyse

> 19 novembre 2026. Document de travail. Étapes 2 à 8 menées sur mandat d'Armand (19 novembre 2026) ; blocs *À vérifier* tranchés par Claude sur délégation. Rédaction par une session précédente (interrompue), relue et vérifiée dans cette session.

## 1. Sources

| id | Fichier | Nature | Partie utilisée |
|---|---|---|---|
| `can` | `sources/eana2/support/cours-conversion-analogique-numerique-rivet.pdf` | officielle | p. 44-46, 54-68 (partie 3), 148 |

## 2. Contenu repris

- p. 55-56 : erreur de quantification, bornes sans et avec décalage (diapositives relues sur image : « $0 < |\varepsilon| < V_{LSB}$ » et « $0 < |\varepsilon| < V_{LSB}/2$ »).
- p. 57 : échantillonneur-bloqueur (exigences, erreurs d'ouverture, gigue, *droop*, injection de charge, chronogramme).
- p. 58 : bruit et *dithering* ($\pm 250$ mV, $N_1 = 11$, $N_0 = 32$).
- p. 59-64 : offset, gain (pleine échelle), INL, DNL, codes manquants, non-monotonie.
- p. 65-66 : synthèse (erreurs, métriques, pires cas, « INL et DNL sont les spécifications »).
- p. 67-68 : spécifier sa conversion ; espace des applications vitesse / résolution.
- p. 148 : limites de performance, bruit inférieur au LSB (10 bits : 4,9 mV ; 16 bits : 76 µV).

Page 54 : intercalaire de partie (non citée).

## 3. Blocs *À vérifier* (tous tranchés)

| id | Question | Décision |
|---|---|---|
| `av-borne-erreur-quantification` | p. 45 et 58 : « $0 < E_i < V_{LSB}/2$ » sans valeur absolue, alors que l'erreur prend les deux signes (et p. 56 écrit $|\varepsilon|$) | $|\varepsilon| \leq V_{LSB}/2$. Proposition retenue, validation déléguée par Armand (2026-11-19) |
| `av-codes-manquants-condition` | p. 63 : codes manquants « si DNL max > 1 LSB ou INL max > 0,5 LSB » | code manquant ⇔ marche nulle ($DNL = -1$ LSB) ; $|DNL| < 1$ LSB garantit l'absence de code manquant ; conditions du support lues comme situations à risque. Proposition retenue, validation déléguée par Armand (2026-11-19) |

Non-erreurs levées (pas de bloc) : signe de $\varepsilon$ sur les courbes (code moins entrée, opposé à la définition écrite) : seule la valeur absolue compte, expliqué en *Complément*.

## 4. Corrections de forme

- p. 63 : étiquettes « ΔV + VLSB/2 » et « ΔV − VLSB/2 » (où ΔV désigne la marche idéale) : expliquées dans le texte, sans changement de sens.

## 5. Choix par défaut

- La définition de l'erreur de quantification est prise au chapitre 2 (p. 55), le chapitre 1 n'en présente que l'introduction (p. 44-46).
- *Complément* : bruit de quantification $q^2/12$ et cas sans décalage ($q^2/3$, offset $q/2$) ; effet de la gigue ($2\pi f_{in}A\Delta t$) ; calcul du *dithering* (le support ne le donne pas) ; formules usuelles DNL/INL (@eq-dnl-inl) et exemple chiffré ; étalonnage de l'offset et du gain ; ordre de grandeur du bruit thermique ; un exercice DNL/INL.
- Figures : erreur de quantification (F1, recalculée d'après p. 55-56) ; quatre erreurs statiques en un seul panneau (F2, redessinée, transitions illustratives choisies par Claude). Le chronogramme du S&H (p. 57) et les graphiques p. 67-68 sont décrits en texte (pas de valeurs numériques à reproduire).

## 6. Vérification (étape 6)

- Recalculs : exemple DNL/INL de F2 (DNL $-0{,}3 ; +0{,}4 ; -0{,}3 ; +0{,}6 ; -0{,}3 ; -0{,}1$, INL cumulées) ; exercice (DNL $0 ; -0{,}5 ; +0{,}5 ; 0 ; 0 ; 0$, INL $-0{,}5$ à la 3e transition) ; *dithering* ($500 \times 11/43 - 250 \approx -122$ mV) ; $V_{LSB}$ 4,9 mV et 76 µV ; $\sqrt{4kTRB} \approx 13$ µV (10 kΩ, 1 MHz).
- Bornes vérifiées sur les images des p. 55-56.

## 7. Validation et flashcards (étapes 7-8)

Validé le 19 novembre 2026 sur délégation d'Armand. 20 flashcards générées (`flashcards/02-limitations-conversion.yml`). Statut : `flashcards`.
