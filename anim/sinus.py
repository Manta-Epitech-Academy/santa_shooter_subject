# Partie 2, carte « Sinusoïde » : math.sin, une valeur qui oscille entre -1 et 1.
# Une roue tourne, la hauteur de son point monte et descend : c'est math.sin. Cette hauteur
# se colle à l'ennemi qui avance, sa trajectoire dessine la vague. Deux curseurs,
# amplitude et vitesse ; puis une amplitude trop grande : l'ennemi sort de l'écran.
# La ligne de l'élève n'est jamais écrite : on nomme l'outil et ses réglages.
#
#   capture.py anim anim/sinus.py LaSinusoide -o img/outil-sinus.webp --fps 30
from manim import *
from commun import *

BASE = 60          # la hauteur du milieu de la vague, en pixels du jeu


class LaSinusoide(Scene):
    def construct(self):
        ecran = Ecran(px=0.03, centre=RIGHT * 2.1 + UP * 0.6)
        centre = LEFT * 4.6 + UP * 0.6
        R = 1.25
        roue = Circle(radius=R, stroke_color=DOUX, stroke_width=3).move_to(centre)
        axe = Line(centre + UP * (R + 0.3), centre + DOWN * (R + 0.3), stroke_color=GRIS, stroke_width=2).shift(RIGHT * (R + 0.7))
        bornes = VGroup(code("1", 20, DOUX).next_to(axe.get_top(), RIGHT, buff=0.1).shift(DOWN * 0.3),
                        code("0", 20, DOUX).next_to(axe.get_center(), RIGHT, buff=0.1),
                        code("-1", 20, DOUX).next_to(axe.get_bottom(), RIGHT, buff=0.1).shift(UP * 0.3))
        nom = code("math.sin", 26, LU).next_to(roue, UP, buff=0.5).shift(RIGHT * 0.5)

        # L'état du jeu : t (l'angle), ex (la position de l'ennemi), et les deux réglages.
        t, ex = ValueTracker(0), ValueTracker(240)
        amp, vit = ValueTracker(0), ValueTracker(0.05)
        tourne = ValueTracker(0)          # 1 : la roue tourne ; 0 : à l'arrêt
        avance = ValueTracker(0)          # 1 : l'ennemi avance
        horloge = Mobject()

        def tic(m, dt):
            n = dt * 60
            t.increment_value(vit.get_value() * n * tourne.get_value())
            if avance.get_value():
                x = ex.get_value() - 1.0 * n
                ex.set_value(x if x > -12 else 248)
        horloge.add_updater(tic)

        sin = lambda: math.sin(t.get_value())
        point = always_redraw(lambda: Dot(centre + R * np.array([math.cos(t.get_value()), math.sin(t.get_value()), 0]), radius=0.09, color=ALERTE))
        rayon = always_redraw(lambda: Line(centre, point.get_center(), stroke_color=GRIS, stroke_width=2))
        ombre = always_redraw(lambda: Dot(axe.get_center() + UP * R * sin(), radius=0.1, color=CHANGE))
        trait = always_redraw(lambda: DashedLine(point.get_center(), ombre.get_center(), stroke_color=CHANGE, stroke_width=2))
        valeur = always_redraw(lambda: code(f"{sin():+.2f}", 24, CHANGE).next_to(axe, DOWN, buff=0.35))

        ey = lambda: BASE - amp.get_value() * sin()
        ennemi = always_redraw(lambda: ecran.sprite_clippe("ennemi", int(ex.get_value()), int(ey()), 2))
        lien = always_redraw(lambda: DashedLine(ombre.get_center(), ecran.pos(ex.get_value() + 8, ey() + 8), stroke_color=CHANGE, stroke_width=1.5, stroke_opacity=0.5 * avance.get_value()))
        trace = Sillage(lambda: ecran.pos(ex.get_value() + 8, ey() + 8), C_ENNEMI, 3, longueur=110)
        milieu = DashedLine(ecran.pos(0, BASE + 8), ecran.pos(W, BASE + 8), stroke_color=GRIS, stroke_width=1.5)

        self.add(horloge)
        self.next_section("math.sin : la hauteur d'un point qui tourne")
        p = phrase("math.sin : un point tourne, sa hauteur monte et descend, entre 1 et -1")
        self.play(Create(roue), Create(axe), FadeIn(bornes), Write(nom), FadeIn(point), FadeIn(rayon), FadeIn(ombre), FadeIn(trait), FadeIn(valeur), FadeIn(p), run_time=1.0)
        tourne.set_value(1)
        self.wait(4.0)

        self.next_section("la hauteur du point devient celle de l'ennemi")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("la hauteur de l'ennemi suit celle du point : il avance et ondule")
        reg_a = Reglage("amplitude", 0, 100, 0, CHANGE).placer(RIGHT * 0.4 + DOWN * 2.3)
        reg_v = Reglage("vitesse", 0, 0.2, 0.05, LU, decimales=2).placer(RIGHT * 4.0 + DOWN * 2.3)
        self.play(FadeIn(ecran.cadre), FadeIn(milieu), FadeIn(ennemi), FadeIn(p), FadeIn(reg_a), FadeIn(reg_v), run_time=0.6)
        self.add(trace, lien)
        avance.set_value(1)
        self.play(amp.animate.set_value(30), reg_a.t.animate.set_value(30), run_time=1.5)
        self.wait(3.0)

        self.next_section("amplitude : la hauteur des vagues")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("amplitude : plus grande, les vagues sont plus hautes")
        self.play(FadeIn(p), amp.animate.set_value(55), reg_a.t.animate.set_value(55), run_time=1.5)
        self.wait(2.0)
        self.play(amp.animate.set_value(15), reg_a.t.animate.set_value(15), run_time=1.5)
        self.wait(1.5)

        self.next_section("vitesse : des vagues plus serrées")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("vitesse : la roue tourne plus vite, les vagues sont plus serrées")
        self.play(FadeIn(p), amp.animate.set_value(35), reg_a.t.animate.set_value(35), vit.animate.set_value(0.15), reg_v.t.animate.set_value(0.15), run_time=1.5)
        self.wait(3.0)
        self.play(vit.animate.set_value(0.04), reg_v.t.animate.set_value(0.04), run_time=1.2)
        self.wait(2.0)

        self.next_section("amplitude trop grande : il sort de l'écran")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("amplitude 100 : la vague dépasse l'écran, l'ennemi sort par le haut et le bas", FAUX)
        self.play(FadeIn(p), amp.animate.set_value(100), reg_a.t.animate.set_value(100), vit.animate.set_value(0.08), reg_v.t.animate.set_value(0.08), run_time=1.2)
        self.wait(3.0)
        self.play(FadeOut(p), amp.animate.set_value(35), reg_a.t.animate.set_value(35), run_time=1.0)
        p = phrase("deux réglages : la hauteur des vagues et leur écartement")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(2.5)
