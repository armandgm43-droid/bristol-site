function x = create_note(d, note, fe)
% CREATE_NOTE  Sinusoïde de durée d (s) pour la note n° note, à fe (Hz).
%   f0 = 440 * 2^((note-69)/12) ; note = -1 : silence (signal nul).
%   Renvoie un VECTEUR LIGNE (create_melody concatène avec [x create_note(...)]).
n = 0 : round(d*fe) - 1;
if note == -1
    x = zeros(1, length(n));
else
    f0 = 440 * 2^((note - 69)/12);
    x = cos(2*pi*f0/fe*n);
end
end
