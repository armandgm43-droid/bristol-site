function verifier_fonctions()
% VERIFIER_FONCTIONS  Lance les tests des enonces sur tes fonctions et affiche OK / ECHEC.
% A lancer depuis le dossier qui contient tes fichiers .m (tape : verifier_fonctions).
clc
tests = {
 'cstl_psk naturel',  @() max(abs(cstl_psk(4) - [1 1j -1 -1j])) < 1e-12
 'cstl_psk Gray M=4', @() max(abs(cstl_psk(4, true) - [1 1j -1j -1])) < 1e-12
 'cstl_psk Gray M=8', @() verif_gray(cstl_psk(8, true))
 'mod_psk',           @() isequal(round(angle(mod_psk([0 1 1 1 1 0], cstl_psk(8))) / (pi/4)), [3 -2])
 'demod_psk',         @() isequal(demod_psk([0.9+0.1j, -0.1+1.2j, -0.8-0.7j], cstl_psk(8)), [0 0 0 0 1 0 1 0 1])
 'mod/demod M=2..16', @() verif_aller_retour()
 'shaping',           @() isequal(shaping([1 -1 1], 4, ones(1,4)), [1 1 1 1 -1 -1 -1 -1 1 1 1 1 0 0 0])
 'recepteur_optimal', @() isequal(recepteur_optimal(shaping([1 -1 1], 4, ones(1,4)), 4, ones(1,4), 3), [4 -4 4])
 'canal_awgn',        @() verif_awgn()
 'sigma2_ebn0',       @() max(abs(sigma2_ebn0([0 10], 1, 1, 2) - [0.5 0.05])) < 1e-12
 'compute_TEB',       @() verif_teb()
};
nok = 0;
for i = 1:size(tests, 1)
    try
        ok = tests{i, 2}();
        if ok, msg = 'OK'; nok = nok + 1; else, msg = 'ECHEC (resultat faux)'; end
    catch err
        msg = ['ERREUR : ' err.message];
    end
    fprintf('%-20s %s\n', tests{i, 1}, msg);
end
fprintf('\n%d / %d tests reussis\n', nok, size(tests, 1));
end

function ok = verif_gray(c)
% symboles voisins (ordre des phases) : etiquettes a 1 bit d'ecart
M = length(c); [~, ordre] = sort(mod(angle(c), 2*pi)); k = ordre - 1;
d = arrayfun(@(a, b) sum(dec2bin(bitxor(a, b)) == '1'), k, circshift(k, -1));
ok = all(d == 1) && max(abs(abs(c) - 1)) < 1e-12 && numel(unique(round(1e6*angle(c)))) == M;
end

function ok = verif_aller_retour()
ok = true;
for M = [2 4 8 16]
    for gr = [false true]
        u = randi([0 1], 1, 2400);
        c = cstl_psk(M, gr);
        ok = ok && isequal(demod_psk(mod_psk(u, c), c), u);
    end
end
end

function ok = verif_awgn()
v  = canal_awgn(zeros(1, 1e5), 0.02);
ok = isequal(size(v), [1 1e5]) && abs(var(v) - 0.02) < 1e-3 && abs(var(real(v)) - 0.01) < 5e-4 ...
     && abs(mean(v)) < 3e-3;
end

function ok = verif_teb()
[T, P] = compute_TEB(4, cstl_psk(4, true), ones(1, 10), 10, 5000, 100);
ok = abs(P - 0.0125) < 1e-3 && abs(T - P) / P < 0.4;
end
