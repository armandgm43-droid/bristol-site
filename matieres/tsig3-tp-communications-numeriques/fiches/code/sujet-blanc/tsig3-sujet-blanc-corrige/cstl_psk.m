function constellation = cstl_psk(M, is_gray)
% CSTL_PSK  Table de correspondance M-PSK (corrige).
%   constellation(k+1) = symbole portant l'etiquette k (k = 0..M-1)
%   is_gray = false (defaut) : mapping naturel, constellation(k+1) = exp(j*2*pi*k/M)
%   is_gray = true           : codage de Gray (construction par miroir)
if nargin < 2
    is_gray = false;
end
k = 0:M-1;
symboles = exp(1j*2*pi*k/M);          % symboles ranges par phase croissante
if ~is_gray
    constellation = symboles;
    return
end
L = 0;                                % liste de Gray a 1 element
for i = 1:log2(M)
    L = [L, 2^(i-1) + fliplr(L)];     % miroir : liste, puis liste renversee + 2^(i-1)
end
constellation = zeros(1, M);
constellation(L + 1) = symboles;      % l'etiquette L(k+1) est portee par le k-ieme symbole
end
