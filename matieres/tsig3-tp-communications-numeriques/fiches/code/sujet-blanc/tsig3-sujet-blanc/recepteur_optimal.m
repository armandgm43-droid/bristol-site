function r_n = recepteur_optimal(y_l, Fse, g, Ns)
% RECEPTEUR_OPTIMAL  Filtre adapte puis echantillonnage au rythme symbole.
%   Entrees : y_l, signal recu ; Fse, facteur de sur-echantillonnage ;
%             g, filtre d'emission ; Ns, nombre d'echantillons a renvoyer.
%   Sortie  : r_n, les Ns echantillons de decision.
%   Filtre adapte causal : conj(fliplr(g)). On preleve la sortie a partir de
%   l'indice length(g), puis tous les Fse echantillons.
%   Test : recepteur_optimal(shaping([1 -1 1], 4, ones(1,4)), 4, ones(1,4), 3) -> 4 -4 4

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
