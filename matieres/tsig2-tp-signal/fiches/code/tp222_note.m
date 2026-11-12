%% TP 2.2.2 — Analyse fréquentielle d'une note
clear; close all;
[x, fe] = audioread('note.wav');     % x est un vecteur COLONNE
fe                                    % 8000 Hz
duree = length(x)/fe                  % 3 s
figure; tfd_centree(x, fe, 512);      % 512 premiers échantillons seulement !
figure; [X, f] = tfd_centree(x, fe, 2^16);
[~, i] = max(abs(X) .* (f(:) > 0));   % pic en fréquence positive
f_note = f(i)
num_note = 69 + 12*log2(f_note/440)   % numéro de note -> table 1 du poly
% mi de la 5e octave (mi5) : numéro 76 dans la convention f = 440*2^((note-69)/12)
% (la 69 = la4 = 440 Hz ; do5 = 72, ré5 = 74, mi5 = 76)  -> f = 659,3 Hz
mi = create_note(length(x)/fe, 76, fe);   % LIGNE de même longueur
size(mi), size(x)                          % 1x24000 et 24000x1 : PAS les mêmes !
s = x + mi.';                              % transposer avant d'additionner (sinon 24000x24000 !)
figure; tfd_centree(s, fe, 2^16);
% Résolution : deux raies sont séparées si |f1 - f2| > ~ fe/N (lobe de largeur 2 fe/N),
%   et il faut M >= N pour les voir. Ici fe/N = 8000/24000 = 0,33 Hz.
