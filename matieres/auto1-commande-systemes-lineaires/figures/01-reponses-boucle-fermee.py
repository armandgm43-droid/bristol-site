"""AUTO1 ch. 1 — Réponses d'une boucle fermée à un échelon de consigne (t = 0), puis à un échelon
de perturbation de commande pu (t = 0,4 s) et de sortie ps (t = 0,8 s), comme dans la simulation
du support [cours-v03, p. 6-8]. Procédé du support p. 3 : G(p) = 1/(1 + p/16,89 + p²/(16,89·50)).
Régulateurs : C(p) = 1 (comme p. 7) et un PI choisi par Claude (wu = 40 rad/s, M_phi = 45°, méthode
de synthèse du ch. 3), qui remplace le régulateur non précisé de la p. 8. Échelle de temps choisie
par Claude. Régénérer : python 01-reponses-boucle-fermee.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"

def lsim(num, den, u, t):
    """Simulation d'une fonction de transfert propre num/den (polynômes, puissances décroissantes), RK4."""
    num = np.atleast_1d(np.array(num, float)); den = np.atleast_1d(np.array(den, float))
    num = np.concatenate([np.zeros(len(den) - len(num)), num]) / den[0]; den = den / den[0]
    n = len(den) - 1; d = num[0]; b = num[1:] - d * den[1:]
    if n == 0:
        return d * u
    A = np.zeros((n, n)); A[0, :] = -den[1:]; A[1:, :-1] += np.eye(n - 1)
    B = np.zeros(n); B[0] = 1.0
    x = np.zeros(n); y = np.zeros_like(u); h = t[1] - t[0]
    for k in range(len(t)):
        y[k] = b @ x + d * u[k]
        if k + 1 < len(t):
            u0, u1 = u[k], u[k + 1]; um = 0.5 * (u0 + u1)
            f = lambda x, v: A @ x + B * v
            k1 = f(x, u0); k2 = f(x + h / 2 * k1, um); k3 = f(x + h / 2 * k2, um); k4 = f(x + h * k3, u1)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y

Gn, Gd = [844.5], [1.0, 50.0, 844.5]          # 1/(1 + p/16,89 + p²/844,5)
def boucle(Cn, Cd, t, e, pu, ps):
    P = np.polymul
    den = np.polyadd(P(Cd, Gd), P(Cn, Gn))      # 1 + beta, multiplié par Cd.Gd
    s = lsim(P(Cn, Gn), den, e, t) + lsim(P(Cd, Gn), den, pu, t) + lsim(P(Cd, Gd), den, ps, t)
    u = lsim(P(Cn, Gd), den, e, t) - lsim(P(Cn, Gn), den, pu, t) - lsim(P(Cn, Gd), den, ps, t)
    return s, u

# PI (ch. 3, 3e méthode) : wu = 40 rad/s, M_phi = 45°
wu = 40.0; G = lambda w: 844.5 / (844.5 - w**2 + 50j * w)
argC = -135 - np.degrees(np.angle(G(wu)))
wi = wu / np.tan(np.radians(90 + argC))
C0 = 1 / (np.sqrt(1 + (wu / wi) ** 2) / (wu / wi) * abs(G(wu)))
print(f"PI : wi = {wi:.2f} rad/s, C0 = {C0:.3f}")

t = np.linspace(0, 1.2, 24001)
e = np.ones_like(t); pu = (t >= 0.4).astype(float); ps = (t >= 0.8).astype(float)
s1, u1 = boucle([1.0], [1.0], t, e, pu, ps)
s2, u2 = boucle([C0 / wi, C0], [1 / wi, 0.0], t, e, pu, ps)
print(f"C=1 : s(0,39) = {s1[7800]:.3f} ; s(0,79) = {s1[15800]:.3f} ; s(1,19) = {s1[-200]:.3f}")
print(f"PI : max s avant 0,4 s = {s2[:8000].max():.3f} ; s(0,39) = {s2[7800]:.3f} ; s(1,19) = {s2[-200]:.4f} ; u(0+) = {u2[1]:.3f}")

fig, ax = plt.subplots(2, 2, figsize=(9.4, 5.2), sharex=True)
for j, (s, u, titre) in enumerate([(s1, u1, "$C(p) = 1$"), (s2, u2, "PI ($\\omega_u = 40$ rad/s, $M_\\varphi = 45°$)")]):
    ax[0, j].plot(t, s, color=BLEU, lw=1.4); ax[0, j].plot(t, e, color=GRIS, ls="--", lw=1.0)
    ax[1, j].plot(t, u, color=ROUGE, lw=1.4)
    ax[0, j].set_title(titre, fontsize=10)
    for a in ax[:, j]:
        for x in (0.4, 0.8):
            a.axvline(x, color=GRIS, lw=0.6, ls=":")
        a.spines[["top", "right"]].set_visible(False)
    ax[1, j].set_xlabel("$t$ (s)")
ax[0, 0].set_ylabel("sortie $s(t)$"); ax[1, 0].set_ylabel("commande $u(t)$")
ax[0, 0].text(0.41, 0.25, "échelon $p_u$", fontsize=8, color="#444"); ax[0, 0].text(0.81, 0.25, "échelon $p_s$", fontsize=8, color="#444")
ax[0, 1].annotate("1er dépassement", (0.06, s2[:8000].max()), (0.12, 1.45), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
ax[0, 1].annotate("perturbation rejetée", (0.95, 1.0), (0.86, 1.55), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
ax[0, 0].annotate("erreur statique", (0.3, 0.5), (0.12, 0.9), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
ax[1, 1].annotate("pic de commande $u(0^+)$", (0.0, u2[1]), (0.12, u2[1] * 0.85), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
fig.tight_layout(); fig.savefig("01-reponses-boucle-fermee.svg")
