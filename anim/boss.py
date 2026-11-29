# Partie 2, carte « Boss » : un ennemi avec des points de vie. Sa table a une case
# de plus, vie ; une barre au-dessus du boss la montre ; chaque missile qui touche
# lui retire 1 ; à 0 seulement, le boss est retiré et rapporte plus. La variable
# appartient à l'objet, puis chaque changement se voit sur l'objet.
#
#   capture.py anim anim/boss.py LeBoss -o img/outil-boss.webp --fps 30
from manim import *
from commun import *

BX, BY = 170, 44
VIE = 5


class LeBoss(Scene):
    def construct(self):
        ecran = Ecran(px=0.035, centre=LEFT * 1.6 + UP * 0.6)
        vie = ValueTracker(VIE)
        visible = ValueTracker(1)
        boss = always_redraw(lambda: ecran.sprite("ennemi", BX, BY, 4).set_opacity(visible.get_value()))
        joueur = ecran.sprite("joueur", 12, 60, 2)
        def barre_f():
            v = max(0, vie.get_value())
            fond = Rectangle(width=32 * ecran.px, height=0.16, stroke_color=DOUX, stroke_width=1.5, fill_opacity=0).move_to(ecran.pos(BX + 16, BY - 6))
            plein = Rectangle(width=max(0.001, 32 * ecran.px * v / VIE), height=0.16, stroke_width=0, fill_color=C_ENNEMI, fill_opacity=1).align_to(fond, LEFT).align_to(fond, DOWN)
            return VGroup(fond, plein).set_opacity(visible.get_value())
        barre = always_redraw(barre_f)

        # La carte de la table, à côté de l'écran.
        carte = RoundedRectangle(width=2.6, height=1.7, corner_radius=0.15, stroke_color=C_ENNEMI, stroke_width=3, fill_color=PANNEAU, fill_opacity=1).move_to(RIGHT * 4.6 + UP * 1.0)
        nom = code("boss", 26, C_ENNEMI).next_to(carte, UP, buff=0.12)
        cases = VGroup(var(f"x = {BX}", C_ENNEMI, 24), var(f"y = {BY}", C_ENNEMI, 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        cases.move_to(carte).shift(UP * 0.25)
        case_vie = always_redraw(lambda: var(f"vie = {int(vie.get_value())}", C_ENNEMI, 26, CHANGE).next_to(cases, DOWN, aligned_edge=LEFT, buff=0.18))
        lien = always_redraw(lambda: fil(carte.get_left(), barre[0].get_right()).set_opacity(visible.get_value()))
        score = ValueTracker(0)
        score_t = always_redraw(lambda: var(f"score = {int(score.get_value())}", C_JOUEUR, 24).next_to(carte, DOWN, buff=0.9))

        self.add(ecran.cadre, joueur, boss)
        self.next_section("le boss : un ennemi avec une case vie")
        p = phrase("le boss est un ennemi comme les autres, avec une case de plus : vie")
        self.play(FadeIn(carte), FadeIn(nom), FadeIn(cases), FadeIn(p), run_time=0.6)
        self.play(FadeIn(case_vie), run_time=0.4)
        self.play(FadeIn(barre), Create(lien), FadeIn(score_t), run_time=0.6)
        self.wait(1.2)

        def tir(dernier=False):
            m = ecran.sprite("missile", 28, BY + 12, 2)
            self.add(m)
            self.play(m.animate.move_to(ecran.pos(BX + 2, BY + 16)), run_time=0.55, rate_func=linear)
            self.remove(m)
            eclat = Circle(radius=0.3, stroke_color=ORANGE, stroke_width=5).move_to(ecran.pos(BX + 4, BY + 16))
            self.play(vie.animate.set_value(vie.get_value() - 1), Flash(ecran.pos(BX + 4, BY + 16), color=ORANGE, line_length=0.2), FadeIn(eclat), run_time=0.3)
            self.play(FadeOut(eclat), run_time=0.15)

        self.next_section("chaque missile qui touche : vie moins 1")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("chaque missile qui le touche lui retire 1 : la barre baisse, le boss reste")
        self.play(FadeIn(p), run_time=0.3)
        for _ in range(4):
            tir()
            self.wait(0.25)
        self.wait(0.6)

        self.next_section("à 0 seulement, il est retiré")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("vie à 0 : seulement là, le boss est retiré, et il rapporte plus")
        self.play(FadeIn(p), run_time=0.3)
        tir()
        self.play(visible.animate.set_value(0), score.animate.set_value(500), run_time=0.8)
        plus = code("+500", 30, ALERTE).next_to(score_t, RIGHT, buff=0.3)
        self.play(FadeIn(plus, shift=UP * 0.2), run_time=0.4)
        self.wait(2.0)
