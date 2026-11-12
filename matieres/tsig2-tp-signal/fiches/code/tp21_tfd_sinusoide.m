%% TP 2.1.1 — TFD d'une sinusoïde
clear; close all;
N = 2048; f0 = 300; fe = 3000;
n = 0:N-1;
x = cos(2*pi*f0/fe*n);
duree = N/fe                         % 0,683 s

% Q2 : affichage temporel (N = 2048 : on ne voit qu'un "pavé" ; N = 128 : sinusoïde visible)
figure; subplot(2,1,1); plot(n/fe, x); xlabel('t (s)'); title('N = 2048');
subplot(2,1,2); plot(n(1:128)/fe, x(1:128), '.-'); xlabel('t (s)'); title('N = 128 (10 points par période)');

% Q4 : f = k*fe/M  (k = 0..M-1), fréquence réduite fr = f/fe = k/M
% Q5 : TFD sur M = 512 puis M = 8192 points
for M = [512 8192]
    figure; tfd_centree(x, fe, M);
end
% M = 512 < N : fft TRONQUE le signal aux 512 premiers échantillons !
% fft : TFD sur [0, fe[ (indice k+1) ; fftshift : permute les deux moitiés -> [-fe/2, fe/2[
% Q7 : au lieu de 2 Dirac en ±300 Hz, deux sinus cardinaux (fenêtre rectangulaire de N points),
%      largeur du lobe principal 2*fe/N ; M >> N ne fait qu'interpoler (pas plus de résolution).
