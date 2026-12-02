# Partie 1, étape « Tir » : le missile attend, visible, en (10, 10) ; Z le place sur le joueur
# avec une vitesse ; à chaque image mx augmente de vmx ; sorti à droite, il continue hors de vue.
# Seulement des valeurs, pas les lignes de l'étape.
#
#   capture.py anim anim/tir_repos.py LeTirAuRepos -o img/tir-repos.webp --fps 30
from manim import *
from commun import *

JX, JY = 20, 60


class LeTirAuRepos(Scene):
    def construct(self):
        ecran = Ecran(px=0.03, centre=LEFT * 1.4 + UP * 0.5)
        mx, my, vmx = ValueTracker(10), ValueTracker(10), ValueTracker(0)
        joueur = ecran.sprite("joueur", JX, JY, 2)
        missile = always_redraw(lambda: ecran.sprite_clippe("missile", int(mx.get_value()), int(my.get_value()), 2))
        point = always_redraw(lambda: origine(ecran.pos(mx.get_value(), my.get_value())).set_opacity(1 if mx.get_value() < W else 0))
        tags = always_redraw(lambda: VGroup(var(f"mx  = {int(mx.get_value()):>4}", C_MISSILE, 26),
                                            var(f"my  = {int(my.get_value()):>4}", C_MISSILE, 26),
                                            var(f"vmx = {int(vmx.get_value()):>4}", C_MISSILE, 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
                             .move_to(RIGHT * 4.6 + UP * 1.6))
        lien = always_redraw(lambda: fil(ecran.pos(mx.get_value(), my.get_value()), tags.get_left() + LEFT * 0.1)
                             .set_opacity(1 if mx.get_value() < W else 0))
        fleche = always_redraw(lambda: fleche_vitesse(ecran.pos(mx.get_value(), my.get_value() + 8), vmx.get_value(), 0, echelle=0.05)
                               .set_opacity(1 if vmx.get_value() != 0 and mx.get_value() < W else 0))
        touche = manette("Z").move_to(RIGHT * 3.7 + DOWN * 0.7)
        img = ValueTracker(0)
        cpt = Compteur("image", img.get_value, chiffres=2, couleur=LU).scale(0.7)
        cpt.shift(RIGHT * 5.5 + DOWN * 0.7 - cpt.fenetre.get_center())
        self.add(ecran.cadre, joueur, missile, point, touche)

        self.next_section("au repos : le missile attend en (10, 10)")
        p = phrase("le missile attend en haut à gauche : mx = 10, my = 10, et sa vitesse vaut 0")
        self.play(FadeIn(p), Indicate(point, color=CHANGE, scale_factor=2), run_time=0.8)
        c = bapteme(self, ["mx  =   10", "my  =   10", "vitesse missile x = 0"], ["mx  =   10", "my  =   10", "vmx =    0"], C_MISSILE, 26, RIGHT * 4.6 + UP * 1.6, buff=0.22)
        self.remove(c); self.add(tags, lien)
        self.wait(1.2)

        self.next_section("Z appuyée : la position du joueur, et une vitesse")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("Z appuyée : le missile prend la position du joueur, et une vitesse de 3")
        self.play(FadeIn(p), Transform(touche, manette("Z", True).move_to(touche)), run_time=0.2)
        self.play(mx.animate.set_value(JX), my.animate.set_value(JY), run_time=0.01)
        vmx.set_value(3); self.add(fleche)
        self.play(Transform(touche, manette("Z").move_to(touche)), run_time=0.15)
        self.wait(1.6)

        self.next_section("à chaque image, mx augmente de vmx")
        self.play(FadeOut(p), FadeIn(cpt), run_time=0.2)
        p = phrase("au ralenti : à chaque image, mx augmente de vmx. 20, puis 23, puis 26…")
        self.play(FadeIn(p), run_time=0.2)
        for k in range(4):
            self.play(mx.animate.set_value(mx.get_value() + 3), img.animate.set_value(k + 1), run_time=0.6)
            self.wait(0.3)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("à vitesse réelle : 60 images par seconde, il traverse l'écran")
        self.play(FadeIn(p), run_time=0.2)
        self.play(mx.animate.set_value(236), img.animate.set_value(76), run_time=1.6, rate_func=linear)

        self.next_section("sorti à droite : il continue, hors de vue")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("sorti à droite, mx continue d'augmenter : le missile n'est plus visible")
        self.play(FadeIn(p), mx.animate.set_value(320), img.animate.set_value(99), run_time=1.2, rate_func=linear)
        self.wait(1.8)
