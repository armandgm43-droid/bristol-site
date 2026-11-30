%% TP TSIG3 — Racine de cosinus surélevé
% Préparation du TP unitaire « Filtres de mise en forme : racine de cosinus surélevé » (site du cours EEL7-TSIG3). Réponses et code rédigés par Claude, testés sous GNU Octave ; résultats attendus indiqués sous chaque section. Lancer section par section (*Ctrl + Entrée*) ou tout le script (*F5*). Nécessite la Communications Toolbox (|rcosdesign|, |scatterplot|). Les fonctions |shaping| et |recepteur_optimal| sont définies *en fin de script* (fonctions locales) ; pour le Live Script d'évaluation, garder aussi |shaping.m| et |recepteur_optimal.m| dans le dossier.

%% Paramètres
% $T_s = 1\,\mu s$, $F_e = 10$ MHz, $F_{se} = T_s/T_e = 10$, roll-off $\alpha = 0,5$, retard de groupe $T_g = 4T_s$ : le filtre est tronqué sur $[0, 2T_g]$, soit un span de 8 temps symbole.
clear; close all; clc;
rng(0);                        % tirages reproductibles
Ts    = 1e-6;                  % temps symbole (s)
Fe    = 10e6;                  % fréquence d'échantillonnage (Hz)
Te    = 1/Fe;
Fse   = round(Ts/Te);          % facteur de sur-échantillonnage = 10
alpha = 0.5;                   % roll-off
Tg    = 4*Ts;                  % retard de groupe du filtre
span  = 2*Tg/Ts;               % durée du filtre en Ts = 8

%% Partie théorique
% *T1 — Span et nombre d'échantillons.* $\mathrm{span} = 2T_g/T_s = 8$ ; $N_g = \mathrm{span} \times F_{se} + 1 = 81$ échantillons (de 0 à 8 µs inclus).
% *T2 — Critère de Nyquist.* Le RRC seul ne le vérifie pas : son spectre est la racine d'un cosinus surélevé, et ses échantillons en $T_g + kT_s$ ne sont pas nuls. La cascade $p = g * g_a$ le vérifie : $|G(f)|^2$ est un cosinus surélevé (partage demi-Nyquist : pas d'IES et filtre adapté).
% *T3 — Retard.* $g$ et $g_a$ sont maximaux en $T_g$ : le maximum de $p$ est en $2T_g = 8\,\mu s$. Premier symbole décidable à 8 µs ; en MATLAB, indice |length(g)| puis tous les |Fse|.
% *T4 — Spectre.* $|G(f)|^2$ est plat jusqu'à $(1-\alpha)/(2T_s) = 0,25$ MHz, à −3 dB en $1/(2T_s) = 0,5$ MHz, nul au-delà de $(1+\alpha)/(2T_s) = 0,75$ MHz : bande $B = (1+\alpha)/T_s = 1,5$ MHz.
% *T5 — Influence de α.* $B = (1+\alpha)/T_s$ croît linéairement de 1 MHz ($\alpha = 0$) à 2 MHz ($\alpha = 1$) ; un α faible demande une réponse impulsionnelle plus longue.

