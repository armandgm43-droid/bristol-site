function r_n = recepteur_optimal(y_l, Fse, g, Ns)
% RECEPTEUR_OPTIMAL  Filtre adapte g_a[n] = g*[-n] (rendu causal), puis
% echantillonnage au rythme symbole aux instants de maximum
%   y_l : signal recu ; Fse : sur-echantillonnage ; g : filtre d'emission
%   Ns  : nombre de symboles a recuperer ; r_n : echantillons de decision
y_l = y_l(:).';
g   = g(:).';
r_l = conv(y_l, conj(fliplr(g)));             % filtre adapte causal
r_n = r_l(length(g) + (0:Ns-1) * Fse);        % retard total : length(g)-1 echantillons
end
