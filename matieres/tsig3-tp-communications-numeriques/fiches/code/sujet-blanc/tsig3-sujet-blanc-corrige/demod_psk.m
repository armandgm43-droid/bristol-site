function u_hat = demod_psk(y, constellation)
% DEMOD_PSK  Decision au plus proche voisin, puis etiquette -> bits (corrige).
y  = y(:).';                          % ligne, SANS conjuguer (.' et non ')
c  = constellation(:);                % colonne
nb = log2(length(c));
D  = abs(c - y);                      % D(m, n) = |y_n - c_m| (matrice M x Ns)
[~, idx] = min(D, [], 1);             % symbole le plus proche, colonne par colonne
k  = idx - 1;                         % etiquettes 0..M-1
B  = zeros(nb, length(k));
for b = 1:nb                          % bit de poids fort en premier
    B(b, :) = mod(floor(k / 2^(nb-b)), 2);
end
u_hat = B(:).';                       % lecture colonne par colonne
end