%% Q1 — Filtre en racine de cosinus surélevé
g  = rcosdesign(alpha, span, Fse, 'sqrt');
tg = (0:length(g)-1)*Te;
[~, imax] = max(g);
fprintf('length(g) = %d ; maximum en %g us ; sum(g.^2) = %g\n', length(g), tg(imax)*1e6, sum(abs(g).^2));
figure; plot(tg*1e6, g); hold on;
stem(tg(1:Fse:end)*1e6, g(1:Fse:end), 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('g(t)'); title('Racine de cosinus surélevé (\alpha = 0,5)');
% *Attendu :* |length(g)| = 81, maximum en 4 µs, |sum(g.^2)| = 1 : |rcosdesign| normalise à l'énergie unité, donc $R_g(0) = 1$ (au TP rectangulaire, $R_g(0) = F_{se}$).

%% Q2 — Cascade filtre d'émission et filtre adapté
p  = conv(g, conj(fliplr(g)));
tp = (0:length(p)-1)*Te;
pk = p(1:Fse:end);
[~, ic] = max(abs(pk));
fprintf('length(p) = %d ; p(centre) = %.4f ; plus grand échantillon hors centre : %.2e\n', ...
        length(p), real(pk(ic)), max(abs(pk([1:ic-1, ic+1:end]))));
figure; plot(tp*1e6, real(p)); hold on;
stem(tp(1:Fse:end)*1e6, real(pk), 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('p(t)'); title('Cascade g * g_a (cosinus surélevé)');
% *Attendu :* 161 échantillons, maximum 1 en 8 µs ; échantillons hors centre d'environ $7\times10^{-4}$ (troncature du RRC).

%% Q3 — Réponse en fréquence
Nfft = 1024;
G  = fftshift(fft(g, Nfft));
f  = (-Nfft/2 : Nfft/2-1)*Fe/Nfft;          % [-Fe/2, Fe/2[
G2 = abs(G).^2 / max(abs(G).^2);
B  = (1 + alpha)/(2*Ts);
figure; plot(f/1e6, 10*log10(G2)); grid on;
xline(-B/1e6, '--r'); xline(B/1e6, '--r');
xlabel('f (MHz)'); ylabel('|G(f)|^2 normalisé (dB)'); ylim([-80 5]);
title('Réponse en fréquence du filtre RRC');
% *Attendu :* −3 dB en 0,5 MHz ; au-delà de ±0,79 MHz, moins de −36,8 dB (lobes dus à la troncature, pas des zéros exacts).

%% Q4 — Fonction shaping
disp(shaping([1 -1 1], 4, ones(1,4)))
% *Attendu :* |1 1 1 1 -1 -1 -1 -1 1 1 1 1 0 0 0|.

%% Q5 — 10 symboles BPSK mis en forme
Ns = 10;
s  = 2*randi([0 1], 1, Ns) - 1;
sl = shaping(s, Fse, g);
tl = (0:length(sl)-1)*Te;
im = round(Tg/Te) + 1 + (0:Ns-1)*Fse;       % instants Tg + m Ts
fprintf('length(sl) = %d\n', length(sl));
figure; plot(tl*1e6, real(sl)); hold on;
stem(tl(im)*1e6, s*max(g), 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('s_l(t)'); legend('s_l(t)', 's_m \cdot max(g) en T_g + mT_s');
title('BPSK mise en forme (RRC)');
% *Attendu :* |length(sl)| = 180. $s_l$ n'est pas constant par morceaux et ne passe pas exactement par les symboles : $g$ seul n'est pas un filtre de Nyquist.

%% Q6 — Fonction recepteur_optimal
disp(recepteur_optimal(shaping([1 -1 1], 4, ones(1,4)), 4, ones(1,4), 3))
% *Attendu :* |4 -4 4| ($R_g(0) = 4$ pour |ones(1,4)|).

%% Q7 — Sortie du filtre adapté (BPSK)
r_l = conv(sl, conj(fliplr(g)));
r_n = recepteur_optimal(sl, Fse, g, Ns);
tr  = (0:length(r_l)-1)*Te;
in  = length(g) + (0:Ns-1)*Fse;
fprintf('premier r_n en %g us ; r_n.*s entre %.4f et %.4f\n', tr(in(1))*1e6, min(real(r_n).*s), max(real(r_n).*s));
figure; plot(tr*1e6, real(r_l)); hold on;
stem(tr(in)*1e6, real(r_n), 'filled'); hold off; grid on;
xlabel('t (\mus)'); ylabel('r_l(t)'); title('Sortie du filtre adapté (BPSK)');
% *Attendu :* premier échantillon en 8 µs ; $r_n \approx \pm R_g(0) = \pm 1$ à quelques $10^{-3}$ près.

%% Q8 — Constellation QPSK (5000 symboles)
Ns  = 5000;
sI  = 2*randi([0 1], 1, Ns) - 1;
sQ  = 2*randi([0 1], 1, Ns) - 1;
s   = (sI + 1j*sQ)/sqrt(2);
r_n = recepteur_optimal(shaping(s, Fse, g), Fse, g, Ns);
Rg0 = sum(abs(g).^2);
fprintf('max|r_n - Rg(0) s_n| = %.2e (Rg(0) = %.3f)\n', max(abs(r_n - Rg0*s)), Rg0);
scatterplot(r_n); title('Constellation après le récepteur optimal');
% *Attendu :* écart maximal de l'ordre de $4\times10^{-3}$, petit devant $R_g(0) = 1$ mais non nul : interférence résiduelle due à la troncature.

%% Q9 — Pour aller plus loin : roll-off et span
fprintf('alpha  span  bande (MHz)  retard (us)  écart/Rg(0)\n');
figure; hold on;
for a = [0.1 0.5 1]
    for sp = [4 8 16]
        gv  = rcosdesign(a, sp, Fse, 'sqrt');
        r_n = recepteur_optimal(shaping(s, Fse, gv), Fse, gv, Ns);
        fprintf('%4.1f  %4d  %8.2f  %10g  %10.2e\n', a, sp, (1+a)/Ts/1e6, ...
                (length(gv)-1)*Te*1e6, max(abs(r_n - sum(abs(gv).^2)*s))/sum(abs(gv).^2));
        if sp == 8
            Gv = abs(fftshift(fft(gv, Nfft))).^2;
            plot(f/1e6, 10*log10(Gv/max(Gv)));
        end
    end
end
hold off; grid on; ylim([-80 5]); xlabel('f (MHz)'); ylabel('|G(f)|^2 (dB)');
legend('\alpha = 0,1', '\alpha = 0,5', '\alpha = 1'); title('Influence du roll-off (span = 8)');
% *Attendu (écart relatif, ordre de grandeur selon le tirage) :* α = 0,1 : ≈ 41 % / 24 % / 6 % (span 4 / 8 / 16) ; α = 0,5 : ≈ 2 % / 0,4 % / 0,1 % ; α = 1 : ≈ 0,35 % / 0,17 % / 0,06 %. α plus grand : bande plus large mais filtre plus court ; span plus grand : constellation plus serrée mais retard $2T_g = \mathrm{span} \times T_s$ plus long.

%% Fonctions locales
% Noms et arguments imposés par l'énoncé (le Live Script d'évaluation les appelle).
function sl = shaping(s, Fse, g)
% Sur-échantillonnage (symbole suivi de Fse-1 zéros) puis filtrage par g
s = s(:).';  g = g(:).';
s_up = zeros(1, length(s)*Fse);
s_up(1:Fse:end) = s;
sl = conv(s_up, g);                         % Ns*Fse + length(g) - 1 échantillons
end

function r_n = recepteur_optimal(y_l, Fse, g, Ns)
% Filtre adapté causal conj(fliplr(g)), puis échantillonnage au rythme symbole
y_l = y_l(:).';  g = g(:).';
r_l = conv(y_l, conj(fliplr(g)));
r_n = r_l(length(g) + (0:Ns-1)*Fse);        % maximum de la cascade à l'indice length(g)
end
