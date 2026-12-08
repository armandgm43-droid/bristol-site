"""AUTO2, TP 4 : enceinte thermique à retard, banc 1 (modèle du poly).
Gauche : argument de G(jw) avec et sans le retard r = 1,1 s (pulsations 0,3/r, 0,6/r et 2/r repérées).
Droite : réponses indicielles simulées de la boucle fermée avec les régulateurs PIDF K1 (wu = 0,6/r)
et K2 (wu = 0,3/r), Mphi = 50°, wi = wu/5, wf = 5wu (formules du script fourni), sans saturation.
Régénérer : python tp04-retard-pidf.py  ->  tp04-retard-pidf.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "svg.fonttype": "none"})

G0, r, wz, wp1, wp2, wp3 = 0.96, 1.1, 0.0142, 0.00462, 0.0677, 3.66


def phase_rat(w):
    return np.arctan(w / wz) - np.arctan(w / wp1) - np.arctan(w / wp2) - np.arctan(w / wp3)


def mod(w):
    return G0 * np.sqrt(1 + (w / wz) ** 2) / np.sqrt((1 + (w / wp1) ** 2) * (1 + (w / wp2) ** 2) * (1 + (w / wp3) ** 2))


def expm(M):
    n = max(0, int(np.ceil(np.log2(max(np.linalg.norm(M, 1), 1e-16)))) + 1)
    A = M / 2 ** n
    E, T = np.eye(len(M)), np.eye(len(M))
    for k in range(1, 20):
        T = T @ A / k
        E = E + T
    for _ in range(n):
        E = E @ E
    return E


def pm(*ps):
    out = np.array([1.0])
    for q in ps:
        out = np.polymul(out, q)
    return out


def pidf(c):
    wu = c / r
    mG = mod(wu); pG = np.degrees(-wu * r + phase_rat(wu))
    wi, wf = wu / 5, 5 * wu
    a = np.tan(np.radians((50 - pG) - np.degrees(np.arctan(wu / wi)) + np.degrees(np.arctan(wu / wf))) / 2) ** 2
    K0 = 1 / mG * wu / np.sqrt(wu ** 2 + wi ** 2) / np.sqrt(a) * np.sqrt((wu / wf) ** 2 + 1)
    return K0, wi, wu / np.sqrt(a), wu * np.sqrt(a), wf, a


def closed_loop_step(c, tend, dt=0.004):
    K0, wi, w1, w2, wf, a = pidf(c)
    num = pm([K0 * G0], [1 / wi, 1], [1 / w1, 1], [1 / wz, 1])
    den = pm([1 / wi, 0], [1 / w2, 1], [1 / wf, 1], [1 / wp1, 1], [1 / wp2, 1], [1 / wp3, 1])
    num, den = num / den[0], den / den[0]
    n = len(den) - 1
    num = np.concatenate([np.zeros(n + 1 - len(num)), num])
    D = num[0]; C = (num[1:] - D * den[1:]).reshape(1, n)
    A = np.zeros((n, n)); A[0, :] = -den[1:]; A[1:, :-1] = np.eye(n - 1)
    B = np.zeros((n, 1)); B[0, 0] = 1.0
    Maug = np.zeros((n + 1, n + 1)); Maug[:n, :n] = A * dt; Maug[:n, n:] = B * dt
    E = expm(Maug); Ad, Bd = E[:n, :n], E[:n, n:]
    N, nd = int(tend / dt), int(round(r / dt))
    x = np.zeros((n, 1)); v = np.zeros(N); y = np.zeros(N)
    for k in range(N):
        y[k] = v[k - nd] if k >= nd else 0.0     # y(t) = v(t - r)
        e = 1.0 - y[k]
        v[k] = (C @ x).item() + D * e
        x = Ad @ x + Bd * e
    return np.arange(N) * dt, y


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.6))
w = np.logspace(-3, np.log10(3), 800)
ax1.semilogx(w, np.degrees(phase_rat(w)), color="#7E889B", ls="--", lw=1.4, label="sans le retard")
ax1.semilogx(w, np.degrees(phase_rat(w) - w * r), color="#2F54C8", lw=1.8, label="avec le retard $e^{-rp}$")
for c in (0.3, 0.6, 2):
    wc = c / r
    ax1.plot(wc, np.degrees(phase_rat(wc) - wc * r), "o", mfc="white", mec="#C2410C", mew=1.5)
    ax1.annotate(f"{c:g}/r", (wc, np.degrees(phase_rat(wc) - wc * r)), textcoords="offset points",
                 xytext=(-30, -4), fontsize=8)
ax1.set_xlabel("Pulsation $\\omega$ (rad/s)")
ax1.set_ylabel("Arg $G(j\\omega)$ (°)")
ax1.set_ylim(-270, 0); ax1.set_yticks(range(-270, 1, 45))
ax1.grid(True, which="both", color="#E4E4E7", lw=0.6)
ax1.legend(fontsize=8, frameon=False, loc="lower left")

for c, lab, colr in ((0.6, "$K_1$ : $\\omega_u = 0{,}6/r$", "#C2410C"), (0.3, "$K_2$ : $\\omega_u = 0{,}3/r$", "#2F54C8")):
    t, y = closed_loop_step(c, 60)
    ax2.plot(t, y, color=colr, lw=1.6, label=lab)
ax2.axhline(1, color="#A1A1AA", lw=0.8)
ax2.set_xlabel("Temps (s)")
ax2.set_ylabel("Sortie $y$ (échelon de consigne unité)")
ax2.set_xlim(0, 60); ax2.set_ylim(0, 1.4)
ax2.grid(True, color="#E4E4E7", lw=0.6)
ax2.legend(fontsize=8, frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig("tp04-retard-pidf.svg")
for c in (0.6, 0.3):
    print(c, ["%.4f" % v for v in pidf(c)])
