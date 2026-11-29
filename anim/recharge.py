# Partie 2, carte « Tir plus rapide » : un temps de recharge compté en images.
# Z reste enfoncé ; une jauge sous le joueur se remplit au tir et se vide d'un
# cran par image ; tant qu'elle n'est pas vide, rien ne part. Un curseur
# « recharge » : 30, 10, puis 0, un missile à chaque image, la mauvaise valeur.
#
#   capture.py anim anim/recharge.py LaRecharge -o img/outil-recharge.webp --fps 30
from manim import *
from commun import *

JX, JY = 16, 60


class LaRecharge(Scene):
    def construct(self):
        ecran = Ecran(px=0.035, centre=UP * 1.0)
        recharge = ValueTracker(30)
        attente = ValueTracker(0)
        ralenti = ValueTracker(0.35)
        appui = ValueTracker(0)
        missiles = []                       # les x des missiles tirés
        etat = {"acc": 0.0}
        horloge = Mobject()

        def tic(m, dt):
            etat["acc"] += dt * 60 * ralenti.get_value()
            while etat["acc"] >= 1:
                etat["acc"] -= 1
                for i in range(len(missiles)):
                    missiles[i] += 3
                missiles[:] = [x for x in missiles if x < W + 8]
                if attente.get_value() > 0:
                    attente.set_value(attente.get_value() - 1)
                elif appui.get_value():
                    missiles.append(JX + 16)
                    attente.set_value(round(recharge.get_value()))
        horloge.add_updater(tic)

        joueur = ecran.sprite("joueur", JX, JY, 2)
        tirs = always_redraw(lambda: VGroup(*[ecran.sprite_clippe("missile", int(x), JY, 2) for x in missiles]) if missiles else VGroup())
        L = 3.0
        cadre_j = Rectangle(width=L, height=0.3, stroke_color=DOUX, stroke_width=2).next_to(ecran.cadre, DOWN, buff=0.45).align_to(ecran.cadre, LEFT)
        def jauge_f():
            r = recharge.get_value()
            f = 0 if r <= 0 else min(1, attente.get_value() / r)
            if f <= 0:
                return VGroup()
            return Rectangle(width=L * f, height=0.3, stroke_width=0, fill_color=CHANGE, fill_opacity=1).align_to(cadre_j, LEFT).align_to(cadre_j, DOWN)
        jauge = always_redraw(jauge_f)
        nom_j = texte("recharge en cours", 20, DOUX).next_to(cadre_j, RIGHT, buff=0.25)
        pret = always_redraw(lambda: (badge("prêt", VRAI) if attente.get_value() <= 0 else badge("attends", GRIS)).next_to(nom_j, RIGHT, buff=0.3))
        touche = always_redraw(lambda: manette("Z", bool(appui.get_value())).next_to(ecran.cadre, DOWN, buff=0.4).align_to(ecran.cadre, RIGHT))
        img = ValueTracker(0)
        self.add(horloge, ecran.cadre, joueur, tirs, cadre_j, jauge, nom_j, pret, touche)

        self.next_section("Z enfoncé : un tir, puis la recharge")
        p = phrase("Z reste enfoncé : un missile est tiré, puis la jauge se vide d'un cran par image")
        self.play(FadeIn(p), run_time=0.3)
        appui.set_value(1)
        self.wait(5.0)

        self.next_section("recharge : un seul nombre règle la cadence")
        self.play(FadeOut(p), run_time=0.2)
        reg = Reglage("recharge", 0, 40, 30, CHANGE).placer(DOWN * 2.75 + RIGHT * 0.2)
        p = phrase("recharge 10 : la jauge se vide plus vite, les tirs sont plus serrés")
        self.play(FadeIn(reg), FadeIn(p), run_time=0.4)
        self.play(recharge.animate.set_value(10), reg.t.animate.set_value(10), run_time=1.0)
        self.wait(4.0)

        self.next_section("à vitesse réelle")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("à vitesse réelle, 60 images par seconde")
        self.play(FadeIn(p), ralenti.animate.set_value(1), run_time=0.5)
        self.wait(3.0)

        self.next_section("recharge 0 : un missile à chaque image")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("recharge 0 : un missile à chaque image, les missiles forment un trait continu", FAUX)
        self.play(FadeIn(p), recharge.animate.set_value(0), reg.t.animate.set_value(0), run_time=0.6)
        self.wait(3.0)
        self.play(FadeOut(p), recharge.animate.set_value(15), reg.t.animate.set_value(15), run_time=0.6)
        p = phrase("un seul nombre règle la cadence de tir : ajuste-le pour que le jeu ne soit ni trop facile, ni trop dur")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(2.0)
        appui.set_value(0)
        self.wait(1.0)
