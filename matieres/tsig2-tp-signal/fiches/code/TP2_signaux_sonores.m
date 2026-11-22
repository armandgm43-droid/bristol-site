%% TP2 — Analyse de signaux sonores (poly TSIG2, partie 2.2)
% Besoin de : create_note.m, create_melody.m, note.wav, melody.mat, waziwaza.wav, melody_easy.wav
% Formule des notes : f0 = 440 * 2^((note-69)/12)   (la4 = n°69 = 440 Hz)
%   réciproque : note = 69 + 12*log2(f/440) ; +12 = une octave = fréquence x 2
clear; close all; clc

%% 2.2.2 Q1 — Charger note.wav, durée, TFD
[x, fe] = audioread('note.wav');     % x : vecteur COLONNE (24000 x 1)
fe                                    % doit valoir 8000 Hz
duree = length(x)/fe                  % 24000 / 8000 = 3 s
figure; tfd_centree(x, fe, 512);      % M = 512 < N : seulement 512 points (64 ms) -> pic large
figure; [X, f] = tfd_centree(x, fe, 2^16);   % M >> N : pic fin et bien localisé

%% 2.2.2 Q2 — Fréquence de la sinusoïde et note
% On cherche le max en fréquences positives (f > 0), le spectre étant symétrique.
[~, i] = max(abs(X) .* (f(:) > 0));
f_note = f(i)                         % 622,3 Hz
num_note = 69 + 12*log2(f_note/440)   % 75 -> ré#5 / mib5 (vérifier le nom dans la table 1)

%% 2.2.2 Q3 — Mi de la 5e octave, même nombre de points
% mi5 = n°76 (la4 69, la#4 70, si4 71, do5 72, do#5 73, ré5 74, ré#5 75, mi5 76) : 659,3 Hz
mi = create_note(length(x)/fe, 76, fe);
size(mi), size(x)
% -> 1x24000 (ligne) et 24000x1 (colonne) : même nombre de points, mais PAS la même
%    orientation. Regarder le workspace !

%% 2.2.2 Q4 — Somme des deux notes
% x + mi donnerait une matrice 24000x24000 (expansion ligne + colonne) : il faut transposer.
s = x + mi.';                         % .' = transposée simple
size(s)                               % 24000 x 1
figure; tfd_centree(s, fe, 2^16);     % deux pics : 622 Hz et 659 Hz

%% 2.2.2 Q5 — Rapprocher la fréquence du mi de celle de note.wav
% Chaque raie a un lobe de largeur ~ 2*fe/N. Quand |f1 - f2| < ~ fe/N, les lobes se
% mélangent : on ne distingue plus les deux notes. Ici fe/N = 8000/24000 = 0,33 Hz.
% Il faut aussi M >= N pour voir la séparation (sinon pas assez de points).
% Schéma : deux sinc côte à côte, écart f2 - f1, largeur 2 fe/N chacun.
f_test = 623;                         % essayer 630, 625, 623, 622.5...
s2 = x + cos(2*pi*f_test/fe*(0:length(x)-1)).';
figure; tfd_centree(s2, fe, 2^16); xlim([610 635]); title(sprintf('mi rapproché à %g Hz', f_test));

%% 2.2.3 Q1-Q2 — Fonction create_note (voir create_note.m) et tests
% create_note(d, note, fe) : cosinus de durée d à f0 = 440*2^((note-69)/12),
% signal nul si note = -1. Renvoie une LIGNE (create_melody concatène en ligne).
x1 = create_note(0.5, 69, fe);        % la4, 0,5 s
x2 = create_note(0.5, -1, fe);        % silence
% soundsc(x1, fe);                    % écouter (ou audiowrite('la.wav', x1, fe))

%% 2.2.3 Q3 — Mélodie
load melody.mat                       % charge d_vect (durées) et note_vect (numéros)
y = create_melody(d_vect, note_vect, fe);
% soundsc(y, fe);   % si soundsc bloque : audiowrite('melodie.wav', y/max(abs(y)), fe);

%% 2.2.3 Q4 — Une octave plus bas, 50 % plus vite
% Octave plus bas = fréquence / 2 = numéro - 12. Les silences (-1) doivent rester à -1.
nv = note_vect - 12; nv(note_vect == -1) = -1;
y_bas = create_melody(d_vect, nv, fe);
% 50 % plus vite = vitesse x 1,5 = durées divisées par 1,5 (hauteur inchangée)
y_rapide = create_melody(d_vect/1.5, note_vect, fe);

%% 2.2.4 Q1-Q3 — Spectrogramme de waziwaza.wav
% spectrogram(x, fenetre, recouvrement, M, fe, 'yaxis') : découpe en trames,
% une TFD par trame, chaque colonne de l'image = spectre d'une trame (couleur = énergie).
% Trame longue : bonne résolution en fréquence, mauvaise en temps (et inversement).
[w, fw] = audioread('waziwaza.wav');
figure; spectrogram(w, 256, 128, 256, fw, 'yaxis'); title('M = 256');
figure; spectrogram(w, 128, 64, 128, fw, 'yaxis'); title('M = 128 (plus précis en temps)');
% /z/ : bruit, énergie étalée en HAUTES fréquences, sans raies.
% Voyelles : formants = bandes horizontales d'énergie (F1, F2... sous ~5 kHz),
% avec les harmoniques de la voix (lignes fines régulières).

%% 2.2.4 Q4 — Spectrogramme des mélodies
% Une note = un trait horizontal (fréquence constante) pendant sa durée.
figure; spectrogram(y, 1024, 512, 4096, fe, 'yaxis'); title('Mélodie créée');
[m, fm] = audioread('melody_easy.wav');
figure; spectrogram(m, 1024, 512, 4096, fm, 'yaxis'); ylim([0 2]);   % axe en kHz
title('melody\_easy');
% Pour chaque trait : lire f, puis note = 69 + 12*log2(f/440), et l'ordre de gauche à droite.
