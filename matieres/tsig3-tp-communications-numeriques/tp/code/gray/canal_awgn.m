function y = canal_awgn(x, sigma2)
% CANAL_AWGN  Ajoute un bruit blanc gaussien complexe circulaire de variance totale sigma2
%   (variance sigma2/2 sur la partie reelle et sur la partie imaginaire)
n = sqrt(sigma2/2) * (randn(size(x)) + 1j*randn(size(x)));
y = x + n;
end
