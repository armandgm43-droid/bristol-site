%% TP 2.1.2 — Effet du fenêtrage
clear; close all;
N = 256; n = 0:N-1;
for fx = [8/256, 8.5/256]
    x = cos(2*pi*fx*n);                       % fe = 1 : fréquence réduite
    X1 = abs(fft(x));                         % M = N = 256
    X2 = abs(fft(x, 2048));                   % M = 2048 (zero padding)
    figure;
    plot((0:2047)/2048, X2); hold on
    stem((0:N-1)/N, X1, 'r'); hold off; xlim([0 0.1]); grid on
    xlabel('Fréquence réduite'); ylabel('|X|'); legend('M = 2048', 'M = N = 256');
    title(sprintf('f_x = %g/256', fx*256));
    fprintf('fx = %g/256 : max M=N : %.1f (k = %d), nb de |X1| > 1 : %d\n', ...
        fx*256, max(X1), find(X1 == max(X1), 1) - 1, sum(X1 > 1));
end
% fx = 8/256 : 8 périodes exactes ; M = N : 2 raies pures (k = 8 et 248, hauteur N/2 = 128),
%   car la TFD échantillonne le sinus cardinal exactement à ses zéros.
% M = 2048 : on voit le sinus cardinal (Dirichlet) de la fenêtre : |W(f)| = |sin(pi f N)/sin(pi f)|
% fx = 8.5/256 : nombre non entier de périodes ; même M = N, la TFD tombe entre les zéros :
%   fuite spectrale (toutes les raies non nulles), max réduit (~ 2/pi * 128 ~ 81).
% Fenêtre de Hann : réduit les lobes secondaires (-31 dB au lieu de -13 dB), lobe principal 2x plus large
w = hanning(N).';  xw = cos(2*pi*8.5/256*n).*w;
figure; plot((0:2047)/2048, 20*log10(abs(fft(xw, 2048))/max(abs(fft(xw, 2048))))); hold on
xr = cos(2*pi*8.5/256*n);
plot((0:2047)/2048, 20*log10(abs(fft(xr, 2048))/max(abs(fft(xr, 2048))))); hold off
xlim([0 0.15]); ylim([-80 0]); grid on; legend('Hann', 'Rectangulaire'); ylabel('dB');
