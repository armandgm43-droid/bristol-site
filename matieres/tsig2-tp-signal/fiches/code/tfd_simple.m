function [X, f] = tfd_simple(x, fe, M, tracer)
% TFD_SIMPLE  Module de la TFD NON centrée, axe de 0 à fe (Hz).
%   Indice Matlab k+1 <-> fréquence k*fe/M.  Utile pour lire les indices à annuler.
if nargin < 3 || isempty(M), M = length(x); end
if nargin < 4, tracer = 1; end
X = fft(x, M);
f = (0:M-1) * fe / M;
if tracer
    plot(f, abs(X)); grid on
    xlabel('Fréquence (Hz)'); ylabel('|X[k]|');
end
end
