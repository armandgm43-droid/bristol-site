function G = gain_pour_rsb(s, b, rsb_vise_db)
% GAIN_POUR_RSB  Amplitude G telle que RSB(s, G*b) = rsb_vise_db (dB).
%   b : bruit d'amplitude 1 (même taille que s).
%   RSB = Ps / (G^2 Pb)  =>  G = sqrt( Ps / (Pb * 10^(RSB/10)) )
G = sqrt(puissance(s) / (puissance(b) * 10^(rsb_vise_db/10)));
end
