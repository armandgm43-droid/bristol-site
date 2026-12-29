function x = mod_psk(u, constellation)
% MOD_PSK  Bits -> symboles (corrige).
%   log2(M) bits par symbole, bit de poids fort en premier.
u  = u(:).';
nb = log2(length(constellation));
if mod(length(u), nb) ~= 0
    error('mod_psk : length(u) doit etre un multiple de log2(M).');
end
B = reshape(u, nb, []).';             % une ligne par symbole (nb colonnes)
k = B * (2.^(nb-1:-1:0)).';           % etiquette entiere de chaque symbole
x = constellation(k.' + 1);           % +1 : indices MATLAB a partir de 1
end
