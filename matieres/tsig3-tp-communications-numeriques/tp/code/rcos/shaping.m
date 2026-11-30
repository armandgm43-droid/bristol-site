function sl = shaping(s, Fse, g)
% SHAPING  Mise en forme : sur-echantillonnage d'un facteur Fse puis filtrage par g
%   s   : symboles (vecteur ligne ou colonne, reels ou complexes)
%   Fse : facteur de sur-echantillonnage (Ts/Te)
%   g   : reponse impulsionnelle echantillonnee du filtre de mise en forme
%   sl  : signal mis en forme, de longueur length(s)*Fse + length(g) - 1
s = s(:).';
g = g(:).';
s_up = zeros(1, length(s) * Fse);   % symbole suivi de Fse-1 zeros
s_up(1:Fse:end) = s;
sl = conv(s_up, g);
end
