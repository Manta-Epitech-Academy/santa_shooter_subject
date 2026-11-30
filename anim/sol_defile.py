# Partie 2, carte « Sol » : la bande de carte dessinée deux fois, décalée vers la gauche ;
# à 240 le décalage repart de 0.
#
#   capture.py anim anim/sol_defile.py SolDefile -o img/outil-sol.webp --fps 30
from manim import *
from commun import *


class SolDefile(Scene):
    """map dessiné deux fois, décalé vers la gauche : pas de trou ; à 240 le décalage repart de 0."""
    def construct(self):
        e = Ecran(px=0.024, centre=UP * 0.9)
        cols = [GRIS, BLEU, ROUGE]
        def bande(sx, c0):
            return VGroup(*[Square(8 * e.px, fill_color=cols[(i + c0) % 3], fill_opacity=1, stroke_width=0)
                            .move_to(e.pos(sx + i * 8 + 4, 124)) for i in range(30)])
        d = ValueTracker(0)
        def deux():
            v = d.get_value()
            a = bande(-v, 0).set_opacity(1); b = bande(240 - v, 0)
            for g in (a, b):
                for s in g:
                    xx = s.get_center()[0]
                    if xx < e.cadre.get_left()[0] or xx > e.cadre.get_right()[0]:
                        s.set_opacity(0.25)
            b.set_stroke(ALERTE, 0)
            return VGroup(a, b)
        bandes = always_redraw(deux)
        la = always_redraw(lambda: code(f"sx = {-int(d.get_value())}", 20, CHANGE).next_to(e.pos(-d.get_value(), 136), DOWN, buff=0.25))
        lb = always_redraw(lambda: code(f"sx = {240 - int(d.get_value())}", 20, LU).next_to(e.pos(240 - d.get_value(), 136), DOWN, buff=0.25))
        dv = always_redraw(lambda: code(f"décalage = {int(d.get_value())}", 24, CHANGE).to_edge(LEFT, buff=0.6).shift(DOWN * 2.2))
        self.add(e.cadre, bandes, la, lb, dv)
        self.next_section("deux copies de la bande, décalées vers la gauche")
        p = phrase("la bande dessinée deux fois : en sx = - décalage, et juste à sa droite")
        self.play(FadeIn(p), run_time=0.3)
        self.play(d.animate.set_value(120), run_time=3, rate_func=linear)
        self.next_section("à 240, le décalage repart de 0 : même image")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("à 240, la deuxième copie est exactement à la place de la première : le décalage repart de 0")
        self.play(FadeIn(p), run_time=0.3)
        self.play(d.animate.set_value(239), run_time=2.2, rate_func=linear)
        d.set_value(0); self.wait(0.4)
        self.play(d.animate.set_value(60), run_time=1.5, rate_func=linear); self.wait(1)
