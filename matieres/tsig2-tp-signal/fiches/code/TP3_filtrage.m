%% TP3 — Filtrage linéaire (poly TSIG2, partie 3)
% Besoin de : parole.wav
% Rappels :
%   - équation aux différences : sum_i a_i y[n-i] = sum_j b_j x[n-j], a_0 = 1
%   - H(z) = B(z)/A(z) = (b0 + b1 z^-1 + ...)/(1 + a1 z^-1 + ...)
%   - H(f) = H(z) pour z = exp(j 2 pi f/fe) : on lit H sur le cercle unité
%     z = 1 <-> f = 0 ; z = -1 <-> f = fe/2
%   - |H| petit près d'un ZÉRO (nul s'il est sur le cercle), grand près d'un PÔLE
%   - RIF (A = 1) : toujours stable ; RII : stable si |pôles| < 1
clear; close all; clc

%% 3.2 Q1 — Signal à 3 sinusoïdes (basse, moyenne, haute fréquence)
N = 256; n = 0:N-1;
x = cos(2*pi*4/256*n) + cos(2*pi*32/256*n) + cos(2*pi*124/256*n);
% fréquences réduites 4/256, 32/256, 124/256 -> raies aux cases k = 4, 32, 124 (et symétriques)

%% 3.2 Q2 — Filtre T1 : y[n] = 1/3 y[n-1] + 1/3 x[n] + 1/3 x[n-1]
% filter(b, a, x) résout a(1)y[n] + a(2)y[n-1] + ... = b(1)x[n] + b(2)x[n-1] + ...
% -> on passe 1/3 y[n-1] à gauche : y[n] - 1/3 y[n-1] = ... donc a = [1 -1/3] (SIGNE CHANGÉ)
b = [1/3 1/3]; a = [1 -1/3];
y = filter(b, a, x);                  % filtrage dans le domaine temporel
X = fft(x); Y = fft(y);               % TFD sur M = N = 256 points
figure; subplot(2,1,1); plot(n, x, n, y); legend('x', 'y'); title('T1');
subplot(2,1,2); stem(0:N-1, abs(X)); hold on; stem(0:N-1, abs(Y), 'r'); hold off
legend('|X[k]|', '|Y[k]|'); xlabel('k');
% H1(z) = (1/3)(1 + z^-1)/(1 - 1/3 z^-1) : zéro en z = -1 (f = fe/2), pôle en 1/3.
% H(f=0) = (2/3)/(2/3) = 1 ; H(fe/2) = 0 -> PASSE-BAS.
% Les raies k = 4 et 32 sont conservées, k = 124 (proche de fe/2) quasi supprimée.
% En temps : la sortie est LISSÉE (variations rapides retirées).

%% 3.2 Q3 — Réponses impulsionnelle et fréquentielle
figure; impz(b, a);                   % h[n] : 1/3, 4/9, 4/27... décroît en (1/3)^n
M = 256;                              % M >= 256 comme demandé
[H, W] = freqz(b, a, M, 'whole');     % H aux M points W = 2 pi k/M, k = 0..M-1
figure; plot(W, abs(H)); xlabel('\omega (rad/échantillon)'); ylabel('|H|'); grid on
title('|H| de T1 (\omega = \pi <-> fe/2)');

