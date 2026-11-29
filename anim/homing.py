# Partie 2, carte « Homing missile » : la vitesse du missile se corrige un peu à
# chaque image vers l'ennemi. La flèche de vitesse pivote ; au ralenti, la petite
# correction orange s'ajoute. Un curseur « correction » : 0, tout droit, il rate ;
# 0,08, il suit en virant ; 1, il tourne d'un coup, sans virage.
#
#   capture.py anim anim/homing.py LeHoming -o img/outil-homing.webp --fps 30
from manim import *
from commun import *

JX, JY = 14, 60
VITESSE = 2.4


class LeHoming(Scene):
    def construct(self):
        ecran = Ecran(px=0.04, centre=UP * 0.9)
        corr = ValueTracker(0.08)
        ralenti = ValueTracker(0.3)
        voir_corr = ValueTracker(1)
        s = {"x": JX + 8.0, "y": JY + 0.0, "vx": VITESSE, "vy": 0.0, "dx": 0.0, "dy": 0.0,
             "acc": 0.0, "f": 0, "ex": 190.0, "ey": 60.0, "touche": 0}
        horloge = Mobject()

        def cible():
            return s["ex"], s["ey"]

        def tic(m, dt):
            s["acc"] += dt * 60 * ralenti.get_value()
            while s["acc"] >= 1:
                s["acc"] -= 1
                s["f"] += 1
                s["ey"] = 60 + 45 * math.sin(s["f"] * 0.03)
                tx, ty = cible()
                ddx, ddy = tx - s["x"], ty - s["y"]
                n = math.hypot(ddx, ddy) or 1
                wx, wy = ddx / n * VITESSE, ddy / n * VITESSE
                k = corr.get_value()
                s["dx"], s["dy"] = (wx - s["vx"]) * k, (wy - s["vy"]) * k
                s["vx"] += s["dx"]; s["vy"] += s["dy"]
                s["x"] += s["vx"]; s["y"] += s["vy"]
                touche = abs(s["x"] - tx) < 7 and abs(s["y"] - ty) < 7
                if touche or s["x"] > W + 10 or s["x"] < -10 or s["y"] < -12 or s["y"] > H + 4:
                    s["touche"] = 12 if touche else 0
                    s["x"], s["y"], s["vx"], s["vy"] = JX + 8.0, JY + 0.0, VITESSE, 0.0
                if s["touche"]:
                    s["touche"] -= 1
        horloge.add_updater(tic)

        joueur = ecran.sprite("joueur", JX, JY, 2)
        ennemi = always_redraw(lambda: ecran.sprite("ennemi", int(s["ex"]), int(s["ey"]), 2))
        eclat = always_redraw(lambda: Circle(radius=0.45, stroke_color=ORANGE, stroke_width=4).move_to(ecran.pos(s["ex"] + 8, s["ey"] + 8)).set_stroke(opacity=s["touche"] / 12))
        missile = always_redraw(lambda: ecran.sprite("missile", int(s["x"]), int(s["y"]), 2))
        def fleches():
            o = ecran.pos(s["x"] + 8, s["y"] + 4)
            g = VGroup(fleche_vitesse(o, s["vx"], s["vy"], echelle=0.06, couleur=C_MISSILE))
            if voir_corr.get_value() and (abs(s["dx"]) + abs(s["dy"])) > 0.01:
                bout = o + RIGHT * (s["vx"] - s["dx"]) * 0.6 + DOWN * (s["vy"] - s["dy"]) * 0.6
                g.add(Arrow(bout, bout + RIGHT * s["dx"] * 6 + DOWN * s["dy"] * 6, buff=0, color=CHANGE, stroke_width=4, max_tip_length_to_length_ratio=0.4))
            return g
        fl = always_redraw(fleches)
        trace = Sillage(lambda: ecran.pos(s["x"] + 8, s["y"] + 4), C_MISSILE, 2.5, longueur=70, saut=0.5, opacite=0.6)
        legende = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=C_MISSILE, stroke_width=5), texte("sa vitesse", 20, C_MISSILE)).arrange(RIGHT, buff=0.15),
                         VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=CHANGE, stroke_width=5), texte("la correction, vers l'ennemi", 20, CHANGE)).arrange(RIGHT, buff=0.15)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(ecran.cadre, DOWN, buff=0.35).align_to(ecran.cadre, LEFT)
        self.add(horloge, ecran.cadre, joueur, ennemi, trace, missile, fl, eclat)

        self.next_section("au ralenti : la vitesse se corrige vers l'ennemi")
        p = phrase("au ralenti : à chaque image, une petite correction tourne la vitesse vers l'ennemi")
        self.play(FadeIn(p), FadeIn(legende), run_time=0.4)
        self.wait(7.0)

        self.next_section("à vitesse réelle : il suit l'ennemi")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("à vitesse réelle : le missile vire et suit l'ennemi qui monte et descend")
        self.play(FadeIn(p), ralenti.animate.set_value(1), run_time=0.5)
        voir_corr.set_value(0)
        self.wait(4.0)

        self.next_section("correction 0 : tout droit, il rate")
        self.play(FadeOut(p), run_time=0.2)
        reg = Reglage("correction", 0, 1, 0.08, CHANGE, decimales=2).placer(RIGHT * 3.6 + DOWN * 2.3)
        p = phrase("correction 0 : la vitesse ne change jamais, il file tout droit et rate", FAUX)
        self.play(FadeIn(reg), FadeIn(p), corr.animate.set_value(0), reg.t.animate.set_value(0), run_time=0.6)
        self.wait(4.0)

        self.next_section("correction 1 : il tourne d'un coup")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("correction 1 : il tourne d'un coup, sans virage, comme un aimant", FAUX)
        self.play(FadeIn(p), corr.animate.set_value(1), reg.t.animate.set_value(1), run_time=0.6)
        self.wait(3.5)
        self.play(FadeOut(p), corr.animate.set_value(0.08), reg.t.animate.set_value(0.08), run_time=0.6)
        p = phrase("une petite correction : un vrai missile à tête chercheuse")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(3.0)
