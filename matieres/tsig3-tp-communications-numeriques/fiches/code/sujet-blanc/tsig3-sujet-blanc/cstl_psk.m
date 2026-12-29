function constellation = cstl_psk(M, is_gray)
% CSTL_PSK  Table de correspondance d'une M-PSK.
%   constellation = cstl_psk(M)          : mapping naturel
%   constellation = cstl_psk(M, is_gray) : is_gray = true pour le codage de Gray
%
%   Entrees : M (puissance de 2), is_gray (logique, false par defaut).
%   Sortie  : vecteur ligne de taille M ; constellation(k+1) est le symbole
%             (de module 1) qui porte l'etiquette binaire k, k = 0..M-1.
%   Mapping naturel : l'etiquette k est portee par exp(j*2*pi*k/M).
%   Gray : deux symboles voisins ont des etiquettes qui different d'un seul bit ;
%          la k-ieme etiquette de la liste de Gray (construite par miroir) est
%          portee par exp(j*2*pi*k/M).
%   Tests : cstl_psk(4) -> 1, j, -1, -j ; cstl_psk(4, true) -> 1, j, -j, -1

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