%% 3.2 Q4 — Vérifier Y[k] = X[k] H[k]
% freqz avec M = N et 'whole' donne exactement H[k] aux cases de la TFD.
figure; plot(0:N-1, abs(Y), 'o', 0:N-1, abs(X.*H.'), '.'); legend('fft(filter)', 'X.*H');
% Les deux se superposent presque. Petit écart : filter part de conditions initiales
% nulles (transitoire au début), alors que X.*H suppose le signal périodique
% (convolution circulaire). H.' : H est une colonne, X une ligne.

%% 3.2 Q5 — Mêmes questions avec T2 : y[n] = 1/3 y[n-1] + 2/3 x[n] - 2/3 x[n-1]
b = [2/3 -2/3]; a = [1 -1/3];
y = filter(b, a, x); Y = fft(y);
H = freqz(b, a, M, 'whole');
figure; subplot(2,1,1); plot(n, x, n, y); legend('x', 'y'); title('T2');
subplot(2,1,2); stem(0:N-1, abs(X)); hold on; stem(0:N-1, abs(Y), 'r'); hold off
legend('|X[k]|', '|Y[k]|');
figure; impz(b, a);
figure; plot(0:N-1, abs(Y), 'o', 0:N-1, abs(X.*H.'), '.'); legend('fft(filter)', 'X.*H');
analyse_filtre(b, a, 1);              % pôles/zéros, h[n], |H|, phase (fichier à part)
% H2(z) = (2/3)(1 - z^-1)/(1 - 1/3 z^-1) : zéro en z = +1 (f = 0), pôle en 1/3.
% H(0) = 0 ; H(fe/2) = (4/3)/(4/3) = 1 -> PASSE-HAUT.
% En temps : garde les variations rapides (ressemble à une dérivée x[n] - x[n-1]).

%% 3.3 Q5 — Parole + bruit sinusoïdal fb = 0,2 fe, amplitude G = 1
[s, fe] = audioread('parole.wav');   % fe = 16000 Hz
s = s(:).';  n = 0:length(s)-1;      % tout en ligne pour éviter les soucis de dimension
fb = 0.2*fe;                          % 3200 Hz
b_bruit = cos(2*pi*fb/fe*n);
x = s + b_bruit;                      % avec G = 1 le bruit écrase la parole
% soundsc(x, fe);

%% 3.3 Q6 — Ajuster G pour un RSB de 15 dB
% RSB = Ps / Pe = sum(s^2) / (G^2 sum(b^2))  et  RSB_dB = 10 log10(RSB)
% -> G = sqrt( Ps / (Pb * 10^(RSB_dB/10)) )
G = sqrt(sum(s.^2) / (sum(b_bruit.^2) * 10^(15/10)))      % 0,0113
e = G*b_bruit;  x = s + e;
RSB = 10*log10(sum(s.^2)/sum(e.^2))                        % contrôle : 15 dB
figure; spectrogram(x, 512, 256, 512, fe, 'yaxis'); title('Parole bruitée');
% Le bruit = trait horizontal à 3,2 kHz sur toute la durée (même dans les silences).

%% 3.3.1 Q7 — Type du filtre H1(z) = 1 - 2r cos(2 pi f0/fs) z^-1 + r^2 z^-2
% Pas de dénominateur -> RIF d'ordre 2. Zéros : r exp(+-j 2 pi f0/fs).
% -> RÉJECTEUR (coupe-bande) centré en f0. r = 1 : zéros sur le cercle, |H(f0)| = 0.
% r < 1 : zéros à l'intérieur, atténuation seulement (encoche moins profonde).
f0 = fb;
figure; hold on
for r = [0.9 0.95 1]
    h1 = [1, -2*r*cos(2*pi*f0/fe), r^2];
    [H, f] = freqz(h1, 1, 2048, fe);  % (freqz de la réponse impulsionnelle h1 = TF de h1)
    plot(f, 20*log10(abs(H)));
end
hold off; grid on; legend('r = 0.9', 'r = 0.95', 'r = 1'); xlabel('f (Hz)'); ylabel('|H1| (dB)');

%% 3.3.1 Q8 — Filtrage avec r = 1, écoute, spectrogrammes avant/après
h1 = [1, -2*cos(2*pi*f0/fe), 1];
y = filter(h1, 1, x);
% soundsc(y, fe);
figure; subplot(2,1,1); spectrogram(x, 512, 256, 512, fe, 'yaxis'); title('Avant');
subplot(2,1,2); spectrogram(y, 512, 256, 512, fe, 'yaxis'); title('Après H1 (r = 1)');
% Le trait à 3,2 kHz disparaît. Mais H1 n'est pas plat ailleurs :
% |H1(0)| = 2 - 2cos(2 pi 0,2) = 1,38 et |H1(fe/2)| = 2,62 -> la parole est déformée
% (hautes fréquences renforcées). Solution : ajouter des pôles (TP4_bonus.m, partie 4.1).

% Suite (bonus 4.1 à 4.3) : TP4_bonus.m
