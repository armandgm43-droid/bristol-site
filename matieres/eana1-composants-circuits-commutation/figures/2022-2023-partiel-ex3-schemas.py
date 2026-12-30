"""EANA1, partiel 2022-2023, exercice III (pompe de charge) : schémas instantanés et équivalents à 0+, T1- et T1+.
Reconstruits par Claude d'après l'énoncé et le corrigé de Bristol. Condensateurs remplacés par des sources de tension,
diode passante = source V_D + R_D, diode bloquée = circuit ouvert (en gris). Régénère les trois .svg voisins."""
import os
import schemdraw
import schemdraw.elements as elm

schemdraw.config(fontsize=12, font="DejaVu Sans", lw=1.2)
GRIS = "#7E889B"
ICI = os.path.dirname(os.path.abspath(__file__))


def schema(nom, ve, vc1, d1_passante, d2_etat, vc2):
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4)
        if ve == 0:
            g = elm.Ground()
            gen = elm.Line().up(2.4).at(g.start).color(GRIS).label("$V_e = 0$ : fil", loc="bottom", color=GRIS)
        else:
            gen = elm.SourceV().up().label(f"$V_e = {ve}$ V", loc="bottom", ofst=0.3)
            elm.Ground().at(gen.start)
        elm.Line().right(0.5).at(gen.end)
        elm.SourceV().right().reverse().color(GRIS).label(f"$C_1$ : {vc1} V", loc="top", ofst=0.3, color=GRIS)
        elm.Line().right(0.5)
        A = elm.Dot().label("A", loc="top", ofst=0.15)
        if d1_passante:
            elm.SourceV().down().reverse().at(A.center).color(GRIS).label("$D_1$ : $V_D$", loc="bottom", color=GRIS)
            elm.Resistor().down(1.6).color(GRIS).label("$R_D$", loc="bottom", color=GRIS)
            elm.Ground()
        else:
            elm.Line().down(0.6).at(A.center).color(GRIS)
            elm.Gap().down(1.2).label("$D_1$ bloquée", loc="bottom", color=GRIS)
        if d2_etat == "bloquee":
            elm.Line().right(0.4).at(A.center).color(GRIS)
            elm.Gap().right(2.0).label("$D_2$ bloquée", loc="bottom", ofst=0.1, color=GRIS)
            elm.Line().right(0.4).color(GRIS)
        else:
            elm.Resistor().right(2.0).at(A.center).color(GRIS).label("$R_D$", color=GRIS)
            lab = "$D_2$ : $V_D$" + (" ($i = 0$)" if d2_etat == "limite" else "")
            elm.SourceV().right().color(GRIS).label(lab, loc="top", ofst=0.3, color=GRIS)
        S = elm.Dot().label("S", loc="top", ofst=0.15)
        elm.SourceV().down().reverse().at(S.center).color(GRIS).label(f"$C_2$ : {vc2} V", loc="bottom", color=GRIS)
        elm.Ground()
        d.save(os.path.join(ICI, nom), transparent=False)


schema("2022-2023-partiel-ex3-0plus.svg", 0, "4,4", False, "passante", "0")
schema("2022-2023-partiel-ex3-T1moins.svg", 0, "2,12", False, "limite", "−1,52")
schema("2022-2023-partiel-ex3-T1plus.svg", 5, "2,12", True, "bloquee", "−1,52")
