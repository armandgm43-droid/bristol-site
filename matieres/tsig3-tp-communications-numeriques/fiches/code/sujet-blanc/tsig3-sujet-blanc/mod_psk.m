function x = mod_psk(u, constellation)
% MOD_PSK  Modulateur M-PSK : bits -> symboles.
%   Entrees : u, vecteur de bits (0/1) dont la longueur est un multiple de
%             nb = log2(M) ; constellation, table donnee par cstl_psk.
%   Sortie  : x, vecteur ligne de length(u)/nb symboles.
%   Les bits sont lus par paquets de nb, bit de poids fort en premier ;
%   le paquet d'etiquette k donne le symbole constellation(k+1).
%   Test : angle(mod_psk([0 1 1 1 1 0], cstl_psk(8))) / (pi/4) -> 3  -2

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
