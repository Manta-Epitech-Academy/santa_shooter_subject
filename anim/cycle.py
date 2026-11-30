# Partie 2, carte « Changer d'arme » : une variable qui passe à la valeur suivante et revient
# à 1 après la dernière. Exemple neutre : mode, qui change la couleur d'un carré.
#
#   capture.py anim anim/cycle.py Cycle -o img/outil-cycle.webp --fps 30
from manim import *
from commun import *


class Cycle(Scene):
    """Une variable qui passe à la valeur suivante, et revient à 1 après la dernière."""
    def construct(self):
        cs = [ROUGE, VERT, BLEU]
        l1 = code("mode = mode + 1", 26).move_to(UP * 2.4 + LEFT * 2)
        l2 = code("if mode > 3 then mode = 1 end", 26).next_to(l1, DOWN, aligned_edge=LEFT, buff=0.25)
        crans = VGroup(*[VGroup(Circle(0.45, stroke_color=DOUX, stroke_width=3), code(str(i + 1), 26)) for i in range(3)]).arrange(RIGHT, buff=0.9).move_to(DOWN * 0.3 + LEFT * 1.5)
        carre = Square(1.6, fill_color=cs[0], fill_opacity=1, stroke_width=0).move_to(RIGHT * 4 + DOWN * 0.3)
        touche = manette("X", False, 0.8).next_to(carre, UP, buff=0.4)
        mark = SurroundingRectangle(crans[0], color=ALERTE, buff=0.12)
        self.add(l1, l2, crans, carre, touche, mark)
        self.next_section("chaque appui : la valeur suivante")
        p = phrase("chaque appui sur X : mode prend 1 de plus, et le carré change")
        self.play(FadeIn(p), run_time=0.3)
        v = 0
        for k in range(4):
            if k == 2:
                self.next_section("après la dernière : retour à 1")
            self.play(Transform(touche, manette("X", True, 0.8).move_to(touche)), run_time=0.15)
            nv = v + 1
            if nv > 2:
                self.play(FadeOut(p), run_time=0.15)
                p = phrase("mode vaut 4 : plus grand que 3, il revient à 1")
                f = code("4", 26, FAUX).next_to(crans[2], RIGHT, buff=0.8)
                self.play(FadeIn(p), mark.animate.move_to(f), FadeIn(f), surligne(l2).animate.set_opacity(1) if False else Indicate(l2, color=ALERTE), run_time=0.6)
                self.play(FadeOut(f), run_time=0.2)
                nv = 0
            self.play(mark.animate.move_to(crans[nv]), carre.animate.set_fill(cs[nv]), Transform(touche, manette("X", False, 0.8).move_to(touche)), run_time=0.4)
            self.wait(0.9); v = nv
        self.wait(1)
