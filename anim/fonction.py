# Partie 1, boîte à outils « Une fonction » : une machine à hublot sur un
# tapis. 4 entre, l'engrenage « * 2 » tourne, 8 sort et s'affiche sur l'écran
# du jeu. 10 entre, 20 sort : le même calcul. Puis aire(largeur, hauteur) : deux paramètres,
# 3 et 4 entrent dans l'ordre, 12 sort. Puis la machine s'appelle
# check_collision : deux sprites entrent, le point passe au vert, la fonction renvoie true.
#
#   capture.py anim anim/fonction.py LaFonction -o img/outil-fonction.webp --fps 30
from manim import *
from commun import *


def engrenage(centre, rayon=0.5, dents=8, couleur=GRIS):
    g = VGroup(Circle(radius=rayon, stroke_color=couleur, stroke_width=6, fill_color=PANNEAU, fill_opacity=1).move_to(centre))
    for k in range(dents):
        a = k * TAU / dents
        g.add(Line(centre + rayon * np.array([np.cos(a), np.sin(a), 0]), centre + (rayon + 0.18) * np.array([np.cos(a), np.sin(a), 0]),
                   stroke_color=couleur, stroke_width=8))
    return g


class LaFonction(Scene):
    def construct(self):
        prog = bloc_code(["function double(n)", "  return n * 2", "end"], 26).to_edge(LEFT, buff=0.6).shift(UP * 2.0)
        self.play(FadeIn(prog), run_time=0.5)
        # Le tapis, la machine et son hublot.
        y = DOWN * 0.2
        tapis = Line(LEFT * 4.5 + y, RIGHT * 4.6 + y, stroke_color=GRIS, stroke_width=3)
        machine = RoundedRectangle(width=3.2, height=2.2, corner_radius=0.2, stroke_color=ALERTE, stroke_width=4, fill_color=PANNEAU, fill_opacity=1).move_to(y + UP * 0.9)
        hublot = Circle(radius=0.75, stroke_color=DOUX, stroke_width=3, fill_color=FOND, fill_opacity=1).move_to(machine.get_center() + RIGHT * 0.45)
        roue = engrenage(hublot.get_center(), rayon=0.42)
        fois = code("* 2", 22, ALERTE).move_to(hublot.get_center())
        nom = code("double", 26, ALERTE).next_to(machine, UP, buff=0.15)
        entree = Boite("n", "", couleur=CIEL, largeur=0.9, centre=machine.get_center() + LEFT * 0.95)
        self.play(FadeIn(tapis), FadeIn(machine), FadeIn(hublot), FadeIn(roue), FadeIn(fois), FadeIn(nom), run_time=0.6)
        entree.poser(self, run_time=0.3)
        # L'écran du jeu, au bout du tapis.
        ecran = Ecran(px=0.016, centre=RIGHT * 4.6 + DOWN * 2.2)
        self.play(FadeIn(ecran.cadre), run_time=0.3)
        sorties = []

        def appel(val, lent):
            r = 1.0 if lent else 0.55
            ligne = code(f"print(double({val}))", 24).next_to(prog, DOWN, buff=0.5).align_to(prog, LEFT)
            self.play(FadeIn(ligne), run_time=0.3 * r)
            jeton = VGroup(Circle(radius=0.32, fill_color=CIEL, fill_opacity=1, stroke_width=0), code(str(val), 24, FOND)).move_to(ligne[12:12 + len(str(val))].get_center())
            self.play(jeton.animate.move_to(tapis.get_start() + RIGHT * 0.5 + UP * 0.32), run_time=0.4 * r)
            self.play(jeton.animate.move_to(entree.cadre.get_center()), run_time=0.5 * r)
            entree.changer(self, val, run_time=0.2 * r)
            self.remove(jeton)
            s = surligne(prog[1], ALERTE)
            res = VGroup(Circle(radius=0.32, fill_color=ALERTE, fill_opacity=1, stroke_width=0), code(str(val * 2), 24, FOND)).move_to(hublot.get_center())
            self.play(Create(s), Rotate(roue, TAU, about_point=hublot.get_center()), FadeIn(res, scale=0.3), run_time=0.9 * r)
            self.play(res.animate.move_to(machine.get_right() + RIGHT * 0.6 + DOWN * 0.78), run_time=0.4 * r)
            self.play(res.animate.move_to(tapis.get_end() + LEFT * 0.3 + UP * 0.32), run_time=0.4 * r)
            affiche = code(str(val * 2), 20, BLANC).move_to(ecran.pos(40 + 50 * len(sorties), 20))
            self.play(FadeTransform(res, affiche), FadeOut(s), FadeOut(ligne), run_time=0.4 * r)
            sorties.append(affiche)
            entree.changer(self, "", run_time=0.15)

        self.next_section("une fonction : une machine avec un nom")
        p = phrase("function double(n) : une machine nommée double, avec une entrée n")
        self.play(FadeIn(p), run_time=0.3)
        self.wait(1.0)

        self.next_section("double(4) : 4 entre, 8 sort")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("double(4) : 4 entre, 8 sort")
        self.play(FadeIn(p), run_time=0.3)
        appel(4, True)
        self.wait(0.5)

        self.next_section("double(10) : le même calcul, réutilisé")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("double(10) : la même machine, 20 sort")
        self.play(FadeIn(p), run_time=0.3)
        appel(10, False)
        self.wait(0.5)

        self.next_section("plusieurs paramètres : aire(largeur, hauteur)")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("function aire(largeur, hauteur) : deux paramètres, séparés par une virgule")
        prog2 = bloc_code(["function aire(largeur, hauteur)", "  return largeur * hauteur", "end"], 22).move_to(prog, aligned_edge=UL).shift(UP * 0.55)
        nom_a = code("aire", 26, ALERTE).move_to(nom)
        fois_a = code("*", 30, ALERTE).move_to(fois)

        def petite(n, dy):
            c = RoundedRectangle(width=0.8, height=0.55, corner_radius=0.1, stroke_color=CIEL, stroke_width=3,
                                 fill_color=PANNEAU, fill_opacity=1).move_to(machine.get_center() + LEFT * 0.95 + UP * dy)
            return c, code(n, 16, CIEL).next_to(c, UP, buff=0.06)
        c1, n1 = petite("largeur", 0.38)
        c2, n2 = petite("hauteur", -0.62)
        self.play(FadeIn(p), FadeTransform(prog, prog2), FadeTransform(nom, nom_a), FadeTransform(fois, fois_a),
                  *[FadeOut(m) for m in entree.mobjects()], run_time=0.8)
        self.play(FadeIn(c1), FadeIn(n1), FadeIn(c2), FadeIn(n2), run_time=0.4)
        prog, nom, fois = prog2, nom_a, fois_a
        self.wait(0.8)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("aire(3, 4) : dans l'ordre, 3 entre dans largeur et 4 dans hauteur ; 12 sort")
        ligne = code("print(aire(3, 4))", 24).next_to(prog, DOWN, buff=0.5).align_to(prog, LEFT)
        self.play(FadeIn(p), FadeIn(ligne), run_time=0.3)
        j1 = VGroup(Circle(radius=0.28, fill_color=CIEL, fill_opacity=1, stroke_width=0), code("3", 22, FOND)).move_to(ligne[11].get_center())
        j2 = VGroup(Circle(radius=0.28, fill_color=CIEL, fill_opacity=1, stroke_width=0), code("4", 22, FOND)).move_to(ligne[13].get_center())
        self.play(j1.animate.move_to(tapis.get_start() + RIGHT * 0.5 + UP * 0.3), j2.animate.move_to(tapis.get_start() + RIGHT * 1.2 + UP * 0.3), run_time=0.6)
        self.play(j1.animate.move_to(c1.get_center()), run_time=0.5)
        self.play(j2.animate.move_to(c2.get_center()), run_time=0.5)
        s = surligne(prog[1], ALERTE)
        res = VGroup(Circle(radius=0.32, fill_color=ALERTE, fill_opacity=1, stroke_width=0), code("12", 22, FOND)).move_to(hublot.get_center())
        self.play(Create(s), Rotate(roue, TAU, about_point=hublot.get_center()), FadeIn(res, scale=0.3), run_time=0.9)
        self.play(res.animate.move_to(machine.get_right() + RIGHT * 0.6 + DOWN * 0.78), run_time=0.4)
        self.play(res.animate.move_to(tapis.get_end() + LEFT * 0.3 + UP * 0.32), run_time=0.4)
        affiche = code("12", 20, BLANC).move_to(ecran.pos(40 + 50 * len(sorties), 20))
        self.play(FadeTransform(res, affiche), FadeOut(s), FadeOut(ligne), FadeOut(j1), FadeOut(j2), run_time=0.4)
        sorties.append(affiche)
        self.wait(1.0)

        self.next_section("dans le jeu : check_collision renvoie true ou false")
        self.play(FadeOut(p), FadeOut(ecran.cadre), FadeOut(prog), *[FadeOut(x) for x in sorties], run_time=0.3)
        p = phrase("check_collision : les nombres des deux boîtes entrent, la fonction renvoie true ou false")
        nom2 = code("check_collision", 24, ALERTE).move_to(nom)
        lampe = Dot(radius=0.2, color=GRIS).move_to(machine.get_corner(UR) + LEFT * 0.35 + DOWN * 0.3)
        self.play(FadeIn(p), FadeTransform(nom, nom2), FadeTransform(fois, code("?", 22, ALERTE).move_to(fois)), FadeIn(lampe), run_time=0.6)
        a = sprite("joueur", 0.05, 1, tapis.get_start() + RIGHT * 0.3 + UP * 0.5)
        b = sprite("ennemi", 0.05, 1, tapis.get_start() + RIGHT * 0.9 + UP * 0.5)
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.play(FadeTransform(n1, code("boîte a", 16, CIEL).move_to(n1)), FadeTransform(n2, code("boîte b", 16, CIEL).move_to(n2)), run_time=0.3)
        self.play(a.animate.move_to(c1.get_center()), b.animate.move_to(c2.get_center()), run_time=0.6)
        self.play(Rotate(roue, TAU, about_point=hublot.get_center()), lampe.animate.set_color(VERT), run_time=0.8)
        vrai = code("true", 24, VERT).next_to(lampe, RIGHT, buff=0.2)
        self.play(FadeIn(vrai), run_time=0.3)
        self.wait(1.2)
