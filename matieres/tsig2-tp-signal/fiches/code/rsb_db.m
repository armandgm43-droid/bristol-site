function r = rsb_db(s, e)
% RSB_DB  Rapport signal sur bruit en dB : 10 log10( sum s^2 / sum e^2 ).
r = 10*log10(puissance(s) / puissance(e));
end
