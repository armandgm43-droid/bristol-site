function sl = shaping(s, Fse, g)
% SHAPING  Mise en forme des symboles.
%   Entrees : s, symboles ; Fse, facteur de sur-echantillonnage (Ts/Te) ;
%             g, reponse impulsionnelle echantillonnee du filtre d'emission.
%   Sortie  : sl, signal mis en forme : chaque symbole est suivi de Fse-1
%             zeros, puis le tout est convolue par g.
%             length(sl) = length(s)*Fse + length(g) - 1
%   Test : shaping([1 -1 1], 4, ones(1, 4)) -> 1 1 1 1 -1 -1 -1 -1 1 1 1 1 0 0 0

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
