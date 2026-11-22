"""NUMR1 ch. 2 — Frise chronologique d'Internet (dates du texte du support).
D'après le support [tcpip-1, p. 62-73], reconstruite sous forme de frise."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "svg.fonttype": "none"})
B = "#2B4C9B"
EV = [(1969, "ARPANET : première connexion\n(21 nov.), 4 machines (5 déc.)", 1),
      (1972, "ARPANET présenté au public ;\ncourrier électronique", -1),
      (1973, "mise au point de TCP/IP", 1.9),
      (1980, "adoption de TCP/IP", -1.9),
      (1983, "séparation MILNET / ARPANET", 1),
      (1986, "création de NSFNET\n(1985-86)", -1),
      (1990, "fusion NSFNET + ARPANET\n= Internet", 1.9),
      (1992, "World Wide Web (CERN) ;\nRENATER", -1.9),
      (1995, "le grand public français\ndécouvre Internet", 1),
      (2006, "939 millions d'internautes", -1)]
fig, a = plt.subplots(figsize=(9, 3.6)); a.set_xlim(1966, 2010); a.set_ylim(-2.8, 2.8); a.axis("off")
a.plot([1967, 2009], [0, 0], color="black", lw=1.5)
for an, t, y in EV:
    a.plot([an, an], [0, y * 0.75], color=B, lw=0.8)
    a.plot(an, 0, "o", color=B, ms=4)
    a.text(an, y * 0.78 + (0.05 if y > 0 else -0.05), f"{an}\n{t}" if y > 0 else f"{t}\n{an}",
           ha="center", va="bottom" if y > 0 else "top", fontsize=7.5)
fig.tight_layout(); fig.savefig("02-frise-internet.svg")
