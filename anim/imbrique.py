# Partie 2, Vagues + Double tir : une boucle dans une boucle. Chaque missile est comparé à chaque
# ennemi : le compteur des ennemis fait le tour pour le missile 1, puis pour le missile 2. Le
# missile qui touche et l'ennemi touché sont retirés. Puis : retirer le missile tout de suite
# donne une erreur à l'ennemi suivant ; touche = true, le missile est retiré après la boucle.
#
#   capture.py anim anim/imbrique.py LImbrique -o img/outil-imbrique.webp --fps 30
from manim import *
from commun import *

MISSILES = [(150, 30), (150, 76)]
ENNEMIS = [(200, 20), (165, 74), (210, 110)]


class LImbrique(Scene):
    def construct(self):
        ecran = Ecran(px=0.026, centre=RIGHT * 2.6 + DOWN * 0.3)
        prog = bloc_code(["for m = 1, #bullets do", "  for e = 1, #enemies do", "    -- bullets[m] touche enemies[e] ?", "  end", "end"], 22).to_edge(LEFT, buff=0.5).shift(UP * 1.8)
        im, ie = ValueTracker(0), ValueTracker(0)
        cm = Compteur("m", im.get_value, chiffres=1, couleur=C_MISSILE).scale(0.7)
        cm.shift(LEFT * 5.0 + DOWN * 1.6 - cm.fenetre.get_center())
        ce = Compteur("e", ie.get_value, chiffres=1, couleur=C_ENNEMI).scale(0.7)
        ce.shift(LEFT * 3.4 + DOWN * 1.6 - ce.fenetre.get_center())
        ms = [ecran.sprite("missile", x, y, 2) for x, y in MISSILES]
        es = [ecran.sprite("ennemi", x, y, 2) for x, y in ENNEMIS]
        self.add(ecran.cadre, prog, cm, ce, *ms, *es)

        self.next_section("chaque missile contre chaque ennemi")
        p = phrase("pour chaque missile, la boucle des ennemis fait tout le tour")
        self.play(FadeIn(p), run_time=0.3)
        touche = None
        for m in (1, 2):
            self.play(im.animate.set_value(m), ie.animate.set_value(0), run_time=0.3)
            for e in (1, 2, 3):
                self.play(ie.animate.set_value(e), run_time=0.25)
                a, b = ms[m - 1].get_center(), es[e - 1].get_center()
                ok = (m, e) == (2, 2)
                l = Line(a, b, stroke_color=VRAI if ok else FAUX, stroke_width=3)
                v = texte("touche" if ok else "non", 20, VRAI if ok else FAUX).next_to(l.get_center(), UP, buff=0.05)
                self.play(Create(l), FadeIn(v), run_time=0.3)
                self.wait(0.25)
                if ok:
                    touche = (l, v)
                    self.play(Flash(b, color=ORANGE, line_length=0.15), FadeOut(ms[m - 1]), FadeOut(es[e - 1]), FadeOut(l), FadeOut(v), run_time=0.45)
                else:
                    self.play(FadeOut(l), FadeOut(v), run_time=0.15)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("2 missiles × 3 ennemis : 6 comparaisons à chaque image")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(1.6)
        self.play(*[FadeOut(x) for x in self.mobjects], run_time=0.5)

        def carte(t, c):
            return VGroup(RoundedRectangle(width=1.1, height=0.8, corner_radius=0.1, stroke_color=c, fill_color=PANNEAU, fill_opacity=1), code(t, 22, c))
        m = VGroup(*[carte(f"m{i+1}", C_MISSILE) for i in range(2)]).arrange(RIGHT, buff=0.3).move_to(UP * 1.6 + LEFT * 3.5)
        en = VGroup(*[carte(f"e{i+1}", C_ENNEMI) for i in range(3)]).arrange(RIGHT, buff=0.3).move_to(UP * 1.6 + RIGHT * 2.5)
        self.add(texte("bullets", 20, DOUX).next_to(m, UP, buff=0.15), texte("enemies", 20, DOUX).next_to(en, UP, buff=0.15), m, en)
        ci = SurroundingRectangle(m[1], color=LU, buff=0.08); cj = SurroundingRectangle(en[2], color=CHANGE, buff=0.08)
        self.next_section("retiré tout de suite : la boucle relit un missile qui n'existe plus")
        p = phrase("m2 retiré tout de suite : la boucle des ennemis relit un m2 qui n'existe plus")
        self.play(FadeIn(p), Create(ci), Create(cj), run_time=0.4); self.wait(0.6)
        self.play(Flash(en[2], color=ALERTE), run_time=0.4)
        self.play(FadeOut(en[2]), FadeOut(m[1]), run_time=0.4)
        self.play(cj.animate.move_to(en[1]), run_time=0.3)
        err = code("attempt to index a nil value", 24, FAUX).move_to(DOWN * 0.4)
        self.play(FadeIn(err), Indicate(ci, color=FAUX), run_time=0.6); self.wait(1.8)
        self.play(*[FadeOut(x) for x in [err, p, ci, cj]], FadeIn(en[2]), FadeIn(m[1]), run_time=0.4)
        self.next_section("touche = true : le missile est retiré après la boucle des ennemis")
        ci = SurroundingRectangle(m[1], color=LU, buff=0.08); cj = SurroundingRectangle(en[2], color=CHANGE, buff=0.08)
        drapeau = code("touche = false", 24, DOUX).move_to(DOWN * 0.4)
        p = phrase("e3 retiré, touche = true ; m2 retiré après la boucle des ennemis")
        self.play(FadeIn(p), Create(ci), Create(cj), FadeIn(drapeau), run_time=0.4); self.wait(0.5)
        self.play(Flash(en[2], color=ALERTE), FadeOut(en[2]), Transform(drapeau, code("touche = true", 24, VRAI).move_to(drapeau)), run_time=0.5)
        for j in (1, 0):
            self.play(cj.animate.move_to(en[j]), run_time=0.35)
            self.play(Indicate(code("touche == false ?", 22, LU).next_to(drapeau, DOWN, buff=0.3), color=FAUX), run_time=0.4)
        self.play(FadeOut(cj), run_time=0.2)
        self.play(FadeOut(m[1]), FadeOut(ci), run_time=0.5); self.wait(2)
