# Partie 2, carte « Vagues » : plusieurs ennemis dans une liste. L'étagère à cartes
# de la boîte à outils « Une liste », avec des cartes ennemi : la boucle fait avancer
# chacun ; un ennemi touché est retiré de la liste, les autres glissent ; la liste
# vide, une nouvelle vague arrive. Le corps de la boucle reste à écrire.
#
#   capture.py anim anim/vagues.py LesVagues -o img/outil-vagues.webp --fps 30
from manim import *
from commun import *

VAGUE1 = [(200, 24), (215, 60), (230, 96)]
VAGUE2 = [(210, 40), (225, 80)]


def carte(x, y):
    cadre = RoundedRectangle(width=1.9, height=0.95, corner_radius=0.12, stroke_color=C_ENNEMI, stroke_width=3, fill_color=PANNEAU, fill_opacity=1)
    t = VGroup(var(f"x = {x}", C_ENNEMI, 20), var(f"y = {y}", C_ENNEMI, 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(cadre)
    return VGroup(cadre, t)


class LesVagues(Scene):
    def construct(self):
        ecran = Ecran(px=0.03, centre=RIGHT * 2.9 + DOWN * 0.9)
        slots = [LEFT * 5.1 + UP * 1.2 + RIGHT * i * 2.15 for i in range(3)]
        nom = code("enemies", 26, C_ENNEMI).next_to(slots[0], UP, buff=0.8).align_to(LEFT * 6.05, LEFT)
        n = ValueTracker(0)
        compte = always_redraw(lambda: code(f"#enemies = {int(n.get_value())}", 22, CHANGE).next_to(nom, RIGHT, buff=0.6))
        joueur = ecran.sprite("joueur", 10, 60, 2)
        self.add(ecran.cadre, joueur)

        def vague(liste):
            cartes, sprites, fils = [], [], []
            for i, (x, y) in enumerate(liste):
                c = carte(x, y).move_to(UP * 3.0 + RIGHT * 0)
                self.play(FadeIn(c, shift=DOWN * 0.2), run_time=0.25)
                self.play(c.animate.move_to(slots[i]), n.animate.set_value(i + 1), run_time=0.4)
                s = ecran.sprite("ennemi", x, y, 2)
                f = fil(c[0].get_bottom(), s.get_center())
                self.play(FadeIn(s), Create(f), run_time=0.25)
                cartes.append(c); sprites.append(s); fils.append(f)
            return cartes, sprites, fils

        self.next_section("une liste d'ennemis, comme les étoiles")
        p = phrase("une vague : une liste d'ennemis, une carte par ennemi, comme tes étoiles")
        self.play(FadeIn(nom), FadeIn(compte), FadeIn(p), run_time=0.4)
        cartes, sprites, fils = vague(VAGUE1)
        self.wait(0.6)

        self.next_section("la boucle fait avancer chacun")
        self.play(FadeOut(p), *[FadeOut(f) for f in fils], run_time=0.3)
        p = phrase("à chaque image, la boucle passe sur chaque carte : chaque ennemi avance")
        self.play(FadeIn(p), run_time=0.3)
        self.play(*[s.animate.shift(LEFT * 70 * ecran.px) for s in sprites], run_time=2.2, rate_func=linear)

        self.next_section("touché : retiré de la liste")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("un ennemi touché est retiré de la liste : les cartes suivantes glissent")
        self.play(FadeIn(p), run_time=0.3)
        for k in (1, 0, 0):
            s, c = sprites.pop(k), cartes.pop(k)
            m = ecran.sprite("missile", 26, 60, 2).move_to(ecran.pos(30, 0)).set_y(s.get_center()[1])
            self.add(m)
            self.play(m.animate.move_to(s.get_center()), run_time=0.4, rate_func=linear)
            self.remove(m)
            self.play(Flash(s.get_center(), color=ORANGE, line_length=0.15), FadeOut(s), c[0].animate.set_stroke(FAUX), run_time=0.3)
            self.play(FadeOut(c, shift=UP * 0.3), *[cc.animate.move_to(slots[i]) for i, cc in enumerate(cartes)], n.animate.set_value(len(cartes)), run_time=0.45)
        self.wait(0.6)

        self.next_section("liste vide : la vague suivante")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("#enemies vaut 0 : la vague est passée, la suivante arrive")
        self.play(FadeIn(p), Indicate(compte, color=CHANGE), run_time=0.6)
        cartes, sprites, fils = vague(VAGUE2)
        self.play(*[FadeOut(f) for f in fils], run_time=0.2)
        self.play(*[s.animate.shift(LEFT * 60 * ecran.px) for s in sprites], run_time=1.8, rate_func=linear)
        self.wait(1.0)
