function genere_sujet_blanc()
% GENERE_SUJET_BLANC  Crée parole_bruitee.mat (variables x, fe) pour l'exercice 3
% du sujet blanc. Ne pas lire ce fichier avant d'avoir fait l'exercice !
[s, fe] = audioread('parole.wav'); s = s(:).'; n = 0:length(s)-1;
b = cos(2*pi*1000/fe*n) + 0.5*cos(2*pi*5000/fe*n);
G = sqrt(sum(s.^2)/(sum(b.^2)*10^(10/10)));
x = s + G*b;
save('parole_bruitee.mat', 'x', 'fe');
disp('parole_bruitee.mat créé (x, fe).');
end
