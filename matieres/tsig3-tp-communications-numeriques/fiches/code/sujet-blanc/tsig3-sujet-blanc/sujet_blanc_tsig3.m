%% SUJET BLANC — TP noté TSIG3 (communications numériques sous MATLAB)
% Sujet d'entraînement inédit (Bristol), PAS un sujet officiel. Format imité de
% celui annoncé pour le TP noté : un script à compléter section par section,
% des fonctions .m à écrire (fichiers de ce dossier), des champs « Votre réponse : ».
%
% Durée conseillée : 2 h 40. Conditions de l'épreuve : pas de codes de TP,
% pas d'assistant IA. Documents : fiche Matlab, liste des fonctions de
% communications numériques (comme le jour J).
%
% Mode d'emploi
%  1. Dézipper l'archive dans un dossier vide et en faire le dossier courant.
%  2. Pour chaque fonction : ouvrir le fichier .m, SUPPRIMER la ligne error(...)
%     marquée « A SUPPRIMER », écrire le code (le commentaire décrit le
%     comportement attendu).
%  3. Taper « verifier_fonctions » dans la fenêtre de commande à tout moment :
%     il lance les tests des énoncés et affiche OK / ECHEC pour chaque fonction.
%  4. Exécuter ce script section par section (Ctrl + Entrée) et répondre dans
%     les champs « Votre réponse : ».
%  Si une fonction te bloque, tu peux copier SEULEMENT celle-là depuis le
%  corrigé (elle joue le rôle des fonctions compilées .p du jour J) pour
%  continuer la partie compréhension.
%
% Barème indicatif : partie 1 : 5 pts ; partie 2 : 3 pts ; partie 3 : 5 pts ;
% partie 4 : 3 pts ; partie 5 : 4 pts.

clear; close all; clc;

%% PARTIE 1 — Modulation M-PSK, mapping naturel
% Convention : log2(M) bits par symbole, bit de poids fort en premier ;
% constellation(k+1) est le symbole de l'étiquette k ; mapping naturel :
% l'étiquette k est portée par exp(j*2*pi*k/M).
%
% Q1.1 (compréhension) Pour une 8-PSK à mapping naturel :
%   a) combien de bits par symbole ? combien de symboles pour 2400 bits ?
%   b) quelle est la phase du symbole d'étiquette 110 ?
%   c) quelle est la distance minimale entre deux symboles (module 1) ?
%   d) quelles sont l'énergie par symbole Es et l'énergie par bit Eb ?
% Votre réponse :
%
%

%% Q1.2 (implémentation) cstl_psk(M) en mapping naturel, puis mod_psk et demod_psk.
% Tests : lancer verifier_fonctions (lignes cstl_psk naturel, mod_psk, demod_psk).
c8 = cstl_psk(8);
disp(c8)
x = mod_psk([0 1 1 1 1 0], c8);
disp(angle(x) / (pi/4))                       % attendu : 3  -2
disp(demod_psk([0.9+0.1j, -0.1+1.2j, -0.8-0.7j], c8))   % attendu : 0 0 0 0 1 0 1 0 1

%% Q1.3 Tracé des constellations (plot_cstl, facultatif) pour M = 4, 8, 16.
for M = [4 8 16]
    figure; plot_cstl(cstl_psk(M)); title(sprintf('%d-PSK, mapping naturel', M));
end

%% Q1.4 Aller-retour sans canal pour M = 2, 4, 8, 16 (N = 2400 bits).
N = 2400;
for M = [2 4 8 16]
    u = randi([0 1], 1, N);
    % À compléter : moduler, démoduler, afficher isequal(u_hat, u)

end

%% Q1.5 (compréhension) Piège de la transposition.
% Le code ci-dessous simule l'erreur classique : dans le démodulateur, y' au
% lieu de y.' conjugue les échantillons avant la décision.
M = 8; c = cstl_psk(M);
u = randi([0 1], 1, 3*1000);
x = mod_psk(u, c);
u_hat_faux = demod_psk(conj(x), c);
fprintf('Taux d''erreur binaire avec conjugaison : %.3f\n', mean(u_hat_faux ~= u));
% a) Pourquoi y a-t-il des erreurs alors qu'il n'y a aucun bruit ?
% b) Quels symboles sont malgré tout décidés correctement ?
% c) Pourquoi MATLAB n'affiche-t-il aucun message d'erreur ?
% Votre réponse :
%
%

%% PARTIE 2 — Codage de Gray
% Q2.1 (compréhension)
%   a) Donner la liste de Gray à 8 étiquettes obtenue par miroir à partir de 0, 1.
%   b) En QPSK à mapping naturel (00 -> 1, 01 -> j, 10 -> -1, 11 -> -j), combien
%      d'erreurs binaires si 00 est décidé à la place de 11 (symboles voisins) ?
%   c) À fort Eb/N0, quel lien entre TEB et taux d'erreur symbole (TES) avec Gray ?
% Votre réponse :
%
%

%% Q2.2 (implémentation) Ajouter l'argument is_gray à cstl_psk.
% Tests : verifier_fonctions (cstl_psk Gray M=4 et M=8, aller-retour).
disp(cstl_psk(4, true))                       % attendu : 1  j  -j  -1
figure; plot_cstl(cstl_psk(8, true)); title('8-PSK, Gray');

