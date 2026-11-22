%% SUJET BLANC TSIG2 (Claude, Bristol) — CORRIGÉ (à n'ouvrir qu'après avoir composé)
% Énoncé : page « Sujet blanc » de Bristol. Lancer d'abord genere_sujet_blanc (crée parole_bruitee.mat).
clear; close all; clc

%% ===== Exercice 1 : résolution et fenêtrage =====
fe = 1000; f1 = 100; f2 = 107;
for N = [100 500]
    n = 0:N-1;
    x = cos(2*pi*f1/fe*n) + cos(2*pi*f2/fe*n);
    figure; tfd_centree(x, fe, 8192); xlim([50 160]);
    title(sprintf('N = %d (résolution f_e/N = %g Hz)', N, fe/N));
end
% Q4 : petite raie à -40 dB
N = 500; n = 0:N-1;
x = cos(2*pi*100/fe*n) + 0.01*cos(2*pi*130/fe*n);
M = 8192; f = (0:M-1)*fe/M;
Xr = abs(fft(x, M));                      Xr = 20*log10(Xr/max(Xr));
Xh = abs(fft(x .* hanning(N).', M));      Xh = 20*log10(Xh/max(Xh));
figure; plot(f, Xr, f, Xh); xlim([50 200]); ylim([-100 0]); grid on
legend('rectangulaire', 'Hann'); xlabel('f (Hz)'); ylabel('dB');

%% ===== Exercice 2 : un filtre RII =====
fe = 8000;
b = [1 1];  a = [1 -2*0.9*cos(pi/4) 0.81];      % a = [1 -1.2728 0.81]
analyse_filtre(b, a, fe);
[H, f] = freqz(b, a, 8192, fe);
[Hmax, i] = max(abs(H)); f_res = f(i)            % ~ 990 Hz, |H| ~ 13,8
h = impz(b, a, 8).'                              % 1  2.2728  2.0828  0.81 ...
N = 800; n = 0:N-1;
x = cos(2*pi*200/fe*n) + cos(2*pi*1000/fe*n) + cos(2*pi*3000/fe*n);
y = filter(b, a, x);
abs(freqz(b, a, [200 1000 3000], fe))            % 3.87  13.73  0.30
Hk = freqz(b, a, N, 'whole').';
figure; stem(0:N-1, abs(fft(y))); hold on; plot(0:N-1, abs(fft(x).*Hk), 'r.'); hold off
legend('|TFD(filter)|', '|X[k] H[k]|');

%% ===== Exercice 3 : débruitage =====
genere_sujet_blanc();                 % crée parole_bruitee.mat
load parole_bruitee.mat               % x, fe
[s, ~] = audioread('parole.wav'); s = s(:).';
M = length(x); X = fft(x); fk = (0:M-1)*fe/M;
[~, idx] = sort(abs(X(1:M/2)), 'descend');
f_parasites = fk(idx(1:2))            % 1000 Hz et 5000 Hz
RSB_entree = 10*log10(sum(s.^2)/sum((x - s).^2))          % 10 dB
% (a) réjecteurs RIF r = 1 en cascade
h = conv([1 -2*cos(2*pi*1000/fe) 1], [1 -2*cos(2*pi*5000/fe) 1]);
y1 = filter(h, 1, x);
RSB_rif = 10*log10(sum(s.^2)/sum((y1 - s).^2))            % ~ 2,9 dB : la parole est déformée !
% (b) réjecteurs à pôles, r = 0,98
r = 0.98;
A = conv([1 -2*r*cos(2*pi*1000/fe) r^2], [1 -2*r*cos(2*pi*5000/fe) r^2]);
y2 = filter(h, A, x);
RSB_rii = 10*log10(sum(s(3000:end).^2)/sum((y2(3000:end) - s(3000:end)).^2))   % ~ 18,8 dB
% (c) annulation directe dans la TFD
k = round([1000 5000]*M/fe);          % 11000 et 55000 (entiers : pas de fuite)
Z = X; Z([k+1, M-k+1]) = 0;
y3 = real(ifft(Z));
RSB_tfd = 10*log10(sum(s.^2)/sum((y3 - s).^2))            % ~ 55,6 dB
