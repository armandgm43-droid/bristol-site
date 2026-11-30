function u_hat = demod_psk(y, constellation)
% DEMOD_PSK  Decision au plus proche voisin, puis etiquette -> bits (poids fort en premier)
y  = y(:).';
c  = constellation(:);
nb = log2(length(c));
[~, idx] = min(abs(c - y), [], 1);  % distance de chaque echantillon a chaque symbole
k = idx - 1;
B = zeros(nb, length(k));
for b = 1:nb
    B(b, :) = mod(floor(k / 2^(nb-b)), 2);
end
u_hat = B(:).';
end
