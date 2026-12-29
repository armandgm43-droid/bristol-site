%% CORRIGÉ DU SUJET BLANC — TP noté TSIG3
% Sujet d'entraînement inédit (Bristol), pas un sujet officiel. Réponses et
% valeurs : voir la page « Sujet blanc » de Bristol (valeurs obtenues en
% exécutant ce script). Les tirages étant aléatoires, tes valeurs mesurées
% différeront légèrement.

clear; close all; clc;

%% PARTIE 1 — Q1.2 Tests
c8 = cstl_psk(8);
x = mod_psk([0 1 1 1 1 0], c8);
disp(angle(x) / (pi/4))                                   % 3  -2
disp(demod_psk([0.9+0.1j, -0.1+1.2j, -0.8-0.7j], c8))     % 0 0 0 0 1 0 1 0 1

%% Q1.3 Constellations
for M = [4 8 16]
    figure; plot_cstl(cstl_psk(M)); title(sprintf('%d-PSK, mapping naturel', M));
end

%% Q1.4 Aller-retour sans canal
N = 2400;
for M = [2 4 8 16]
    u = randi([0 1], 1, N);
    c = cstl_psk(M);
    u_hat = demod_psk(mod_psk(u, c), c);
    fprintf('M = %2d : isequal = %d\n', M, isequal(u_hat, u));
end

%% Q1.5 Piège de la transposition
M = 8; c = cstl_psk(M);
u = randi([0 1], 1, 3*1000);
x = mod_psk(u, c);
u_hat_faux = demod_psk(conj(x), c);
fprintf('Taux d''erreur binaire avec conjugaison : %.3f\n', mean(u_hat_faux ~= u));
k = 0:M-1;
fprintf('Etiquette decidee pour k = 0..7 : %s\n', mat2str(mod(M - k, M)));

%% PARTIE 2 — Q2.2
disp(cstl_psk(4, true))
figure; plot_cstl(cstl_psk(8, true)); title('8-PSK, Gray');

%% Q2.3 Naturel contre Gray à bruit identique (16-PSK)
M = 16; Nsym = 20000;
u = randi([0 1], 1, 4*Nsym);
n = canal_awgn(zeros(1, Nsym), 0.02);
cn = cstl_psk(M); cg = cstl_psk(M, true);
y_nat  = mod_psk(u, cn) + n;
y_gray = mod_psk(u, cg) + n;
u_nat  = demod_psk(y_nat, cn);
u_gray = demod_psk(y_gray, cg);
% TES : symbole faux si au moins un des 4 bits du paquet est faux
tes_nat  = mean(any(reshape(u_nat  ~= u, 4, []), 1));
tes_gray = mean(any(reshape(u_gray ~= u, 4, []), 1));
teb_nat  = mean(u_nat ~= u);
teb_gray = mean(u_gray ~= u);
fprintf('TES nat = %.4f, TES Gray = %.4f\n', tes_nat, tes_gray);
fprintf('TEB nat = %.4f, TEB Gray = %.4f, rapport = %.2f, TES/4 = %.4f\n', ...
        teb_nat, teb_gray, teb_nat/teb_gray, tes_gray/4);

%% PARTIE 3
Ts = 1e-6; Fe = 10e6; Fse = Ts * Fe;

%% Q3.2 Rectangulaire, BPSK
g  = ones(1, Fse);
Ns = 10;
s  = 2*randi([0 1], 1, Ns) - 1;
sl = shaping(s, Fse, g);
r_l = conv(sl, conj(fliplr(g)));
r_n = recepteur_optimal(sl, Fse, g, Ns);
t  = (0:length(r_l)-1) / Fe;
figure; plot(t*1e6, r_l); hold on
stem((length(g) - 1 + (0:Ns-1)*Fse) / Fe * 1e6, r_n); hold off; grid on
xlabel('t (\mus)'); title('Sortie du filtre adapté (rectangulaire)');
fprintf('r_n ./ s = %s ; Eg = %d\n', mat2str(r_n ./ s), sum(abs(g).^2));

%% Q3.3 Échantillonnage décalé
Ns = 1000;
s  = 2*randi([0 1], 1, Ns) - 1;
r_l = conv(shaping(s, Fse, g), conj(fliplr(g)));
r_dec = r_l(length(g) - Fse/2 + (1:Ns-1)*Fse);
disp(unique(round(r_dec)))
fprintf('max |r_dec - 5 s_n - 5 s_(n-1)| = %g\n', max(abs(r_dec - 5*s(2:end) - 5*s(1:end-1))));
sq = ((2*randi([0 1],1,Ns)-1) + 1j*(2*randi([0 1],1,Ns)-1)) / sqrt(2);
rq = conv(shaping(sq, Fse, g), conj(fliplr(g)));
rq = rq(length(g) - Fse/2 + (1:Ns-1)*Fse);
fprintf('QPSK decalee : %d points distincts\n', numel(unique(round(1e6*rq))));

