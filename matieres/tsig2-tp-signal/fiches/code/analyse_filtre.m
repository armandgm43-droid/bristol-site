function analyse_filtre(b, a, fe, M)
% ANALYSE_FILTRE  Pôles/zéros, réponse impulsionnelle, réponse fréquentielle.
%   b : coefficients de x[n], x[n-1], ... ; a : coefficients de y[n], y[n-1], ... (a(1) = 1)
if nargin < 3 || isempty(fe), fe = 1; end
if nargin < 4, M = 1024; end
figure;
subplot(2,2,1); zplane(b, a); title('Pôles (x) et zéros (o)');
subplot(2,2,2); [h, n] = impz(b, a, 30); stem(n, h); title('Réponse impulsionnelle h[n]'); xlabel('n');
[H, f] = freqz(b, a, M, 'whole', fe);
H = fftshift(H); f = f - fe/2;                     % axe centré [-fe/2, fe/2[
subplot(2,2,3); plot(f, abs(H)); grid on; title('|H(f)|'); xlabel('f (Hz, ou f_e = 1 : fréq. réduite)');
subplot(2,2,4); plot(f, unwrap(angle(H))); grid on; title('Phase (rad)'); xlabel('f');
fprintf('zéros : '); disp(roots(b).');
fprintf('pôles : '); disp(roots(a).');
fprintf('|pôles| : '); disp(abs(roots(a)).');
if all(abs(roots(a)) < 1), disp('=> filtre stable (pôles dans le cercle unité)');
else, disp('=> ATTENTION : filtre instable'); end
end
