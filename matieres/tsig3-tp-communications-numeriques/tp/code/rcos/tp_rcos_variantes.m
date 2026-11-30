% TP_RCOS_VARIANTES  TSIG3 - Racine de cosinus sureleve : pour aller plus loin
% Influence du roll-off alpha et de la longueur (span) du filtre.
clear; close all; clc;
Ts = 1e-6; Fe = 10e6; Te = 1/Fe; Fse = 10; Nfft = 1024; Ns = 5000;
f = (-Nfft/2 : Nfft/2-1) * Fe / Nfft;
s = ((2*randi([0 1], 1, Ns) - 1) + 1j * (2*randi([0 1], 1, Ns) - 1)) / sqrt(2);
fprintf('alpha  span  bande (MHz)  retard (us)  ISI max/Rg(0)\n');
figure;
for alpha = [0.1 0.5 1]
    for span = [4 8 16]
        g   = rcosdesign(alpha, span, Fse, 'sqrt');
        r_n = recepteur_optimal(shaping(s, Fse, g), Fse, g, Ns);
        Rg0 = sum(abs(g).^2);
        fprintf('%4.1f  %4d  %8.2f  %10g  %12.2e\n', alpha, span, (1+alpha)/Ts/1e6, ...
                (length(g)-1)*Te*1e6, max(abs(r_n - Rg0*s)) / Rg0);
        if span == 8
            G2 = abs(fftshift(fft(g, Nfft))).^2;
            plot(f/1e6, 10*log10(G2/max(G2))); hold on;
        end
    end
end
hold off; grid on; ylim([-80 5]); xlabel('f (MHz)'); ylabel('|G(f)|^2 (dB)');
legend('\alpha = 0,1', '\alpha = 0,5', '\alpha = 1'); title('Influence du roll-off (span = 8)');
