"""EAEP1 ch. 2 — Schémas du buck, du boost et du buck-boost (orientations du support).
D'après le support [cours, p. 20, 25, 36], redessinés avec schemdraw."""
import matplotlib
matplotlib.use("Agg")
import schemdraw
import schemdraw.elements as elm
schemdraw.config(fontsize=11, lw=1.3)

def boost(d, x0):
    d += elm.SourceV().at((x0, -3)).up().label("$U_e$", loc="left")
    d += elm.Inductor().right().label("$L$")
    d.push()
    d += elm.Switch().down().label("$T_r$", loc="bottom")
    d.pop()
    d += elm.Diode().right().label("$D$")
    d.push()
    d += elm.Capacitor().down().label("$C$")
    d.pop()
    d += elm.Line().right(1.2)
    d += elm.Resistor().down().label("$R$\n$U_s$", loc="bottom")
    d += elm.Line().left(7.2)
    d += elm.Label().at((x0 + 3.6, -3.8)).label("Boost : $M = 1/(1-\\alpha)$")

def buckboost(d, x0):
    d += elm.SourceV().at((x0, -3)).up().label("$U_e$", loc="left")
    d += elm.Switch().right().label("$T_r$")
    d.push()
    d += elm.Inductor().down().label("$L$", loc="bottom")
    d.pop()
    d += elm.Diode().right().reverse().label("$D$")
    d.push()
    d += elm.Capacitor().down().label("$C_s$")
    d.pop()
    d += elm.Line().right(1.2)
    d += elm.Resistor().down().label("$R_s$\n$u_s \\downarrow$", loc="bottom")
    d += elm.Line().left(7.2)
    d += elm.Label().at((x0 + 3.6, -3.8)).label("Buck-boost : $M = \\alpha/(1-\\alpha)$")

with schemdraw.Drawing(file="02-schemas-hacheurs.svg", show=False) as d:
    d.config(unit=3)
    d += elm.SourceV().at((0, -3)).up().label("$U_e$", loc="left")
    d += elm.Switch().right().label("$T_r$")
    d.push()
    d += elm.Diode().down().reverse().label("$D$", loc="bottom")
    d.pop()
    d += elm.Inductor().right().label("$L$")
    d.push()
    d += elm.Capacitor().down().label("$C$")
    d.pop()
    d += elm.Line().right(1.2)
    d += elm.Resistor().down().label("$R$  $U_s$", loc="bottom")
    d += elm.Line().left(7.2)
    d += elm.Label().at((3.6, -3.9)).label("Buck : $M = \\alpha$")
    boost(d, 10)
    buckboost(d, 20)
