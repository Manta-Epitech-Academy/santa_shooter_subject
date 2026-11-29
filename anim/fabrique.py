# Partie 2, « Tables : le missile » (modelage) : une fonction qui fabrique une table. Chaque
# appel de nouveau_missile imprime une carte neuve, avec ses propres nombres : deux appels, deux
# missiles, et l'un peut avancer sans que l'autre bouge. Puis le contraire : b3 = b1 ne fabrique
# rien, c'est un deuxième nom sur la même carte.
#
#   capture.py anim anim/fabrique.py LaFabrique -o img/outil-fabrique.webp --fps 30
from manim import *
from commun import *


def carte(nom, x, y, centre):
    cadre = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.12, stroke_color=C_MISSILE, stroke_width=3,
                             fill_color=PANNEAU, fill_opacity=1).move_to(centre)
    cases = VGroup(var(f"x = {x}", C_MISSILE, 22), var(f"y = {y}", C_MISSILE, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(cadre)
    titre_ = code(nom, 24, C_MISSILE).next_to(cadre, UP, buff=0.12)
    return VGroup(cadre, cases, titre_)


class LaFabrique(Scene):
    def construct(self):
        prog = bloc_code(["function nouveau_missile(x, y)", "  local m = {x = x, y = y}", "  -- update, draw", "  return m", "end"], 22).to_edge(LEFT, buff=0.5).shift(UP * 2.1)
        tampon = VGroup(RoundedRectangle(width=2.6, height=0.9, corner_radius=0.2, stroke_color=CHANGE, stroke_width=3, fill_color=PANNEAU, fill_opacity=1),
                        code("nouveau_missile", 22, CHANGE)).move_to(LEFT * 3.6 + DOWN * 0.6)
        ecran = Ecran(px=0.02, centre=RIGHT * 3.9 + DOWN * 1.3)
        self.add(prog)

        self.next_section("une fonction qui fabrique une table")
        p = phrase("nouveau_missile fabrique une table neuve et la renvoie")
        self.play(FadeIn(tampon), FadeIn(p), run_time=0.5)
        self.wait(1.2)

        self.next_section("deux appels, deux missiles")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("chaque appel imprime une carte neuve, avec ses propres nombres")
        self.play(FadeIn(p), FadeIn(ecran.cadre), run_time=0.3)
        cartes, sprites = [], []
        for k, (nom, y) in enumerate((("b1", 54), ("b2", 66))):
            appel = code(f"{nom} = nouveau_missile(20, {y})", 24).move_to(LEFT * 3.3 + DOWN * 2.1)
            self.play(FadeIn(appel), run_time=0.3)
            self.play(tampon.animate.shift(DOWN * 0.15), run_time=0.15)
            self.play(tampon.animate.shift(UP * 0.15), run_time=0.15)
            c = carte(nom, 20, y, tampon.get_center())
            self.play(c.animate.move_to(RIGHT * (0.4 + k * 2.6) + UP * 1.7), run_time=0.6)
            s = ecran.sprite("missile", 20, y, 2)
            self.play(FadeIn(s), Create(fil(c[0].get_bottom(), s.get_center())), FadeOut(appel), run_time=0.4)
            cartes.append(c); sprites.append(s)
        self.wait(0.8)

        self.next_section("deux tables différentes : l'une avance, l'autre ne bouge pas")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("b1:update() : seul b1 avance, b2 garde son x")
        self.play(FadeIn(p), run_time=0.3)
        for x in (40, 60, 80):
            nv = var(f"x = {x}", C_MISSILE, 22).move_to(cartes[0][1][0]).align_to(cartes[0][1][0], LEFT)
            self.play(FadeTransform(cartes[0][1][0], nv), sprites[0].animate.move_to(ecran.sprite("missile", x, 54, 2).get_center()), run_time=0.45)
            cartes[0][1].submobjects[0] = nv
        self.wait(1.0)

        self.next_section("b3 = b1 : un deuxième nom, pas une deuxième carte")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("b3 = b1 ne fabrique rien : un deuxième nom sur la même carte")
        ligne = code("b3 = b1", 26, CHANGE).move_to(LEFT * 3.3 + DOWN * 2.1)
        nom3 = code("b3", 24, CHANGE).next_to(cartes[0][2], RIGHT, buff=0.3)
        self.play(FadeIn(p), FadeIn(ligne), run_time=0.3)
        self.play(FadeIn(nom3, shift=LEFT * 0.2), run_time=0.4)
        self.wait(1.0)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("trois ennemis = trois appels à nouvel_ennemi, pas trois fois le même nom")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(1.8)