%% Q3.4 RRC
alpha = 0.5; span = 8;
g_rrc = rcosdesign(alpha, span, Fse, 'sqrt');
fprintf('length(g_rrc) = %d, Eg = %.4f\n', length(g_rrc), sum(abs(g_rrc).^2));
Ns = 5000;
s  = ((2*randi([0 1],1,Ns)-1) + 1j*(2*randi([0 1],1,Ns)-1)) / sqrt(2);
r_n = recepteur_optimal(shaping(s, Fse, g_rrc), Fse, g_rrc, Ns);
fprintf('max |r_n - Eg s_n| = %.2e\n', max(abs(r_n - sum(abs(g_rrc).^2)*s)));
p = conv(g_rrc, conj(fliplr(g_rrc)));
pk = p(1:Fse:end); [~, ic] = max(abs(pk));
fprintf('g_rrc tous les Ts (autour du max) : %s\n', mat2str(g_rrc(1:Fse:end), 3));
fprintf('p tous les Ts hors centre : max = %.2e\n', max(abs(pk([1:ic-1, ic+1:end]))));
fprintf('Bande (1+alpha)/Ts = %.2f MHz\n', (1+alpha)/Ts/1e6);

%% PARTIE 4
n = canal_awgn(zeros(1, 1e5), 0.02);
fprintf('var(n) = %.4f ; var(real(n)) = %.4f\n', var(n), var(real(n)));
fprintf('sigma2_ebn0(4, 1, 10, 2) = %.4f\n', sigma2_ebn0(4, 1, 10, 2));
fprintf('rapports : +3 dB -> %.3f ; +10 dB -> %.3f\n', ...
        sigma2_ebn0(0,1,1,1)/sigma2_ebn0(3,1,1,1), sigma2_ebn0(0,1,1,1)/sigma2_ebn0(10,1,1,1));

%% PARTIE 5 — Q5.1
[TEB, Pb] = compute_TEB(4, cstl_psk(4, true), ones(1, 10), 10, 5000, 100);
fprintf('TEB = %.4f ; Pb = %.4f\n', TEB, Pb);

%% Q5.2 Naturel contre Gray (QPSK)
ebn0 = 0:8; g = ones(1, Fse);
[TEB_nat, Pb4]  = compute_TEB(ebn0, cstl_psk(4, false), g, Fse, 5000, 100);
TEB_gray        = compute_TEB(ebn0, cstl_psk(4, true),  g, Fse, 5000, 100);
figure; semilogy(ebn0, Pb4, 'k-', ebn0, TEB_nat, 'ro--', ebn0, TEB_gray, 'bs--'); grid on
xlabel('E_b/N_0 (dB)'); ylabel('TEB'); legend('P_b théorique', 'naturel', 'Gray');
fprintf('Eb/N0   Pb        TEB nat   TEB Gray  nat/Gray\n');
fprintf('%4d   %.2e  %.2e  %.2e  %.2f\n', [ebn0; Pb4; TEB_nat; TEB_gray; TEB_nat./TEB_gray]);

%% Q5.3 8-PSK de Gray : rectangulaire contre RRC
ebn0 = 0:2:10; c8g = cstl_psk(8, true);
[TEB_rect, Pb8] = compute_TEB(ebn0, c8g, ones(1, Fse), Fse, 5000, 100);
TEB_rrc         = compute_TEB(ebn0, c8g, g_rrc,        Fse, 5000, 100);
figure; semilogy(ebn0, Pb8, 'k-', ebn0, TEB_rect, 'ro--', ebn0, TEB_rrc, 'bs--'); grid on
xlabel('E_b/N_0 (dB)'); ylabel('TEB'); legend('P_b théorique', 'rectangulaire', 'RRC');
fprintf('Eb/N0   Pb        TEB rect  TEB RRC\n');
fprintf('%4d   %.2e  %.2e  %.2e\n', [ebn0; Pb8; TEB_rect; TEB_rrc]);

%% Q5.4 Eb/N0 pour Pb = 1e-4 (8-PSK)
f = @(x) 2/3 * qfunc(sqrt(2*3*sin(pi/8)^2 * 10^(x/10))) - 1e-4;
fprintf('8-PSK : Eb/N0 = %.2f dB\n', fzero(f, 10));
f4 = @(x) qfunc(sqrt(2*10^(x/10))) - 1e-4;
fprintf('QPSK  : Eb/N0 = %.2f dB\n', fzero(f4, 8));
