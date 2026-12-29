function sigma2 = sigma2_ebn0(eb_n0_dB, sigA2, Eg, nb)
% SIGMA2_EBN0  Variance du bruit pour un Eb/N0 donne en dB (corrige).
%   sigma2 = sigA2 * Eg / (nb * Eb/N0), Eb/N0 lineaire ; accepte un vecteur.
eb_n0  = 10.^(eb_n0_dB / 10);
sigma2 = sigA2 * Eg ./ (nb * eb_n0);
end
