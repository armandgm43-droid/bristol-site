"""EANA1, partiel 2022-2023, exercices I et II : schémas de réponse (repos, variations, instantané).
Figures reconstruites par Claude d'après l'énoncé ; éléments modifiés par rapport au circuit de l'énoncé en gris (#7E889B).
Régénère les quatre .svg voisins : 2022-2023-partiel-ex1-repos.svg, -ex1-variations.svg,
-ex2-repos.svg, -ex2-instantane.svg."""
import os
import schemdraw
import schemdraw.elements as elm

schemdraw.config(fontsize=13, font="DejaVu Sans", lw=1.2)
GRIS = "#7E889B"
ICI = os.path.dirname(os.path.abspath(__file__))


def sortie(d, nom):
    d.save(os.path.join(ICI, nom), transparent=False)


# ---- Exercice I, a : schéma au repos (t < 0) ----
with schemdraw.Drawing(show=False) as d:
    d.config(unit=2.6)
    vin = elm.SourceV().up().label("$V_{in} = E$", loc="bottom", ofst=0.3)
    elm.Ground().at(vin.start)
    elm.Line().right(0.6).at(vin.end)
    elm.Resistor().right().label("$R$")
    A = elm.Dot().label("A", loc="right", ofst=0.15)
    elm.Resistor().up().at(A.center).label("$R$")
    elm.Vdd().label("$E$")
    elm.Line().down().at(A.center).color(GRIS).label("$L$ : fil", loc="bottom", ofst=0.15)
    elm.Ground()
    elm.Line().right(0.8).at(A.center).color(GRIS)
    elm.Gap().right(1.8).label("$C$ ouvert", loc="bottom", ofst=0.1, color=GRIS)
    elm.Line().right(0.8).color(GRIS)
    B = elm.Dot().label("B", loc="right", ofst=0.15)
    elm.Resistor().up().at(B.center).label("$R$")
    elm.Vdd().label("$E$")
    elm.Resistor().down().at(B.center).label("$R$")
    elm.Ground()
    sortie(d, "2022-2023-partiel-ex1-repos.svg")

# ---- Exercice I, d : schéma aux variations à 0+ ----
with schemdraw.Drawing(show=False) as d:
    d.config(unit=2.6)
    vin = elm.SourceV().up().label("$\\delta V_{in} = 1$ V", loc="bottom", ofst=0.3)
    elm.Ground().at(vin.start)
    elm.Line().right(0.6).at(vin.end)
    elm.Resistor().right().label("$R$")
    A = elm.Dot().label("A = B", loc="top", ofst=0.2, color=GRIS)
    elm.Resistor().down().at(A.center).label("$R$", loc="bottom", color=GRIS)
    elm.Ground()
    elm.Line().right(2.2).at(A.center)
    n2 = elm.Dot()
    elm.Resistor().down().label("$R$", loc="bottom", color=GRIS)
    elm.Ground()
    elm.Line().right(2.2).at(n2.center)
    elm.Resistor().down().label("$R$", loc="bottom")
    elm.Ground()
    sortie(d, "2022-2023-partiel-ex1-variations.svg")

# ---- Exercice II, a : schéma au repos (t < 0) ----
with schemdraw.Drawing(show=False) as d:
    d.config(unit=2.6)
    g = elm.Ground()
    elm.Line().up(1.6).at(g.start)
    elm.Line().right(1.0).color(GRIS).label("K fermé", color=GRIS)
    elm.Resistor().right().label("$R_g$")
    A = elm.Dot().label("A", loc="bottom", ofst=0.15)
    elm.Resistor().up().at(A.center).label("$R_1$")
    elm.Vdd().label("$E/2$")
    elm.Line().right(0.8).at(A.center).color(GRIS)
    elm.Gap().right(1.8).label("$C$ ouvert", loc="bottom", ofst=0.1, color=GRIS)
    elm.Line().right(0.8).color(GRIS)
    B = elm.Dot().label("B", loc="right", ofst=0.15)
    elm.Resistor().up().at(B.center).label("$R_2$")
    elm.Vdd().label("$E$")
    elm.Resistor().down().at(B.center).label("$R_3$")
    elm.Ground()
    sortie(d, "2022-2023-partiel-ex2-repos.svg")

# ---- Exercice II, d : schéma instantané à 0+ ----
with schemdraw.Drawing(show=False) as d:
    d.config(unit=2.6)
    g = elm.Ground()
    elm.Line().up(1.6).at(g.start)
    elm.Switch().right().label("K ouvert", color=GRIS)
    elm.Resistor().right().color(GRIS).label("$R_g$ : $i = 0$", color=GRIS)
    A = elm.Dot().label("A", loc="bottom", ofst=0.15)
    elm.Resistor().up().at(A.center).label("$R_1$")
    elm.Vdd().label("$E/2$")
    elm.Line().right(0.8).at(A.center)
    elm.SourceV().right().color(GRIS).label("$V_B - V_A = 5$ V", loc="bottom", ofst=0.35)
    elm.Line().right(0.8)
    B = elm.Dot().label("B", loc="right", ofst=0.15)
    elm.Resistor().up().at(B.center).label("$R_2$")
    elm.Vdd().label("$E$")
    elm.Resistor().down().at(B.center).label("$R_3$")
    elm.Ground()
    sortie(d, "2022-2023-partiel-ex2-instantane.svg")
