# Partie 2, boîte à outils « btnp » (Double tir, Changer d'arme) : Z enfoncé 5 images,
# btn est vrai à chacune, btnp seulement à la première.
#
#   capture.py anim anim/btnp.py BtnBtnp -o img/outil-btnp.webp --fps 30
from manim import *
from commun import *


class BtnBtnp(Scene):
    """Z reste enfoncé 5 images : btn est vrai à chacune, btnp seulement à la première."""
    def construct(self):
        n = 8
        cases = VGroup(*[Square(0.75, stroke_color=DOUX, stroke_width=2) for _ in range(n)]).arrange(RIGHT, buff=0.1).move_to(UP * 0.8 + RIGHT * 1)
        nums = VGroup(*[texte(str(i + 1), 18, DOUX).next_to(cases[i], UP, buff=0.12) for i in range(n)])
        tete = texte("image", 20, DOUX).next_to(nums, LEFT, buff=0.4)
        rangs = {}
        for k, (nom, y) in enumerate([("Z", 0.8), ("btn(4)", -0.3), ("btnp(4)", -1.4)]):
            rangs[nom] = VGroup(*[Square(0.75, stroke_width=0).move_to(cases[i]).shift(DOWN * (0.8 - y)) for i in range(n)])
        lab = VGroup(code("Z", 22).next_to(rangs["Z"], LEFT, buff=0.4), code("btn(4)", 22).next_to(rangs["btn(4)"], LEFT, buff=0.4),
                     code("btnp(4)", 22).next_to(rangs["btnp(4)"], LEFT, buff=0.4))
        self.add(cases, nums, tete, lab)
        tenu = [False, True, True, True, True, True, False, False]
        cb = Integer(0, color=CHANGE, font_size=30).next_to(rangs["btn(4)"], RIGHT, buff=0.5)
        cp = Integer(0, color=CHANGE, font_size=30).next_to(rangs["btnp(4)"], RIGHT, buff=0.5)
        tirs = texte("tirs", 20, DOUX).next_to(cb, UP, buff=0.3)
        self.add(cb, cp, tirs)
        self.next_section("Z enfoncé 5 images : btn vrai à chacune, btnp à la première")
        p = phrase("Z reste enfoncé : btn est vrai à chaque image, btnp seulement à l'image de l'appui")
        self.play(FadeIn(p), run_time=0.3)
        curseur = SurroundingRectangle(VGroup(cases[0], rangs["btnp(4)"][0]), color=LU, buff=0.05)
        self.play(Create(curseur), run_time=0.3)
        for i in range(n):
            self.play(curseur.animate.move_to(VGroup(cases[i], rangs["btnp(4)"][i]).get_center()), run_time=0.25)
            anims = [rangs["Z"][i].animate.set_fill(ALERTE if tenu[i] else PANNEAU, 1)]
            vb = tenu[i]; vp = tenu[i] and (i == 0 or not tenu[i - 1])
            anims += [rangs["btn(4)"][i].animate.set_fill(VRAI if vb else FAUX, 0.85), rangs["btnp(4)"][i].animate.set_fill(VRAI if vp else FAUX, 0.85)]
            self.play(*anims, run_time=0.25)
            if vb: self.play(cb.animate.set_value(cb.get_value() + 1), run_time=0.15)
            if vp: self.play(cp.animate.set_value(cp.get_value() + 1), run_time=0.15)
        self.play(FadeOut(p), run_time=0.2)
        self.next_section("un appui : 5 tirs avec btn, 1 tir avec btnp")
        self.play(FadeIn(phrase("un seul appui : 5 tirs avec btn, 1 tir avec btnp")), run_time=0.3); self.wait(2.5)
