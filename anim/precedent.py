# Partie 2, carte « Vitesse du vaisseau » : retenir x d'une image à l'autre ;
# x - ancien_x dit de combien le joueur a avancé.
#
#   capture.py anim anim/precedent.py Precedent -o img/outil-precedent.webp --fps 30
from manim import *
from commun import *


class Precedent(Scene):
    """Retenir x d'une image à l'autre : x - ancien_x, c'est de combien le joueur a avancé."""
    def construct(self):
        e = Ecran(px=0.03, centre=UP * 1.4)
        xs = [50, 52, 54, 54, 53]
        X = ValueTracker(50)
        joueur = always_redraw(lambda: e.sprite("joueur", X.get_value(), 60, 2))
        self.add(e.cadre, joueur)
        def boite(nom, v, c):
            return VGroup(RoundedRectangle(width=1.6, height=0.75, corner_radius=0.12, stroke_color=c, fill_color=PANNEAU, fill_opacity=1),
                          code(str(v), 26, c)).add(texte(nom, 20, DOUX).shift(UP * 0.62))
        ba = boite("ancien_x", 48, LU).move_to(LEFT * 3.2 + DOWN * 1.5)
        bx = boite("x", 50, C_JOUEUR).move_to(LEFT * 0.6 + DOWN * 1.5)
        bd = boite("x - ancien_x", 2, CHANGE).move_to(RIGHT * 2.8 + DOWN * 1.5)
        self.add(ba, bx, bd)
        msgs = ["le joueur a avancé de 2 : x - ancien_x vaut 2", "on retient x pour l'image suivante : ancien_x prend sa valeur",
                "il n'a pas bougé : 0", "il recule : -1"]
        self.next_section("x - ancien_x : de combien le joueur a avancé")
        p = phrase(msgs[0]); self.play(FadeIn(p), run_time=0.3); self.wait(1.5)
        prev = 50
        for k, nx in enumerate(xs[1:]):
            if k == 0:
                self.next_section("ancien_x = x : on retient pour l'image suivante")
            self.play(FadeOut(p), run_time=0.15)
            p = phrase(msgs[1]) if k == 0 else phrase(msgs[2] if nx == prev else (msgs[3] if nx < prev else msgs[0]))
            self.play(FadeIn(p), Transform(ba[1], code(str(prev), 26, LU).move_to(ba[0])), run_time=0.4)
            self.play(X.animate.set_value(nx), Transform(bx[1], code(str(nx), 26, C_JOUEUR).move_to(bx[0])), run_time=0.5)
            self.play(Transform(bd[1], code(str(nx - prev), 26, CHANGE).move_to(bd[0])), run_time=0.3)
            self.wait(1.2); prev = nx
