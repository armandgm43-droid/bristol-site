function [X, f] = tfd_centree(x, fe, M, tracer)
% TFD_CENTREE  Module de la TFD centrée en 0, axe en Hz.
%   [X, f] = tfd_centree(x, fe)        TFD sur M = length(x) points
%   [X, f] = tfd_centree(x, fe, M)     TFD sur M points (zero padding si M > N)
%   [X, f] = tfd_centree(x, fe, M, 0)  calcule sans tracer
%   X : TFD complexe centrée (fftshift) ; f : fréquences en Hz, de -fe/2 à fe/2 - fe/M
if nargin < 3 || isempty(M), M = length(x); end
if nargin < 4, tracer = 1; end
X = fftshift(fft(x, M));
f = (-M/2 : M/2-1) * fe / M;          % M pair ; pour M impair : (-(M-1)/2:(M-1)/2)*fe/M
if mod(M, 2) == 1, f = (-(M-1)/2 : (M-1)/2) * fe / M; end
if tracer
    plot(f, abs(X)); grid on
    xlabel('Fréquence (Hz)'); ylabel('|X(f)|');
    title(sprintf('Module de la TFD, M = %d points', M));
end
end
