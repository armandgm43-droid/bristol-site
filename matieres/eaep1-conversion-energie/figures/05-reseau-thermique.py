"""EAEP1 ch. 5 — Modèle thermique d'un composant sur dissipateur : source de puissance P,
résistances thermiques jonction-boîtier, boîtier-dissipateur, dissipateur-ambiance ; capacités thermiques
(régime transitoire) ajoutées en gris. D'après le support [cours, p. 101-102], redessiné avec schemdraw."""
import matplotlib
matplotlib.use("Agg")
import schemdraw
import schemdraw.elements as elm
schemdraw.config(fontsize=11, lw=1.3)
GRIS = "#7E889B"
with schemdraw.Drawing(file="05-reseau-thermique.svg", show=False) as d:
    d.config(unit=3)
    d += elm.SourceI().up().label("$P$", loc="left")
    d += elm.Line().right(1.5)
    d += elm.Dot().label("$T_j$", loc="top")
    d.push(); d += elm.Capacitor().down().color(GRIS).linestyle("--").label("$C_{th\\,j}$", loc="bottom"); d.pop()
    d += elm.Resistor().right().label("$R_{th\\,j-c}$")
    d += elm.Dot().label("$T_c$", loc="top")
    d.push(); d += elm.Capacitor().down().color(GRIS).linestyle("--").label("$C_{th\\,c}$", loc="bottom"); d.pop()
    d += elm.Resistor().right().label("$R_{th\\,c-s}$")
    d += elm.Dot().label("$T_s$", loc="top")
    d.push(); d += elm.Capacitor().down().color(GRIS).linestyle("--").label("$C_{th\\,s}$", loc="bottom"); d.pop()
    d += elm.Resistor().right().label("$R_{th\\,s-a}$")
    d += elm.SourceV().down().reverse().label("$T_a$", loc="bottom")
    d += elm.Line().left(10.5)
