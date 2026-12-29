function y = canal_awgn(x, sigma2)
% CANAL_AWGN  Canal a bruit additif blanc gaussien (bande de base).
%   Entrees : x, signal (reel ou complexe) ; sigma2, variance totale du bruit.
%   Sortie  : y = x + n, ou n est un bruit gaussien complexe circulaire de meme
%             taille que x, de variance sigma2 (sigma2/2 sur la partie reelle,
%             sigma2/2 sur la partie imaginaire, independantes).
%   Tests : var(canal_awgn(zeros(1,1e5), 0.02))       -> environ 0.02
%           var(real(canal_awgn(zeros(1,1e5), 0.02))) -> environ 0.01

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
