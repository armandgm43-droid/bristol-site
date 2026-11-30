# TSIG3 — Inventaire des sources

> Matière ajoutée le 30 novembre 2026 (demande d'Armand : préparation du TP « Racine de cosinus surélevé »). Non publié.

## 1. Support officiel

Le support est un **site web** (pas de PDF) : https://cours.pages.bordeaux-inp.fr/courses/eel7-tsig3/fr/ (contact du site : J. Saussereau ; aucun enseignant nommé, intitulé complet absent). Organisation (page « Introduction ») : TP unitaires, TP composites, TP annales (en cours d'écriture) ; trois séances de 2 h 40 (deux de préparation, une d'évaluation sur Live Script MATLAB à trous) ; MATLAB + Communications Toolbox ; noms et arguments de fonctions imposés.

| id | Page | Consultée | Utilisée dans |
|---|---|---|---|
| `web-rcos` | TP unitaire « Racine de cosinus surélevé » (`/fr/unitaires/filtres/rcos/`) | 2026-11-30 | `tp/tp06-racine-cosinus-sureleve.qmd` |
| `web-gray` | TP composite « Codage de Gray » (`/fr/composites/gray/`) | 2026-11-30 | `tp/tp13-codage-gray.qmd` |
| `web-awgn` | TP unitaire « Canal AWGN » (`/fr/unitaires/canaux/awgn/`), spécification de `canal_awgn` seulement | 2026-11-30 | `tp/tp13-codage-gray.qmd` |

Autres pages du site (non traitées) : modulations BPSK, QPSK, M-PSK, M-QAM ; filtre rectangulaire ; canal AWGN (sauf la spécification de `canal_awgn`) ; `pwelch`, périodogramme moyenné ; TP composites (chaîne sans bruit, diagramme de l'œil, DSP, TEB, porteuse, sur-échantillonnage).

## 2. Travaux personnels d'Armand (hors Bristol, jamais publiés)

`Documents/Enseirb/2A/TSIG2-examen-cle/TSIG3_agibertminai/` : `cstl_psk.m`, `mod_psk.m`, `demod_psk.m`, `plot_cstl.m`, `shaping.m`, `recepteur_optimal.m`, scripts `test_*.m`. `shaping.m` et `recepteur_optimal.m` passent les tests du TP 6 (contrôle sous Octave du 30 novembre 2026).

## 3. Choix par défaut (à confirmer)

- Code et dossier : `tsig3-tp-communications-numeriques` ; titre « TP de communications numériques (MATLAB) », l'intitulé officiel n'étant pas donné par le site.
- Numérotation dans l'ordre du site : TP unitaires 1 à 9 (rectangulaire = 5, racine de cosinus surélevé = 6), puis TP composites 10 à 16 (codage de Gray = 13).
- Domaine de l'accueil : « Automatique et signal » (comme TSIG1 et TSIG2), type `tp`.
- PDF imprimable dans `sources/tsig3/travaux/`.
