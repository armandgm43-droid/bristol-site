function sigma2 = sigma2_ebn0(eb_n0_dB, sigA2, Eg, nb)
% SIGMA2_EBN0  Variance du bruit a appliquer pour un Eb/N0 donne.
%   Entrees : eb_n0_dB, vecteur de rapports Eb/N0 en dB ; sigA2, variance
%             (puissance moyenne) des symboles ; Eg, energie du filtre de mise
%             en forme ; nb, nombre de bits par symbole.
%   Sortie  : sigma2, vecteur de variances (meme taille que eb_n0_dB).
%   sigma2 = sigA2 * Eg / (nb * Eb/N0), avec Eb/N0 en lineaire.
%   Test : sigma2_ebn0([0 10], 1, 1, 2) -> 0.5000  0.0500

error('%s : fonction a ecrire (supprimer cette ligne)', mfilename);   % <- A SUPPRIMER

end
