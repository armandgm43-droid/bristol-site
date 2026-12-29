function [TEB, Pb] = compute_TEB(eb_n0_dB, constellation, g, Fse, Ns, max_bit_err)
% COMPUTE_TEB  TEB simule et probabilite d'erreur binaire theorique d'une
% chaine M-PSK en bande de base (CODE A TROUS : completer les lignes "???").
%   Entrees : eb_n0_dB, vecteur de Eb/N0 en dB ; constellation (cstl_psk) ;
%             g, filtre de mise en forme ; Fse ; Ns, symboles par paquet ;
%             max_bit_err, nombre d'erreurs binaires a atteindre par point.
%   Sorties : TEB (mesure) et Pb (theorique, mapping de Gray), meme taille
%             que eb_n0_dB.
%   Pb = Q(sqrt(2 Eb/N0)) si M = 2,
%   Pb ~ 2/log2(M) * Q(sqrt(2 log2(M) sin(pi/M)^2 Eb/N0)) sinon (qfunc).
%   Test : compute_TEB(4, cstl_psk(4, true), ones(1,10), 10, 5000, 100)
%          -> Pb ~ 0.0125, TEB a 10-20 % pres

%% Initialisation
M      = length(constellation);
nb     = ???;
Eg     = ???;                         % energie du filtre de mise en forme
sigA2  = ???;                         % puissance moyenne des symboles
sigma2 = sigma2_ebn0(???);

eb_n0 = 10.^(eb_n0_dB / 10);
if M == 2
    Pb = ???;
else
    Pb = ???;
end

%% Simulation
TEB = zeros(size(eb_n0_dB));
for i = 1:length(eb_n0_dB)
    error_cnt = 0;
    bit_cnt   = 0;
    while ???
        % Emetteur
        u   = randi([0 1], 1, ???);
        s   = mod_psk(u, constellation);
        sl  = ???;
        % Canal
        yl  = ???;
        % Recepteur
        r_n = ???;                    % ne pas oublier la normalisation
        u_hat = demod_psk(r_n, constellation);
        % Comptage
        error_cnt = ???;
        bit_cnt   = ???;
    end
    TEB(i) = error_cnt / bit_cnt;
end
end
