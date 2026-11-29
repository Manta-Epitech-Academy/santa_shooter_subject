# Partie 2, Particules (table.remove) : pourquoi on parcourt une liste à l'envers pour retirer.
# En avançant, retirer la carte 2 fait glisser la carte 3 à sa place ; le compteur passe à 3 et
# la saute. À l'envers, ce qui glisse est déjà vu : rien n'est sauté. Le -1 est le pas du for.
#
#   capture.py anim anim/envers.py LEnvers -o img/outil-envers.webp --fps 30
from manim import *
from commun import *

VIES = [5, 0, 0, 3]


class LEnvers(Scene):
    def carte(self, k, v, pos):
        cadre = RoundedRectangle(width=1.7, height=0.9, corner_radius=0.12, stroke_color=VERT if v else FAUX, stroke_width=3,
                                 fill_color=PANNEAU, fill_opacity=1).move_to(pos)
        g = VGroup(cadre, code(f"vie = {v}", 22, BLANC if v else FAUX).move_to(cadre))
        g.vie = v
        return g

    def passe(self, sens):
        slots = [LEFT * 3.0 + RIGHT * k * 2.0 + UP * 0.6 for k in range(4)]
        nums = VGroup(*[code(f"[{k + 1}]", 20, DOUX).next_to(slots[k] + DOWN * 0.45, DOWN, buff=0.1) for k in range(4)])
        cartes = [self.carte(k, v, slots[k]) for k, v in enumerate(VIES)]
        i = ValueTracker(1 if sens > 0 else 4)
        cpt = Compteur("i", i.get_value, chiffres=1, couleur=LU).scale(0.7)
        cpt.shift(DOWN * 1.7 - cpt.fenetre.get_center())
        fl = always_redraw(lambda: Arrow(slots[int(i.get_value()) - 1] + DOWN * 1.35, slots[int(i.get_value()) - 1] + DOWN * 0.55, buff=0, color=CHANGE, stroke_width=5)
                           if 1 <= i.get_value() <= 4 else VGroup())
        self.play(*[FadeIn(c) for c in cartes], FadeIn(nums), run_time=0.4)
        self.add(cpt, fl)
        k = 1 if sens > 0 else 4
        sautees = []
        while 1 <= k <= len(cartes):
            self.play(i.animate.set_value(k), run_time=0.35)
            c = cartes[k - 1]
            mort = c.vie == 0
            if mort:
                self.play(c.animate.shift(UP * 0.6).set_opacity(0), run_time=0.35)
                cartes.pop(k - 1)
                if cartes[k - 1:]:
                    self.play(*[cc.animate.move_to(slots[n]) for n, cc in enumerate(cartes)], run_time=0.4)
                    if sens > 0:
                        sautees.append(cartes[k - 1])
            self.wait(0.25)
            k += sens
        return cartes, sautees, cpt, fl, nums

    def construct(self):
        self.next_section("en avançant : la carte qui glisse est sautée")
        ligne = code("for i = 1, #particules do", 28).move_to(UP * 2.7)
        p = phrase("en avançant : on retire la carte 2, la carte 3 glisse en 2, et i passe à 3")
        self.play(FadeIn(ligne), FadeIn(p), run_time=0.4)
        cartes, sautees, cpt, fl, nums = self.passe(+1)
        for c in sautees:
            self.play(Indicate(c, color=FAUX, scale_factor=1.15), run_time=0.6)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("une carte à vie 0 a été sautée : elle reste dans la liste", FAUX)
        self.play(FadeIn(p), run_time=0.3); self.wait(1.4)
        self.play(*[FadeOut(c) for c in cartes], FadeOut(cpt), FadeOut(fl), FadeOut(nums), FadeOut(p), FadeOut(ligne), run_time=0.4)

        self.next_section("à l'envers : rien n'est sauté")
        ligne = code("for i = #particules, 1, -1 do", 28).move_to(UP * 2.7)
        p = phrase("à l'envers : ce qui glisse a déjà été vu, rien n'est sauté")
        self.play(FadeIn(ligne), FadeIn(p), run_time=0.4)
        cartes, _, cpt, fl, nums = self.passe(-1)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("le -1 est le pas : i part de la fin et descend de 1 à chaque tour")
        self.play(FadeIn(p), Indicate(ligne[-7:], color=CHANGE), run_time=0.6); self.wait(1.6)
