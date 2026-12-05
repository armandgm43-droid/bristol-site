"""AUTO2, TP 2 : réponses indicielles simulées de la boucle fermée (banc 2, modèle linéaire
sans frottement sec ni saturation) pour les régulateurs P, PI, PD, PF et PIDF du TP.
Banc 2 : G(p) = 6,5 / ((0,75p + 1)(0,16p + 1)(0,001p + 1)), omega_u = 10 rad/s, Mphi = 50° (PD, PIDF).
Régénérer : python tp02-reponses-indicielles.py  ->  tp02-reponses-indicielles.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})


def expm(M):
    """Exponentielle de matrice (mise à l'échelle et élévation au carré, série de Taylor)."""
    n = max(0, int(np.ceil(np.log2(max(np.linalg.norm(M, 1), 1e-16)))) + 1)
    A = M / 2 ** n
    E, T = np.eye(len(M)), np.eye(len(M))
    for k in range(1, 20):
        T = T @ A / k
        E = E + T
    for _ in range(n):
        E = E @ E
    return E


def step(num, den, t):
    """Réponse indicielle de num/den (polynômes en p, degrés décroissants), pas constant."""
    num, den = np.atleast_1d(num).astype(float), np.atleast_1d(den).astype(float)
    num, den = num / den[0], den / den[0]
    n = len(den) - 1
    num = np.concatenate([np.zeros(n + 1 - len(num)), num])
    D = num[0]
    C = (num[1:] - D * den[1:]).reshape(1, n)
    A = np.zeros((n, n)); A[0, :] = -den[1:]; A[1:, :-1] = np.eye(n - 1)
    B = np.zeros((n, 1)); B[0, 0] = 1.0
    dt = t[1] - t[0]
    Maug = np.zeros((n + 1, n + 1)); Maug[:n, :n] = A * dt; Maug[:n, n:] = B * dt
    E = expm(Maug); Ad, Bd = E[:n, :n], E[:n, n:]
    x, y = np.zeros((n, 1)), np.zeros(len(t))
    for i in range(len(t)):
        y[i] = (C @ x).item() + D
        x = Ad @ x + Bd
    return y


def pm(*ps):
    out = np.array([1.0])
    for q in ps:
        out = np.polymul(out, q)
    return out


wu = 10.0
dG = pm([0.75, 1], [0.16, 1], [0.001, 1]); nG = [6.5]
Gwu = 6.5 / ((1 + 7.5j) * (1 + 1.6j) * (1 + 0.01j))
mG, pG = abs(Gwu), np.degrees(np.angle(Gwu))
K0 = 1 / mG
Mp = 180 + pG


def a_of(phi):
    s = np.sin(np.radians(phi)); return (1 + s) / (1 - s)


aD = a_of(50 - Mp); K0d = 1 / (np.sqrt(aD) * mG)
phim = -130 - (pG - 2 * np.degrees(np.arctan(0.2)))
aP = a_of(phim); K0p = 1 / (np.sqrt(aP) * mG)        # |C_I||C_F| = 1 pour wi = wu/5, wf = 5wu
wi5, wf5 = wu / 5, 5 * wu
regs = {
    "P": ([K0], [1]),
    "PI, $\\omega_i = \\omega_u/100$": (pm([K0], [100 / wu, 1]), [100 / wu, 0]),
    "PI, $\\omega_i = \\omega_u/10$": (pm([K0], [10 / wu, 1]), [10 / wu, 0]),
    "PD ($M_\\varphi = 50°$)": (pm([K0d], [np.sqrt(aD) / wu, 1]), [1 / (wu * np.sqrt(aD)), 1]),
    "PF, $\\omega_f = 10\\,\\omega_u$": ([K0], [1 / (10 * wu), 1]),
    "PIDF ($M_\\varphi = 50°$)": (pm([K0p], [1 / wi5, 1], [np.sqrt(aP) / wu, 1]),
                                  pm([1 / wi5, 0], [1 / (wu * np.sqrt(aP)), 1], [1 / wf5, 1])),
}
t = np.linspace(0, 3, 6001)
col = {"P": "#18181B", "PI, $\\omega_i = \\omega_u/100$": "#2F54C8", "PI, $\\omega_i = \\omega_u/10$": "#8EA8F5",
       "PD ($M_\\varphi = 50°$)": "#C2410C", "PF, $\\omega_f = 10\\,\\omega_u$": "#7E889B",
       "PIDF ($M_\\varphi = 50°$)": "#15803D"}
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.6), sharey=True)
groups = [["P", "PI, $\\omega_i = \\omega_u/100$", "PI, $\\omega_i = \\omega_u/10$"],
          ["P", "PD ($M_\\varphi = 50°$)", "PF, $\\omega_f = 10\\,\\omega_u$", "PIDF ($M_\\varphi = 50°$)"]]
for ax, g in zip(axs, groups):
    for name in g:
        nK, dK = regs[name]
        nL, dL = np.polymul(nK, nG), np.polymul(dK, dG)
        y = step(nL, np.polyadd(dL, nL), t)
        ax.plot(t, y, color=col[name], lw=1.6 if name != "P" else 1.2,
                ls="--" if name == "P" else "-", label=name)
    ax.axhline(1, color="#A1A1AA", lw=0.8)
    ax.set_xlabel("Temps (s)")
    ax.grid(True, color="#E4E4E7", lw=0.6)
    ax.legend(fontsize=8, frameon=False, loc="lower right")
    ax.set_xlim(0, 3); ax.set_ylim(0, 1.5)
axs[0].set_ylabel("Sortie $y$ pour un échelon de consigne unité")
fig.tight_layout()
fig.savefig("tp02-reponses-indicielles.svg")
print(f"K0={K0:.3f} Mphi={Mp:.2f} a_D={aD:.3f} K0'={K0d:.3f} a_PIDF={aP:.3f} K0''={K0p:.3f}")
