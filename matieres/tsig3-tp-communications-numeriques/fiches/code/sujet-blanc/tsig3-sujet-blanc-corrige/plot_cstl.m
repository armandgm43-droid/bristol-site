function plot_cstl(constellation)
% PLOT_CSTL  Trace la constellation et l'etiquette binaire de chaque symbole (corrige).
M  = length(constellation);
nb = log2(M);
plot(real(constellation), imag(constellation), 'ro', 'MarkerFaceColor', 'r');
hold on
for k = 0:M-1
    s = constellation(k+1);
    text(1.15*real(s), 1.15*imag(s), dec2bin(k, nb), 'HorizontalAlignment', 'center');
end
hold off
grid on; axis equal; axis([-1.4 1.4 -1.4 1.4]);
xlabel('Re'); ylabel('Im');
end
