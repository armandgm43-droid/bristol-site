%% TP 3.3 — Signal de parole bruité, débruitage par réjecteur
clear; close all;
[s, fe] = audioread('parole.wav');   % fe = 16000 Hz, s colonne
s = s(:).';                           % on travaille en ligne
n = 0:length(s)-1;
fb = 0.2*fe;                          % 3200 Hz
b = cos(2*pi*fb/fe*n);                % bruit d'amplitude G = 1
G = gain_pour_rsb(s, b, 15);          % RSB visé : 15 dB
e = G*b;  x = s + e;
fprintf('G = %.4f, RSB obtenu = %.2f dB\n', G, rsb_db(s, e));
% soundsc(x, fe);
figure; spectrogram(x, 512, 256, 512, fe, 'yaxis'); title('Parole bruitée');

% Réjecteur H1(z) = 1 - 2 r cos(2 pi f0/fe) z^-1 + r^2 z^-2   (RIF, 2 zéros r e^{±j2pi f0/fe})
f0 = fb;
figure; hold on
for r = [0.9 0.95 1]
    h1 = [1, -2*r*cos(2*pi*f0/fe), r^2];
    [H, f] = freqz(h1, 1, 2048, fe);
    plot(f, 20*log10(abs(H)));
end
hold off; grid on; legend('r = 0.9', 'r = 0.95', 'r = 1'); xlabel('f (Hz)'); ylabel('dB');
h1 = [1, -2*cos(2*pi*f0/fe), 1];      % r = 1 : zéros SUR le cercle -> réjection totale à f0
y = filter(h1, 1, x);
figure; spectrogram(y, 512, 256, 512, fe, 'yaxis'); title('Après H1 (r = 1)');
% Le bruit disparaît, mais H1 n'est pas plat : |H1(0)| = 2 - 2cos(2pi*0.2) = 1,38 ;
% il déforme la parole (atténue autour de f0, amplifie loin de f0). -> bonus 4.1 : pôles près des zéros.
fprintf('|H1(0)| = %.3f ; |H1(fe/2)| = %.3f\n', abs(polyval(h1, 1)), abs(polyval(h1, -1)));
% RSB après filtrage (par rapport à la parole filtrée de la même façon) :
fprintf('résidu de bruit après filtrage : RSB = %.1f dB\n', rsb_db(filter(h1,1,s), filter(h1,1,e)));
