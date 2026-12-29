function sl = shaping(s, Fse, g)
% SHAPING  Sur-echantillonnage d'un facteur Fse puis filtrage par g (corrige).
%   length(sl) = length(s)*Fse + length(g) - 1
s = s(:).';
g = g(:).';
s_up = zeros(1, length(s) * Fse);     % chaque symbole suivi de Fse-1 zeros
s_up(1:Fse:end) = s;
sl = conv(s_up, g);
end
