%% TP 2.2.4 — Analyse temps/fréquence
clear; close all;
[x, fe] = audioread('waziwaza.wav');
% spectrogram(x, fenetre, recouvrement, M, fe, 'yaxis')
figure; spectrogram(x, 256, 128, 256, fe, 'yaxis'); title('waziwaza, M = 256');
figure; spectrogram(x, 128, 64, 128, fe, 'yaxis');  title('M = 128');
% fenêtre longue : meilleure résolution en fréquence, moins bonne en temps (et inversement)
% /z/ : énergie diffuse en hautes fréquences (> ~3-4 kHz) ; voyelles : formants (bandes
% horizontales) sous ~3 kHz ; voir l'annexe « Débruiter un signal de parole ».
[m, fm] = audioread('melody_easy.wav');
figure; spectrogram(m, 1024, 512, 4096, fm, 'yaxis'); ylim([0 2]);  % axe en kHz
% lire les notes : f -> note = 69 + 12*log2(f/440)
