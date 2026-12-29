function [TEB, Pb] = compute_TEB(eb_n0_dB, constellation, g, Fse, Ns, max_bit_err)
% COMPUTE_TEB  TEB simule et Pb theorique d'une chaine M-PSK en bande de base (corrige).
M     = length(constellation);
nb    = log2(M);
Eg    = sum(abs(g).^2);
sigA2 = mean(abs(constellation).^2);
sigma2 = sigma2_ebn0(eb_n0_dB, sigA2, Eg, nb);

eb_n0 = 10.^(eb_n0_dB / 10);
if M == 2
    Pb = qfunc(sqrt(2*eb_n0));
else
    Pb = 2/nb * qfunc(sqrt(2*nb*sin(pi/M)^2 * eb_n0));
end

TEB = zeros(size(eb_n0_dB));
for i = 1:length(eb_n0_dB)
    error_cnt = 0;
    bit_cnt   = 0;
    while error_cnt < max_bit_err
        u   = randi([0 1], 1, Ns*nb);                  % emetteur
        s   = mod_psk(u, constellation);
        sl  = shaping(s, Fse, g);
        yl  = canal_awgn(sl, sigma2(i));               % canal
        r_n = recepteur_optimal(yl, Fse, g, Ns) / Eg;  % recepteur, normalise
        u_hat = demod_psk(r_n, constellation);
        error_cnt = error_cnt + sum(u_hat ~= u);
        bit_cnt   = bit_cnt + length(u);
    end
    TEB(i) = error_cnt / bit_cnt;
end
end
