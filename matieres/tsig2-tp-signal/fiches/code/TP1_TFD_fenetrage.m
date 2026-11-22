%% TP1 — TFD et fenêtrage (poly TSIG2, partie 2.1)
% Rappels utiles :
%   - TFD sur M points : X[k] = sum_{n=0}^{N-1} x[n] exp(-j 2 pi k n / M), k = 0..M-1
%   - case k  <->  fréquence f = k*fe/M  (fréquence réduite fr = k/M)
%   - Matlab numérote à partir de 1 : la case k est X(k+1)
%   - fft(x, M) : M > N -> zéros ajoutés (zero padding) ; M < N -> signal TRONQUÉ
clear; close all; clc

%% 2.1 Q1 (tableau) — Expressions des transformées (à écrire sur papier)
% Temps continu / fréquence continue : X(f) = int x(t) exp(-j2 pi f t) dt, f dans R
% Temps discret / fréquence continue (TFCD) : Xe(f) = sum_n x[n] exp(-j2 pi f n Te),
%       périodique de période fe -> on observe f dans [-fe/2, fe/2]
% Temps discret / fréquence discrète (TFD) : X[k] = sum_n x[n] exp(-j2 pi k n/M),
%       k = 0..M-1 -> fréquences k*fe/M dans [0, fe[

%% 2.1.1 Q1 — Sinusoïde f0 = 300 Hz, fe = 3000 Hz, N = 2048
N = 2048; f0 = 300; fe = 3000;
n = 0:N-1;                            % vecteur LIGNE des indices
x = cos(2*pi*f0/fe*n);                % x[n] = cos(2 pi f0/fe n)
duree = N/fe                          % durée = N * Te = 0,683 s

%% 2.1.1 Q2 — Affichage
% Avec N = 2048, il y a f0*duree = 205 périodes : à l'écran, ça fait un "pavé" plein
% (le tracé relie les points, on ne voit plus la sinusoïde). C'est un problème
% d'affichage, pas de signal. On zoome : fe/f0 = 10 points par période.
figure; subplot(2,1,1); plot(n/fe, x); xlabel('t (s)'); title('N = 2048');
subplot(2,1,2); plot(n(1:128)/fe, x(1:128), '.-'); xlabel('t (s)'); title('N = 128');

%% 2.1.1 Q3 — TFCD théorique (papier)
% Signal infini : 2 Dirac de poids 1/2 en +f0 et -f0 (+-300 Hz),
% répétés tous les fe = 3000 Hz (le spectre d'un signal échantillonné est périodique).

%% 2.1.1 Q4-Q5 — TFD sur M = 512 puis M >> 512
% Relation : f = k*fe/M ; en fréquence réduite fr = f/fe = k/M.
% Attention : M = 512 < N = 2048 -> fft ne garde que les 512 premiers points !
% tfd_centree (fichier à part) trace |TFD| centrée, axe en Hz.
for M = [512 8192]
    figure; tfd_centree(x, fe, M);
end

%% 2.1.1 Q6 — Rôle de fft et fftshift, TFD centrée en Hz
% fft : calcule X[k] pour k = 0..M-1, donc les fréquences [0, fe[.
%       La moitié haute [fe/2, fe[ représente en fait les fréquences négatives.
% fftshift : échange les deux moitiés du vecteur -> f = 0 au centre, axe [-fe/2, fe/2[.
M = 8192;
X = fftshift(fft(x, M));
f = (-M/2:M/2-1)*fe/M;                % axe en Hz qui va avec fftshift (M pair)
figure; plot(f, abs(X)); xlabel('f (Hz)'); ylabel('|X(f)|'); grid on
title('TFD centrée');

%% 2.1.1 Q7 — Pourquoi pas 2 Dirac comme en théorie ?
% Le signal est limité à N points = multiplié par une fenêtre rectangulaire.
% En fréquence : chaque Dirac est remplacé par le spectre de la fenêtre (sinus cardinal),
% lobe principal de largeur 2*fe/N, avec des lobes secondaires.
% Augmenter M (zero padding) trace plus finement ce sinc, mais ne l'affine pas :
% la résolution dépend de N (durée observée), pas de M.

%% 2.1.2 Q1 — Relation théorique (papier)
% xw[n] = x[n].w[n]  ->  Xw(f) = X(f) * W(f)  (produit en temps = convolution en fréquence,
% convolution périodique sur une période). La TFD de xw échantillonne Xw aux fréquences k/M.

%% 2.1.2 Q2-Q3 — fx = 8/256 : 8 périodes ENTIÈRES dans la fenêtre, fe = 1
% TFCD théorique (signal infini) : 2 Dirac en +-8/256 (et répétés tous les 1).
N = 256; n = 0:N-1;
x = cos(2*pi*8/256*n);
X1 = abs(fft(x));            % M = N = 256
X2 = abs(fft(x, 2048));      % M = 2048 : zero padding
figure; plot((0:2047)/2048, X2); hold on; stem((0:N-1)/N, X1, 'r'); hold off
xlim([0 0.1]); grid on; xlabel('Fréquence réduite'); legend('M = 2048', 'M = N = 256');
title('f_x = 8/256');
% TFD d'une fenêtre rectangulaire de N points : |W(f)| = |sin(pi f N)/sin(pi f)|,
%   max N en 0, zéros tous les 1/N.
% M = N : les points de la TFD tombent pile au sommet (k = 8) et sur les ZÉROS du sinc
%   -> on voit 2 raies pures (k = 8 et k = 248), hauteur N/2 = 128.
% M = 2048 : on voit enfin la vraie forme, le sinus cardinal avec ses lobes.

%% 2.1.2 Q4 — fx = 8.5/256 : nombre NON entier de périodes
x = cos(2*pi*8.5/256*n);
X1 = abs(fft(x)); X2 = abs(fft(x, 2048));
figure; plot((0:2047)/2048, X2); hold on; stem((0:N-1)/N, X1, 'r'); hold off
xlim([0 0.1]); grid on; xlabel('Fréquence réduite'); legend('M = 2048', 'M = N = 256');
title('f_x = 8.5/256');
% Le pic est entre deux cases (8 et 9) : les points de la TFD ne tombent plus sur les
% zéros du sinc -> toutes les raies sont non nulles : FUITE SPECTRALE.
% Le max baisse (~84 au lieu de 128). Avec M = 2048 on voit le même sinc, décalé.

%% (En plus) Fenêtre de Hann — utile si on demande de "réduire la fuite"
% Hann : bords du signal adoucis -> lobes secondaires -31 dB (rect : -13 dB),
% mais lobe principal 2 fois plus large. hanning(N) est une COLONNE -> transposer.
w = hanning(N).';
Xh = abs(fft(x.*w, 2048)); Xr = abs(fft(x, 2048));
figure; plot((0:2047)/2048, 20*log10(Xh/max(Xh)), (0:2047)/2048, 20*log10(Xr/max(Xr)));
xlim([0 0.15]); ylim([-80 0]); grid on; legend('Hann', 'Rectangulaire'); ylabel('dB');
title('Rectangulaire vs Hann (en dB)');
