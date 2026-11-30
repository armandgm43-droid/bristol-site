%% TP TSIG3 — Codage de Gray
% Préparation du TP composite « Codage de Gray » (site du cours EEL7-TSIG3). Réponses et code rédigés par Claude, testés sous GNU Octave ; résultats attendus indiqués sous chaque section. Nécessite la Communications Toolbox (|scatterplot|). Les fonctions |cstl_psk| (avec l'argument |is_gray|), |mod_psk|, |demod_psk|, |plot_cstl| et |canal_awgn| sont définies *en fin de script* ; pour l'évaluation, garder aussi leurs fichiers |.m| dans le dossier.
% *Convention* : la case |k+1| de |constellation| contient le symbole de l'étiquette entière |k| (bits de poids fort en premier). Mapping naturel : |constellation(k+1)| = $e^{j2\pi k/M}$.

%% Partie théorique
% *T1 — QPSK naturelle.* 00 → 1, 01 → j, 10 → −1, 11 → −j. Les voisins de 1 (00) sont j (01) et −j (11) : décider 11 au lieu de 00 donne *2 erreurs binaires* ; de même 01 (j) et 10 (−1) sont voisins : 2 erreurs. Le mapping naturel n'est pas un codage de Gray.
% *T2 — Construction par miroir.* 0, 1 → 00, 01, 11, 10 → 000, 001, 011, 010, 110, 111, 101, 100 : deux étiquettes consécutives, *y compris la dernière et la première*, diffèrent d'un seul bit (adapté au cercle de la PSK).
% *T3 — Table QPSK de Gray.* Les étiquettes 0, 1, 3, 2 sont portées par 1, j, −1, −j : |constellation(1)| = 1, |constellation(2)| = j, |constellation(4)| = −1, |constellation(3)| = −j, soit |constellation = [1, j, -j, -1]|.
% *T4 — Formulation entière.* $L_{i+1} = [L_i,\ 2^i + \mathrm{renverse}(L_i)]$ ; $L_2 = [0, 1, 3, 2]$, $L_3 = [0, 1, 3, 2, 6, 7, 5, 4]$. C'est aussi $g(k) = k \oplus \lfloor k/2 \rfloor$.
% *T5 — TEB à fort RSB.* Presque toutes les erreurs se font vers un voisin, qui ne diffère que d'un bit sur $\log_2 M$ : $\mathrm{TEB} \approx \mathrm{TES}/\log_2 M$. En mapping naturel 16-PSK, deux voisins diffèrent en moyenne de 30/16 = 1,875 bit : TEB ≈ 1,875 TES/4.

%% Q1 — cstl_psk(M, is_gray)
clear; close all; clc;
rng(0);
disp(round(cstl_psk(4, true)))     % attendu : 1  j  -j  -1
disp(round(cstl_psk(4, false)))    % attendu : 1  j  -1  -j
disp(round(cstl_psk(4)))           % sans is_gray : mapping naturel
% *Attendu :* |1 j -j -1| (Gray) ; |1 j -1 -j| (naturel, aussi sans le 2e argument).

%% Q2 — Constellations de Gray (M = 4, 8, 16)
for M = [4 8 16]
    c = cstl_psk(M, true);
    figure; plot_cstl(c); title(sprintf('%d-PSK Gray', M));
    [~, ordre] = sort(mod(angle(c), 2*pi));   % étiquettes dans l'ordre de la phase
    k = ordre - 1;
    d = sum(dec2bin(bitxor(k, circshift(k, -1)), log2(M)) == '1', 2);
    fprintf('M = %2d : distance de Hamming entre voisins = %s\n', M, mat2str(unique(d).'));
end
% *Attendu :* trois figures ; distance de Hamming entre voisins = 1 pour M = 4, 8 et 16.

%% Q3 — TEB naturel et Gray en 16-PSK (même bruit)
Nb = 40000; M = 16; sigma2 = 0.02;
c1 = cstl_psk(M, false);
c2 = cstl_psk(M, true);
u  = randi([0 1], 1, Nb);
s1 = mod_psk(u, c1);
s2 = mod_psk(u, c2);
n  = canal_awgn(zeros(size(s1)), sigma2);   % un seul tirage de bruit pour les deux
y1 = s1 + n;
y2 = s2 + n;
TEB_naturel = mean(demod_psk(y1, c1) ~= u)
TEB_gray    = mean(demod_psk(y2, c2) ~= u)
[~, i1] = min(abs(c1(:) - y1), [], 1);
TES = mean(abs(c1(i1) - s1) > 1e-9)         % taux d'erreur symbole
rapport = TEB_naturel/TEB_gray
% *Attendu :* TES ≈ 0,05 (théorie $2Q(\sin(\pi/16)/0,1) = 0,051$) ; TEB Gray ≈ TES/4 ≈ 0,013 ; TEB naturel ≈ 0,024 ; rapport ≈ 1,9 (entre 1,7 et 2 selon le tirage).

%% Q4 — Nuages de points étiquetés
% scatterplot(..., h) n'accepte qu'une figure déjà créée par scatterplot :
% on trace d'abord le nuage, puis la constellation étiquetée par-dessus.
scatterplot(y1, 1, 0, '.'); hold on; plot_cstl(c1); hold off; title('Naturel');
scatterplot(y2, 1, 0, '.'); hold on; plot_cstl(c2); hold off; title('Gray');
% *Attendu :* deux nuages de même forme (même bruit, mêmes positions de symboles) ; seules les étiquettes changent. En Gray, deux voisins diffèrent d'un bit ; en naturel, jusqu'à 4 bits (entre 1111 et 0000).

%% Q5 — Pour aller plus loin : miroir et XOR
for M = [4 8 16]
    L = 0;
    for i = 1:log2(M), L = [L, 2^(i-1) + fliplr(L)]; end
    k = 0:M-1;
    fprintf('M = %2d : isequal(L, bitxor(k, floor(k/2))) = %d\n', M, isequal(L, bitxor(k, floor(k/2))));
end
% *Attendu :* 1 pour les trois valeurs de M.

%% Fonctions locales
% Noms et arguments imposés par les énoncés (le Live Script d'évaluation les appelle).
function constellation = cstl_psk(M, is_gray)
% Table M-PSK : constellation(k+1) = symbole de l'étiquette k ; Gray par miroir si is_gray
if nargin < 2, is_gray = false; end
symboles = exp(1j*2*pi*(0:M-1)/M);
if ~is_gray
    constellation = symboles;
    return
end
L = 0;
for i = 1:log2(M)
    L = [L, 2^(i-1) + fliplr(L)];             % L_{i+1} = [L_i, 2^i + renverse(L_i)]
end
constellation = zeros(1, M);
constellation(L + 1) = symboles;
end

function x = mod_psk(u, constellation)
% Bits -> symboles, log2(M) bits par symbole, poids fort en premier
u  = u(:).';
nb = log2(length(constellation));
B  = reshape(u, nb, []).';
k  = B * (2.^(nb-1:-1:0)).';
x  = constellation(k.' + 1);
end

function u_hat = demod_psk(y, constellation)
% Plus proche voisin, puis étiquette -> bits (poids fort en premier)
y  = y(:).';
c  = constellation(:);
nb = log2(length(c));
[~, idx] = min(abs(c - y), [], 1);
k = idx - 1;
B = zeros(nb, length(k));
for b = 1:nb
    B(b, :) = mod(floor(k/2^(nb-b)), 2);
end
u_hat = B(:).';
end

function plot_cstl(constellation)
% Constellation et étiquette binaire de chaque symbole
M = length(constellation); nb = log2(M);
plot(real(constellation), imag(constellation), 'ro', 'MarkerFaceColor', 'r'); hold on
for k = 0:M-1
    s = constellation(k+1);
    text(1.12*real(s), 1.12*imag(s), dec2bin(k, nb), 'HorizontalAlignment', 'center');
end
hold off; grid on; axis equal; axis([-1.4 1.4 -1.4 1.4]); xlabel('Re'); ylabel('Im');
end

function y = canal_awgn(x, sigma2)
% Bruit blanc gaussien complexe circulaire, variance totale sigma2 (sigma2/2 par composante)
y = x + sqrt(sigma2/2)*(randn(size(x)) + 1j*randn(size(x)));
end
