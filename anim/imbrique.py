# Partie 2, Vagues + Double tir : une boucle dans une boucle. Chaque missile est comparé à chaque
# ennemi : le compteur des ennemis fait le tour pour le missile 1, puis pour le missile 2. Le
# missile qui touche et l'ennemi touché sont retirés.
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
