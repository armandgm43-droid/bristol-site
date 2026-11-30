% TP_RCOS  TSIG3 - Racine de cosinus sureleve : partie pratique (questions 1 a 8)
% Necessite shaping.m et recepteur_optimal.m dans le meme dossier,
% et rcosdesign (Communications Toolbox de MATLAB).
clear; close all; clc;

%% Parametres
Ts    = 1e-6;            % temps symbole (s)
Fe    = 10e6;            % frequence d'echantillonnage (Hz)
Te    = 1 / Fe;
Fse   = round(Ts / Te);  % facteur de sur-echantillonnage = 10
alpha = 0.5;             % roll-off
Tg    = 4 * Ts;          % retard de groupe du filtre
span  = 2 * Tg / Ts;     % = 8 temps symbole

%% Q1 - Filtre de mise en forme en racine de cosinus sureleve
g  = rcosdesign(alpha, span, Fse, 'sqrt');
tg = (0:length(g)-1) * Te;
fprintf('Q1 : length(g) = %d ; maximum en t = %g us ; energie sum(g.^2) = %g\n', ...
        length(g), tg(g == max(g)) * 1e6, sum(abs(g).^2));
figure; plot(tg*1e6, g, 'b'); hold on;
stem(tg(1:Fse:end)*1e6, g(1:Fse:end), 'r', 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('g(t)'); title('Racine de cosinus sureleve (\alpha = 0,5)');
legend('g(t)', 'echantillons tous les T_s');

%% Q2 - Cascade filtre d'emission + filtre adapte : p = g * g_a
p  = conv(g, conj(fliplr(g)));
tp = (0:length(p)-1) * Te;
pk = p(1:Fse:end);                          % echantillons tous les Ts (indice 1 = t = 0)
[~, ic] = max(abs(pk));
fprintf('Q2 : length(p) = %d ; maximum en t = %g us ; p(central) = %.6f (Rg(0) = %.6f)\n', ...
        length(p), tp(abs(p) == max(abs(p))) * 1e6, pk(ic), sum(abs(g).^2));
fprintf('     plus grand echantillon hors centre : %.2e\n', max(abs(pk([1:ic-1, ic+1:end]))));
figure; plot(tp*1e6, real(p), 'b'); hold on;
stem(tp(1:Fse:end)*1e6, real(pk), 'r', 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('p(t)'); title('Cascade g * g_a (cosinus sureleve)');

%% Q3 - Reponse en frequence |G(f)|^2
Nfft = 1024;
G  = fftshift(fft(g, Nfft));
f  = (-Nfft/2 : Nfft/2-1) * Fe / Nfft;
G2 = abs(G).^2 / max(abs(G).^2);
B  = (1 + alpha) / (2 * Ts);
fprintf('Q3 : bande occupee [-%.2f ; %.2f] MHz ; |G|^2 a 0,5 MHz = %.1f dB ; max au-dela de B = %.1f dB\n', ...
        B/1e6, B/1e6, 10*log10(interp1(f, G2, 0.5e6)), 10*log10(max(G2(abs(f) > B*1.05))));
figure; plot(f/1e6, 10*log10(G2), 'b'); grid on;
if exist('xline', 'file'), xline(-B/1e6, 'r--'); xline(B/1e6, 'r--');
else, hold on; plot([-1 -1; 1 1]' * B/1e6, [-100 5; -100 5]', 'r--'); hold off; end
xlabel('f (MHz)'); ylabel('|G(f)|^2 normalise (dB)'); ylim([-80 5]);
title('Reponse en frequence de la racine de cosinus sureleve');

%% Q4 - Test de la fonction shaping
disp('Q4 : shaping([1 -1 1], 4, ones(1,4)) ='); disp(shaping([1 -1 1], 4, ones(1, 4)));

%% Q5 - 10 symboles BPSK mis en forme
Ns = 10;
s  = 2 * randi([0 1], 1, Ns) - 1;
sl = shaping(s, Fse, g);
tl = (0:length(sl)-1) * Te;
im = round(Tg/Te) + 1 + (0:Ns-1) * Fse;     % instants Tg + m Ts
fprintf('Q5 : length(sl) = %d ; ecart max |sl(Tg + mTs)| / |s_m| : %.3f a %.3f\n', ...
        length(sl), min(abs(sl(im))), max(abs(sl(im))));
figure; plot(tl*1e6, real(sl), 'b'); hold on;
stem(tl(im)*1e6, s, 'r', 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('s_l(t)'); title('BPSK mise en forme en racine de cosinus sureleve');
legend('s_l(t)', 's_m en T_g + mT_s');

%% Q6 - Test du recepteur optimal
disp('Q6 : recepteur_optimal(shaping([1 -1 1],4,ones(1,4)),4,ones(1,4),3) =');
disp(recepteur_optimal(shaping([1 -1 1], 4, ones(1, 4)), 4, ones(1, 4), 3));

%% Q7 - Sortie du filtre adapte pour les 10 symboles BPSK
r_l = conv(sl, conj(fliplr(g)));
r_n = recepteur_optimal(sl, Fse, g, Ns);
tr  = (0:length(r_l)-1) * Te;
in  = length(g) + (0:Ns-1) * Fse;
fprintf('Q7 : premier echantillon en t = %g us ; r_n .* s : %.4f a %.4f (Rg(0) = %.4f)\n', ...
        tr(in(1))*1e6, min(real(r_n).*s), max(real(r_n).*s), sum(abs(g).^2));
figure; plot(tr*1e6, real(r_l), 'b'); hold on;
stem(tr(in)*1e6, real(r_n), 'r', 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('r_l(t)'); title('Sortie du filtre adapte (BPSK)');

%% Q8 - 5000 symboles QPSK
Ns  = 5000;
s   = ((2*randi([0 1], 1, Ns) - 1) + 1j * (2*randi([0 1], 1, Ns) - 1)) / sqrt(2);
r_n = recepteur_optimal(shaping(s, Fse, g), Fse, g, Ns);
Rg0 = sum(abs(g).^2);
fprintf('Q8 : max|r_n - Rg(0) s_n| = %.2e (Rg(0) = %.4f)\n', max(abs(r_n - Rg0 * s)), Rg0);
figure; plot(real(r_n), imag(r_n), '.'); grid on; axis equal;
xlabel('Re'); ylabel('Im'); title('Constellation apres le recepteur optimal (QPSK)');
