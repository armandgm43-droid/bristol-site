# AUTO2 — TP 2 : commande PID en boucle fermée d'un moteur à courant continu — rapport d'analyse

> 6 décembre 2026. Page : `tp/tp02-commande-pid-moteur.qmd`. Document de travail (non publié).

## 1. Sources lues

| id | Fichier | Nature | Pages | Usage |
|---|---|---|---|---|
| `poly1` | `tp/tp-automatique-1.pdf` | officielle | 13-19 | énoncé complet (objectif, matériel, fig. 2.1-2.3, modèles des 4 bancs, questions 2.1 à 2.4) |
| `script-ls` | `tp/fichiers/tp-labview-moteur-ls.zip` → `TP_automatique.m` | officielle | — | formules de synthèse du script (a, K0 du PD et du PIDF) |
| `cr-2023-tp2` | `corriges/2023-tp02-commande-pid-boucle-fermee-cr.pdf` | externe | 1-7 (scan, lu page par page) | théorie 2.1, mesure de G(jωu) (banc 2), action P, action I ; s'arrête là |

Pas de compte rendu personnel d'Armand pour ce TP (rien dans `travaux/`) : aucun bloc *Notes de cours*.

## 2. Plan de la page

Objectif, matériel → Le banc et son modèle (synoptique, tableau des 4 bancs, mise en œuvre LabVIEW) → Préparation (E, U, Y, ε∞, Δu0, T0) → Mesure de G(jωu) → Action P → Action I → Action D → Action F → Synthèse PIDF (figure) → Points à savoir. Sous chaque partie : énoncé résumé, réponses en *Complément*, tableau Prévision/Mesure, mesures de 2023 en *Notes externes*.

## 3. Points *À vérifier* (4 blocs, tous sur le CR de 2023)

- `av-tp02-signe-frottement` : signe du terme de frottement sec dans ε∞ (CR : −G_bf f0 ; avec Fs = −f0/p : +G_bf f0).
- `av-tp02-t0-theorique` : T0 théorique « 2×0,46/(1+2×0,46) = 0,97 » (mauvais gain et calcul faux ; 13/14 = 0,929, conforme à la mesure).
- `av-tp02-delta-u0` : Δu0 = K_bf y_ref0 (doit être K_hf r0, limite p→∞) et mesure 0,38 V incompatible avec les 2 V attendus (la courbe relevée semble être l'erreur).
- `av-tp02-erreur-theorique` : ε∞ théorique 0,10 V non reproductible (formule mélangeant G_bf et d0).

Total : **4 blocs** (`av-tp02-signe-frottement`, `av-tp02-t0-theorique`, `av-tp02-delta-u0`, `av-tp02-erreur-theorique`).

## 4. Choix appliqués par défaut (§ 14.1)

- Banc inconnu pour la séance : valeurs de synthèse données pour les **4 bancs**, prévisions de performances détaillées pour le **banc 2** (celui du CR de 2023).
- Prévisions de performances par simulation du modèle linéaire (sans frottement sec, sans saturation, sans perturbation de charge) ; ε∞ prévu avec frottement sec par la formule.
- Frottement sec et perturbation de charge traités par la formule de la valeur finale ; T0 mesuré sur une variation (le frottement s'élimine) : remarque ajoutée en *Complément*.
- Notations du poly gardées (K'0, K''0, ω1, ω2) avec renvoi aux notations d'AUTO1 (ωb, ωh) ; primes perdues par l'extraction texte, rétablies d'après le PDF.
- Figure unique `tp02-reponses-indicielles` (simulation banc 2, 6 régulateurs, deux panneaux).
- Procédure LabVIEW résumée en un paragraphe ; le nom de script du poly varie (« Implantation_moteur_PID.m », « TP_Automatique.m ») ; le zip contient `TP_automatique.m` : la page parle du « script fourni ».

## 5. Corrections sans effet sur le sens

Aucune reprise textuelle nécessitant correction.

## 6. Questions bloquantes

Aucune.
