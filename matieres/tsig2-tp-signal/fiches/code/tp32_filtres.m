%% TP 3.2 — Effet fréquentiel du filtrage (T1 et T2)
clear; close all;
N = 256; n = 0:N-1;
x = cos(2*pi*4/256*n) + cos(2*pi*32/256*n) + cos(2*pi*124/256*n);
% T1 : y[n] = 1/3 y[n-1] + 1/3 x[n] + 1/3 x[n-1]
% filter(b, a, x) : a(1) y[n] + a(2) y[n-1] + ... = b(1) x[n] + b(2) x[n-1] + ...
% => les termes en y passent À GAUCHE : signe changé !
b1 = [1/3 1/3];  a1 = [1 -1/3];
% T2 : y[n] = 1/3 y[n-1] + 2/3 x[n] - 2/3 x[n-1]
b2 = [2/3 -2/3]; a2 = [1 -1/3];
for F = {{b1, a1, 'T1'}, {b2, a2, 'T2'}}
    b = F{1}{1}; a = F{1}{2}; nom = F{1}{3};
    y = filter(b, a, x);
    X = fft(x); Y = fft(y);
    H = freqz(b, a, N, 'whole');        % H[k] = H(e^{j 2 pi k/N}), k = 0..N-1
    figure; subplot(3,1,1); plot(n, x, n, y); legend('x', 'y'); title(nom)
    subplot(3,1,2); stem(0:N-1, abs(X)); hold on; stem(0:N-1, abs(Y), 'r'); hold off
    legend('|X[k]|', '|Y[k]|');
    subplot(3,1,3); plot(0:N-1, abs(Y), 'o', 0:N-1, abs(X.*H.'), '.');
    legend('|Y| par filter', '|X H|');
    fprintf('%s : |H| en k = 4, 32, 124 : %s\n', nom, mat2str(abs(H([5 33 125])).', 3));
    fprintf('%s : écart max |Y - XH| = %.3g (transitoire : filter part de conditions nulles)\n', ...
        nom, max(abs(Y - X.*H.')));
    analyse_filtre(b, a, 1);
end
% T1 : zéro en z = -1 (f = 1/2), pôle en 1/3 -> PASSE-BAS (H(1) = 1, H(-1) = 0) : lisse
% T2 : zéro en z = +1 (f = 0), pôle en 1/3  -> PASSE-HAUT (H(1) = 0, H(-1) = 1) : dérive
