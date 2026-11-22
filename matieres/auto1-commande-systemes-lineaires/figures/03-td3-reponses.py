"""AUTO1 ch. 3 — TD 3, exercice 3 : réponses indicielles de la boucle (échelon de consigne de 1 V)
avec le PI de la 1re partie (C(p) = 2,33 (1 + p/0,52)/(p/0,52), tr visé 0,4 s) et le PID de la
2e partie (C2(p) = 4,01 (1 + p/3)/(p/3) . (1 + p/8,43)/(1 + p/26,7), tr visé 0,2 s), pour
G(p) = 4 / (p (1 + p/10)(1 + 0,01 p)). Régulateurs de la correction du TD [td3, p. 3-4] ;
simulation de Claude (complément), sans saturation. Régénérer : python 03-td3-reponses.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})
BLEU, ROUGE, GRIS = "#2B4C9B", "#B23A3A", "#7E889B"

def lsim(num, den, u, t):
    num = np.atleast_1d(np.array(num, float)); den = np.atleast_1d(np.array(den, float))
    num = np.concatenate([np.zeros(len(den) - len(num)), num]) / den[0]; den = den / den[0]
    n = len(den) - 1; d = num[0]; b = num[1:] - d * den[1:]
    A = np.zeros((n, n)); A[0, :] = -den[1:]; A[1:, :-1] += np.eye(n - 1)
    B = np.zeros(n); B[0] = 1.0
    x = np.zeros(n); y = np.zeros_like(u); h = t[1] - t[0]
    for k in range(len(t)):
        y[k] = b @ x + d * u[k]
        if k + 1 < len(t):
            f = lambda x, v: A @ x + B * v
            k1 = f(x, u[k]); k2 = f(x + h / 2 * k1, u[k]); k3 = f(x + h / 2 * k2, u[k]); k4 = f(x + h * k3, u[k])
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y

P = np.polymul
Gn, Gd = [4.0], P(P([1.0, 0.0], [0.1, 1.0]), [0.01, 1.0])
C1n, C1d = P([2.33], [1 / 0.52, 1.0]), [1 / 0.52, 0.0]
C2n, C2d = P(P([4.01], [1 / 3, 1.0]), [1 / 8.43, 1.0]), P([1 / 3, 0.0], [1 / 26.7, 1.0])
t = np.linspace(0, 1.5, 30001); e = np.ones_like(t)
res = []
for Cn, Cd in ((C1n, C1d), (C2n, C2d)):
    den = np.polyadd(P(Cd, Gd), P(Cn, Gn))
    s = lsim(P(Cn, Gn), den, e, t); u = lsim(P(Cn, Gd), den, e, t)
    D1 = 100 * (s.max() - 1); out = np.where(abs(s - 1) > 0.05)[0]; tr = t[out[-1] + 1] if len(out) else 0
    print(f"D1 = {D1:.1f} %, tr(5 %) = {tr:.3f} s, u(0+) = {u[0]:.2f} V, max u = {u.max():.2f} V, s(1,5) = {s[-1]:.4f}")
    res.append((s, u, D1, tr))
fig, ax = plt.subplots(2, 2, figsize=(9.2, 5.0), sharex=True)
for j, (s, u, D1, tr) in enumerate(res):
    ax[0, j].plot(t, s, color=BLEU, lw=1.5); ax[0, j].axhline(1, color=GRIS, ls="--", lw=0.9)
    ax[0, j].axhspan(0.95, 1.05, color=GRIS, alpha=0.12); ax[0, j].axvline(tr, color=GRIS, ls=":", lw=1)
    ax[0, j].text(tr + 0.02, 0.3, f"$t_r$ ≈ {tr:.2f} s\n$D_1$ ≈ {D1:.0f} %", fontsize=8.5)
    ax[1, j].plot(t, u, color=ROUGE, lw=1.5); ax[1, j].axhline(10, color="black", ls=":", lw=0.8)
    ax[1, j].set_xlabel("$t$ (s)")
    for a in ax[:, j]:
        a.spines[["top", "right"]].set_visible(False); a.grid(True, lw=0.3, alpha=0.4)
ax[0, 0].set_title("1re partie : PI ($t_r$ visé 0,4 s)", fontsize=10); ax[0, 1].set_title("2e partie : PID ($t_r$ visé 0,2 s)", fontsize=10)
ax[0, 0].set_ylabel("$v_s(t)$ (V)"); ax[1, 0].set_ylabel("$u(t)$ (V)")
ax[1, 1].text(0.6, 10.4, "limite ±10 V", fontsize=8)
fig.tight_layout(); fig.savefig("03-td3-reponses.svg")
