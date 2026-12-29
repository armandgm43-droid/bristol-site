function u_hat = demod_psk(y, constellation)
% DEMOD_PSK  Demodulateur M-PSK : echantillons recus -> bits.
%   Entrees : y, echantillons de decision (complexes) ; constellation, table
%             donnee par cstl_psk.
%   Sortie  : u_hat, vecteur ligne de bits (nb = log2(M) bits par echantillon,
%             bit de poids fort en premier).
%   Decision au plus proche voisin (distance euclidienne dans le plan complexe).
%   Attention : transposer avec .' et non ' (qui conjugue).
%   Test : demod_psk([0.9+0.1j, -0.1+1.2j, -0.8-0.7j], cstl_psk(8)) -> 0 0 0 0 1 0 1 0 1

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
