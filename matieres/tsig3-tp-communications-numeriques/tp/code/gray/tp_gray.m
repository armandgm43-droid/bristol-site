% TP_GRAY  TSIG3 - Codage de Gray : partie pratique
% Necessite cstl_psk.m, mod_psk.m, demod_psk.m, plot_cstl.m, canal_awgn.m
clear; close all; clc;

%% Q1 - cstl_psk(M, is_gray) : verification
disp('round(cstl_psk(4, true))  ='); disp(round(cstl_psk(4, true)))
disp('round(cstl_psk(4, false)) ='); disp(round(cstl_psk(4, false)))
disp('round(cstl_psk(4))        ='); disp(round(cstl_psk(4)))

%% Q2 - Constellations de Gray (M = 4, 8, 16)
for M = [4 8 16]
    c = cstl_psk(M, true);
    figure; plot_cstl(c); title(sprintf('%d-PSK Gray', M));
    % controle : etiquettes de deux symboles voisins (ordre de la phase) -> 1 bit d'ecart
    [~, ordre] = sort(mod(angle(c), 2*pi));
    k = ordre - 1;                                 % etiquettes dans l'ordre de la phase
    d = sum(dec2bin(bitxor(k, circshift(k, -1)), log2(M)) == '1', 2);
    fprintf('M = %2d : distance de Hamming entre voisins = %s\n', M, mat2str(unique(d).'));
end

%% Q3 - TEB naturel / Gray en 16-PSK, meme bruit
Nb = 40000; M = 16; sigma2 = 0.02;
c1 = cstl_psk(M, false);
c2 = cstl_psk(M, true);
u  = randi([0 1], 1, Nb);
s1 = mod_psk(u, c1);
s2 = mod_psk(u, c2);
n  = canal_awgn(zeros(size(s1)), sigma2);          % un seul tirage de bruit
y1 = s1 + n;
y2 = s2 + n;
TEB_naturel = mean(demod_psk(y1, c1) ~= u);
TEB_gray    = mean(demod_psk(y2, c2) ~= u);
[~, i1] = min(abs(c1(:) - y1), [], 1);            % symboles decides
[~, i2] = min(abs(c2(:) - y2), [], 1);
TES1 = mean(abs(c1(i1) - s1) > 1e-9);              % taux d'erreur symbole
TES2 = mean(abs(c2(i2) - s2) > 1e-9);
fprintf('Naturel : TES = %.4f, TEB = %.4f (TES/log2(M) = %.4f)\n', TES1, TEB_naturel, TES1/log2(M));
fprintf('Gray    : TES = %.4f, TEB = %.4f (TES/log2(M) = %.4f)\n', TES2, TEB_gray, TES2/log2(M));
fprintf('Rapport TEB naturel / TEB Gray = %.2f\n', TEB_naturel/TEB_gray);

%% Q4 - Nuages de points etiquetes
% scatterplot n'accepte en dernier argument qu'une figure deja creee par scatterplot :
% on trace d'abord le nuage, puis on superpose la constellation etiquetee.
h1 = scatterplot(y1, 1, 0, '.'); hold on; plot_cstl(c1); hold off; title('Naturel');
h2 = scatterplot(y2, 1, 0, '.'); hold on; plot_cstl(c2); hold off; title('Gray');

%% Q5 - Pour aller plus loin : miroir = k xor floor(k/2)
for M = [4 8 16]
    L = 0;
    for i = 1:log2(M), L = [L, 2^(i-1) + fliplr(L)]; end
    k = 0:M-1;
    fprintf('M = %2d : isequal(L, bitxor(k, floor(k/2))) = %d\n', M, isequal(L, bitxor(k, floor(k/2))));
end

