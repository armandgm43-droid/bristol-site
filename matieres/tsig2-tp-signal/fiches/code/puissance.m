function P = puissance(x)
% PUISSANCE  Somme des carrés (définition du poly : RSB = sum s^2 / sum e^2).
%   Pour la puissance moyenne, diviser par length(x) ; le RSB est le même
%   si s et e ont la même longueur.
P = sum(abs(x(:)).^2);
end
