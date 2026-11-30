# Partie 1, boîte à outils « == » et « and » (Missile prêt à être tiré) : = stocke, == compare ;
# and est vrai seulement si les deux côtés sont vrais. Exemple neutre : vies, absent du jeu.
#
#   capture.py anim anim/et.py LeEt -o img/outil-et.webp --fps 30
from manim import *
from commun import *


def lampe(etat, r=0.16):
    return Dot(radius=r, color=VRAI if etat else FAUX)


class LeEt(Scene):
    """== compare, = stocke ; and : vrai seulement si les deux côtés sont vrais."""
    def construct(self):
        self.next_section("= stocke, == compare")
        l1 = code("vies = 0", 30).move_to(UP * 2 + LEFT * 3)
        boite = VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.12, stroke_color=CHANGE, fill_color=PANNEAU, fill_opacity=1),
                       code("0", 30, CHANGE)).next_to(l1, RIGHT, buff=0.8)
        nb = texte("vies", 20, DOUX).next_to(boite, UP, buff=0.1)
        p = phrase("vies = 0 : le = stocke 0 dans la boîte vies")
        self.play(FadeIn(l1), FadeIn(boite), FadeIn(nb), FadeIn(p), run_time=0.5); self.wait(1.6)
        l2 = code("vies == 0", 30).move_to(UP * 0.6 + LEFT * 3)
        r2 = VGroup(lampe(True), texte("vrai", 22, VRAI)).arrange(RIGHT, buff=0.15).next_to(l2, RIGHT, buff=0.8)
        l3 = code("vies == 3", 30).move_to(DOWN * 0.6 + LEFT * 3)
        r3 = VGroup(lampe(False), texte("faux", 22, FAUX)).arrange(RIGHT, buff=0.15).next_to(l3, RIGHT, buff=0.8)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("== compare : la réponse est vrai ou faux, la boîte ne change pas")
        self.play(FadeIn(p), FadeIn(l2), run_time=0.4); self.play(FadeIn(r2), run_time=0.3); self.wait(0.6)
        self.play(FadeIn(l3), run_time=0.4); self.play(FadeIn(r3), run_time=0.3); self.wait(1.6)
        self.play(*[FadeOut(m) for m in [l1, boite, nb, l2, r2, l3, r3, p]], run_time=0.4)

        self.next_section("and : vrai seulement si les deux sont vrais")
        ligne = code("if btn(4) and vies > 0 then", 30).move_to(UP * 1.8)
        a, b = ligne[2:8], ligne[11:19]
        touche = manette("Z", False, 0.8).move_to(LEFT * 4.6 + DOWN * 0.4)
        vb = VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.12, stroke_color=CHANGE, fill_color=PANNEAU, fill_opacity=1),
                    code("2", 30, CHANGE)).move_to(RIGHT * 4.6 + DOWN * 0.4)
        nvb = texte("vies", 20, DOUX).next_to(vb, UP, buff=0.1)
        self.play(FadeIn(ligne), FadeIn(touche), FadeIn(vb), FadeIn(nvb), run_time=0.5)
        res_t = texte("le bloc s'exécute ?", 22, DOUX).move_to(DOWN * 1.6 + LEFT * 0.6)
        etats = [(False, 2, "Z relâchée : un côté faux, le bloc ne s'exécute pas"),
                 (True, 2, "Z appuyée et vies vaut 2 : les deux vrais, le bloc s'exécute"),
                 (True, 0, "Z appuyée mais vies vaut 0 : un côté faux, le bloc ne s'exécute pas")]
        la = lb = lr = p = None
        self.add(res_t)
        for z, v, msg in etats:
            olds = [m for m in [la, lb, lr, p] if m is not None]
            if olds: self.play(*[FadeOut(m) for m in olds], run_time=0.2)
            self.play(Transform(touche, manette("Z", z, 0.8).move_to(touche)), Transform(vb[1], code(str(v), 30, CHANGE).move_to(vb[0])), run_time=0.3)
            la = lampe(z).next_to(a, DOWN, buff=0.35); lb = lampe(v > 0).next_to(b, DOWN, buff=0.35)
            lr = lampe(z and v > 0, 0.22).next_to(res_t, RIGHT, buff=0.3)
            p = phrase(msg)
            self.play(FadeIn(la), FadeIn(lb), run_time=0.3); self.play(FadeIn(lr), FadeIn(p), run_time=0.3); self.wait(1.8)