%% Q2.3 Naturel contre Gray à bruit identique (16-PSK).
% Le même bruit (sigma2 = 0.02) est ajouté aux deux signaux.
M = 16; Nsym = 20000;
u = randi([0 1], 1, 4*Nsym);
n = canal_awgn(zeros(1, Nsym), 0.02);         % bruit seul (partie 4)
% À compléter : moduler u avec cstl_psk(M) et cstl_psk(M, true), ajouter n,
% démoduler ; afficher le TES (identique ?) et le TEB de chaque mapping.

% Votre réponse (TES, TEB naturel, TEB Gray, rapport ; commenter) :
%
%

%% PARTIE 3 — Mise en forme et récepteur optimal
Ts = 1e-6; Fe = 10e6; Te = 1/Fe; Fse = Ts * Fe;
% Q3.1 (implémentation) shaping et recepteur_optimal (tests : verifier_fonctions).

%% Q3.2 Filtre rectangulaire, BPSK, sans bruit.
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
disp(r_n)
% a) Quelle est la forme de r_l ? Que valent les r_n ? Relier à Eg = R_g(0).
% b) Pourquoi le premier instant de décision est-il l'indice length(g) ?
% Votre réponse :
%
%

%% Q3.3 Échantillonnage décalé d'une demi-période symbole (filtre rectangulaire).
Ns = 1000;
s  = 2*randi([0 1], 1, Ns) - 1;
r_l = conv(shaping(s, Fse, g), conj(fliplr(g)));
r_dec = r_l(length(g) - Fse/2 + (1:Ns-1)*Fse);   % une demi-période trop tôt
disp(unique(round(r_dec)))
% Combien de valeurs distinctes ? Les exprimer en fonction de s_n et s_(n-1).
% Que devient la constellation en QPSK ? Comment s'appelle ce phénomène ?
% Votre réponse :
%
%

%% Q3.4 Filtre en racine de cosinus surélevé (alpha = 0.5, span = 8 Ts).
alpha = 0.5; span = 8;
g_rrc = rcosdesign(alpha, span, Fse, 'sqrt');
fprintf('length(g_rrc) = %d, Eg = %.4f\n', length(g_rrc), sum(abs(g_rrc).^2));
Ns = 5000;
s  = ((2*randi([0 1],1,Ns)-1) + 1j*(2*randi([0 1],1,Ns)-1)) / sqrt(2);   % QPSK
r_n = recepteur_optimal(shaping(s, Fse, g_rrc), Fse, g_rrc, Ns);
fprintf('max |r_n - Eg s_n| = %.2e\n', max(abs(r_n - sum(abs(g_rrc).^2)*s)));
figure; scatterplot(r_n); title('QPSK, RRC, sans bruit');
% a) Combien d'échantillons a g_rrc ? Que vaut Eg ? Comparer au rectangulaire.
% b) Le RRC seul vérifie-t-il le critère de Nyquist ? Et la cascade émission +
%    filtre adapté ? Pourquoi l'écart affiché n'est-il pas exactement nul ?
% c) Bande occupée par le signal émis (application numérique) ? Et avec le
%    filtre rectangulaire ?
% Votre réponse :
%
%

%% PARTIE 4 — Canal AWGN
% Q4.1 (implémentation) canal_awgn et sigma2_ebn0 (tests : verifier_fonctions).
n = canal_awgn(zeros(1, 1e5), 0.02);
fprintf('var(n) = %.4f ; var(real(n)) = %.4f\n', var(n), var(real(n)));

%% Q4.2 (compréhension)
% a) QPSK, filtre rectangulaire avec Fse = 10 (Eg = 10), Eb/N0 = 4 dB :
%    calculer sigma2 à la main, puis vérifier avec sigma2_ebn0.
% b) De combien varie sigma2 quand Eb/N0 augmente de 3 dB ? de 10 dB ?
% c) Un étudiant appelle sigma2_ebn0(..., 1, 1, nb) (Eg = 1) alors qu'il
%    utilise g = ones(1, 10). Son TEB mesuré sera-t-il trop haut ou trop bas ?
%    De combien de dB ses courbes seront-elles décalées ?
% Votre réponse :
%
%

%% PARTIE 5 — Taux d'erreur binaire
% Q5.1 (implémentation) Compléter compute_TEB.m (code à trous, lignes ???).
[TEB, Pb] = compute_TEB(4, cstl_psk(4, true), ones(1, 10), 10, 5000, 100);
fprintf('TEB = %.4f ; Pb = %.4f\n', TEB, Pb);    % Pb ~ 0.0125

%% Q5.2 QPSK : mapping naturel contre Gray, Eb/N0 de 0 à 8 dB.
ebn0 = 0:8; g = ones(1, Fse);
% À compléter : TEB naturel, TEB Gray et Pb ; tracer avec semilogy.

% Votre réponse (position des courbes, rapport à 8 dB, explication) :
%
%

%% Q5.3 8-PSK de Gray : filtre rectangulaire contre RRC, Eb/N0 de 0 à 10 dB.
ebn0 = 0:2:10;
% À compléter : compute_TEB avec ones(1, Fse) puis avec g_rrc ; tracer avec Pb.

% Le TEB dépend-il du filtre de mise en forme ? Pourquoi ?
% Votre réponse :
%
%

%% Q5.4 Quel Eb/N0 faut-il en 8-PSK de Gray pour Pb = 1e-4 ?
% (indice : fzero sur la formule de Pb, ou lecture sur une courbe théorique fine)
% Votre réponse :
%
%
