function r_n = recepteur_optimal(y_l, Fse, g, Ns)
% RECEPTEUR_OPTIMAL  Filtre adapte causal puis echantillonnage au rythme symbole (corrige).
%   Premier instant de decision : indice length(g) (retard length(g)-1).
y_l = y_l(:).';
g   = g(:).';
r_l = conv(y_l, conj(fliplr(g)));     % g_a[n] = g*[Lg-1-n]
r_n = r_l(length(g) + (0:Ns-1)*Fse);
end
