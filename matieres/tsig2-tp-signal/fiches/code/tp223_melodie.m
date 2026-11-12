%% TP 2.2.3 — Synthèse d'une mélodie
clear; close all;
fe = 8000;
x = create_note(0.5, 69, fe);  % la4, 0,5 s
% soundsc(x, fe);
load melody.mat                 % d_vect, note_vect
y = create_melody(d_vect, note_vect, fe);
% soundsc(y, fe);  audiowrite('melodie.wav', y/max(abs(y)), fe);
y_octave_bas = create_melody(d_vect, note_vect - 12, fe);   % une octave = 12 demi-tons (f / 2)
y_rapide    = create_melody(d_vect / 1.5, note_vect, fe);    % 50 % plus vite : durées / 1,5
% Attention : garder note = -1 (silence) inchangé si on décale les notes :
nv = note_vect - 12; nv(note_vect == -1) = -1;
y_octave_bas = create_melody(d_vect, nv, fe);
fprintf('durée : %.2f s ; plus rapide : %.2f s\n', length(y)/fe, length(y_rapide)/fe);
