%% (Bonus 4.1, tombe souvent aux partiels) Réjecteur à pôles : H2 = B(z)/A(z)
clear; close all;
[s, fe] = audioread('parole.wav'); s = s(:).';
n = 0:length(s)-1; f0 = 0.2*fe;
x = s + gain_pour_rsb(s, cos(2*pi*f0/fe*n), 15)*cos(2*pi*f0/fe*n);
z0 = exp(1j*2*pi*f0/fe);
B = real(poly([z0, conj(z0)]));            % = [1, -2cos(2pi f0/fe), 1]
figure; hold on
for r = [0.8 0.9 0.99]
    A = real(poly([r*z0, r*conj(z0)]));     % = [1, -2r cos(2pi f0/fe), r^2]
    [H, f] = freqz(B, A, 4096, fe); plot(f, 20*log10(abs(H)));
end
hold off; grid on; legend('r = 0.8', 'r = 0.9', 'r = 0.99'); ylim([-40 5]); xlabel('f (Hz)');
A = real(poly([0.99*z0, 0.99*conj(z0)]));
y = filter(B, A, x);
% Pôle très proche du zéro : leurs effets se compensent partout sauf près de f0
% -> |H| ~ 1 ailleurs, encoche d'autant plus étroite que r -> 1 ; stable tant que r < 1.
fprintf('RSB entrée %.1f dB ; écart y - s (après transitoire) : %.1f dB sous s\n', ...
    15, 10*log10(puissance(s(2000:end))/puissance(y(2000:end)-s(2000:end))));
