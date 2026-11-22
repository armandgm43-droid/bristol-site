%% TP4 — Bonus : pour aller plus loin (poly TSIG2, partie 4)
% Besoin de : parole.wav, biomed.mat
clear; close all; clc

%% Préparation — parole bruitée comme en 3.3 (fb = 0,2 fe, RSB = 15 dB)
[s, fe] = audioread('parole.wav');   % fe = 16000 Hz
s = s(:).';  N = length(s);  n = 0:N-1;
fb = 0.2*fe;                          % 3200 Hz
b_bruit = cos(2*pi*fb/fe*n);
G = sqrt(sum(s.^2) / (sum(b_bruit.^2) * 10^(15/10)));   % RSB de 15 dB
x = s + G*b_bruit;

%% 4.1 Q9 — Réponse du réjecteur H1 (r = 1) en amplitude et en phase
f0 = fb;
h1 = [1, -2*cos(2*pi*f0/fe), 1];
figure; freqz(h1, 1, 4096, fe);       % sans sortie, freqz trace module (dB) et phase
title('H1, r = 1');
% Module : trou très profond en f0, mais remonte fort loin de f0 (pas plat).
% Phase : linéaire par morceaux (RIF à coefficients symétriques), saut de pi en f0.

%% 4.1 Q10 — Pôles et zéros de H1
figure; zplane(h1, 1);
% 2 zéros SUR le cercle unité en exp(+-j 2 pi f0/fe) -> réjection totale à f0.
% 2 pôles en z = 0 (toujours le cas d'un RIF) : ils n'agissent pas sur le module.
% Loin des zéros, rien ne compense -> |H1| varie beaucoup : allure non plate.

%% 4.1 Q11 — Vérifier les zéros, puis H2 = B/A avec des pôles juste derrière les zéros
z0 = exp(1j*2*pi*f0/fe);
roots(h1)                             % = z0 et conj(z0) (0,309 +- 0,951j)
B = real(poly([z0 conj(z0)]));        % poly : coefficients à partir des racines (= h1)
% A a pour racines r*z0 et conj(r*z0) : même angle que les zéros, rayon r < 1.
figure; hold on
for r = [0.8 0.9 0.99]
    A = real(poly([r*z0 r*conj(z0)]));        % = [1, -2r cos(2 pi f0/fe), r^2]
    [H, f] = freqz(B, A, 4096, fe);
    plot(f, 20*log10(abs(H)));
end
hold off; grid on; ylim([-40 5]); xlabel('f (Hz)'); ylabel('|H2| (dB)');
legend('r = 0.8', 'r = 0.9', 'r = 0.99');
r = 0.99;
A = real(poly([r*z0 r*conj(z0)]));
figure; zplane(B, A); title('H2, r = 0.99');
% Loin de f0, un point du cercle "voit" le pôle et le zéro presque au même endroit :
% leurs effets se compensent -> |H2| ~ 1 (plat). Près de f0, le zéro (sur le cercle)
% l'emporte -> encoche. Plus r -> 1, plus l'encoche est étroite (filtre plus sélectif).
% r < 1 obligatoire : pôles dans le cercle -> stable.

%% 4.1 Q12 — Filtrage de la parole bruitée par H2
y2 = filter(B, A, x);
% soundsc(y2, fe);
figure; spectrogram(y2, 512, 256, 512, fe, 'yaxis'); title('Après H2');
% Bruit retiré ET parole quasi intacte (contrairement à H1 seul).

%% 4.2 Q13 — Débruitage sur la TF : condition sur M
% Pour reconstruire x par TFD inverse, il faut M >= N (sinon on a perdu des points).
% Avec M = N, ifft redonne exactement les N échantillons.
M = N;
X = fft(x, M);

%% 4.2 Q14 — TF du signal bruité avec les indices, mise à zéro du bruit
figure; plot(1:M, abs(X)); xlabel('indice Matlab (1..M)'); ylabel('|X|');
title('TFD de la parole bruitée : 2 pics = +fb et -fb');
% Indice de fb : k0 = fb*M/fe -> case Matlab k0+1 ; fréquence négative -> case M-k0+1.
k0 = round(fb*M/fe)                   % 35200 (entier : le bruit tombe pile sur une case)
Xd = X;
Xd([k0+1, M-k0+1]) = 0;               % annuler la raie ET sa symétrique
% Si k0 n'était pas entier, l'énergie fuit sur les cases voisines : en annuler quelques-unes
%   Xd([k0+1+(-2:2), M-k0+1+(-2:2)]) = 0;

%% 4.2 Q15 — Reconstruction par TFD inverse et écoute
y3 = real(ifft(Xd));                  % real : retire les infimes parties imaginaires d'arrondi
% soundsc(y3, fe);
RSB_avant = 10*log10(sum(s.^2)/sum((x - s).^2))     % 15 dB
RSB_apres = 10*log10(sum(s.^2)/sum((y3 - s).^2))    % ~ 65 dB
% Très efficace ici car le bruit est une sinusoïde stationnaire pile sur une case,
% mais il faut tout le signal enregistré (pas en temps réel, contrairement à filter).

%% 4.3.2 Q1 — Signal biomédical (ECG) : durée, tracé
S = load('biomed.mat');               % structure : champs fe, signal, signal_b
fe = S.fe                             % 360 Hz
sig = S.signal(:).';  N = length(sig);
duree = N/fe                          % 5120 / 360 = 14,2 s
t = (0:N-1)/fe;
figure; plot(t, sig); xlabel('t (s)'); title('ECG');

%% 4.3.2 Q2 — Fréquence maximale représentable et TFD
% Shannon : fmax = fe/2 = 180 Hz.
figure; tfd_centree(sig, fe); title('TFD de l''ECG');

%% 4.3.2 Q3 — Signal bruité : temps et TFD
sb = S.signal_b(:).';
figure; subplot(2,1,1); plot(t, sb); xlabel('t (s)'); title('ECG bruité');
subplot(2,1,2); tfd_centree(sb, fe);
% On reconnaît mal l'ECG : une oscillation rapide est superposée.

%% 4.3.2 Q4 — Où est le bruit ? Quel filtre ?
% Sur la TFD : un pic net, en +-50 Hz (secteur électrique). UNE seule fréquence à éliminer.
% Idéalement : |H| = 0 en fb et |H| = 1 ailleurs -> réjecteur RII (pôles derrière les zéros).
% Pour trouver fb par le calcul : comparer les spectres bruité et propre
% (le max brut de |TFD| tombe sur la ligne de base, vers 0 Hz).
Sb = abs(fft(sb)); S0 = abs(fft(sig)); fk = (0:N-1)*fe/N;
[~, i] = max(Sb(1:floor(N/2)) - S0(1:floor(N/2)));
fb = fk(i)                            % ~ 50 Hz
zb = exp(1j*2*pi*fb/fe);
B = real(poly([zb conj(zb)]));        % B(z) = 1 - 2cos(2 pi fb/fe) z^-1 + z^-2
A = real(poly([0.95*zb 0.95*conj(zb)]));   % A(z) = 1 - 2r cos(2 pi fb/fe) z^-1 + r^2 z^-2, r = 0,95
y_rii = filter(B, A, sb);
figure; subplot(2,1,1); plot(t, sb, t, y_rii); legend('bruité', 'débruité (RII)'); xlabel('t (s)');
subplot(2,1,2); tfd_centree(y_rii, fe); title('TFD après RII : pic à 50 Hz supprimé');

%% 4.3.3 Q5 — Filtre RIF H(z) = 1 - 2cos(2 pi fb/fe) z^-1 + z^-2 et phase
h = [1, -2*cos(2*pi*fb/fe), 1];
y_rif = filter(h, 1, sb);
figure; freqz(h, 1, 1024, fe); title('RIF symétrique : phase linéaire');
figure; freqz(B, A, 1024, fe); title('RII : phase non linéaire près de fb');
figure; subplot(2,1,1); plot(t, sig, t, y_rif); legend('ECG propre', 'RIF'); xlim([0 3]);
subplot(2,1,2); plot(t, sig, t, y_rii); legend('ECG propre', 'RII'); xlim([0 3]);
% RIF : coefficients symétriques h[k] = h[2-k] -> phase LINÉAIRE -> retard de groupe
%   constant (1 échantillon) -> la FORME de l'ECG est conservée (important pour le diagnostic).
%   Mais le gain n'est pas 1 ailleurs (|H(0)| ~ 0,71) : l'amplitude est modifiée.
% RII : gain ~ 1 partout sauf en fb, mais phase non linéaire près de fb
%   -> retard variable selon la fréquence (petite déformation).
abs(polyval(h, 1))                    % gain du RIF en f = 0
