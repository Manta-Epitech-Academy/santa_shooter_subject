# Partie 2, boîtes à outils circ (Ciel étoilé), rect (Munitions, Boss), line (Laser),
# print et .. (Score) : chaque appel, ses nombres, ce qu'il dessine. Un chapitre par fonction.
#
#   capture.py anim anim/dessin.py Dessin -o img/outil-dessin.webp --fps 30
from manim import *
from commun import *


class Dessin(Scene):
    """circ, rect, line, print : chaque appel, ses nombres, et ce qu'il dessine."""
    def construct(self):
        e = Ecran(px=0.032, centre=LEFT * 2.3 + UP * 0.4)
        self.add(e.cadre, e.axes())
        zone = RIGHT * 4.0 + UP * 2.2
        def montre(ligne, forme, extras, msg, section):
            self.next_section(section)
            l = code(ligne, 22, LU).move_to(zone)
            if l.width > 5.0: l.scale_to_fit_width(5.0)
            p = phrase(msg)
            self.play(FadeIn(l), FadeIn(p), run_time=0.4)
            self.play(Create(forme) if not isinstance(forme, Text) else FadeIn(forme), run_time=0.7)
            self.play(*[FadeIn(x) for x in extras], run_time=0.4); self.wait(1.8)
            self.play(FadeOut(l), FadeOut(p), *[FadeOut(x) for x in extras], run_time=0.3)
        d = Circle(radius=6 * e.px, fill_color=BLANC, fill_opacity=1, stroke_width=0).move_to(e.pos(60, 40))
        montre("circ(60, 40, 6, 12)", d, [origine(e.pos(60, 40), CHANGE), Line(e.pos(60, 40), e.pos(66, 40), color=CHANGE, stroke_width=3),
              texte("rayon 6", 18, CHANGE).next_to(d, UP, buff=0.08)],
               "circ(x, y, rayon, couleur) : un disque centré en (x, y)", "circ : un disque autour de (x, y)")
        r = Rectangle(width=40 * e.px, height=12 * e.px, fill_color=ORANGE, fill_opacity=1, stroke_width=0).move_to(e.pos(120, 36))
        montre("rect(100, 30, 40, 12, 3)", r, [origine(e.pos(100, 30), CHANGE), texte("largeur 40", 18, CHANGE).next_to(r, UP, buff=0.08),
              texte("hauteur 12", 18, CHANGE).next_to(r, RIGHT, buff=0.1)],
               "rect(x, y, largeur, hauteur, couleur) : un rectangle plein, son coin en haut à gauche en (x, y)", "rect : un rectangle depuis son coin")
        li = Line(e.pos(20, 100), e.pos(200, 100), color=CIEL, stroke_width=3)
        montre("line(20, 100, 200, 100, 11)", li, [origine(e.pos(20, 100), CHANGE), origine(e.pos(200, 100), CHANGE),
              texte("(20, 100)", 16, CHANGE).next_to(e.pos(20, 100), DOWN, buff=0.1), texte("(200, 100)", 16, CHANGE).next_to(e.pos(200, 100), DOWN, buff=0.1)],
               "line(x0, y0, x1, y1, couleur) : une ligne d'un point à l'autre", "line : d'un point à un autre")
        self.next_section('.. colle un texte et un nombre, print l\'écrit')
        p = phrase('"VIES: " .. vies : le texte et le nombre deviennent un seul texte')
        t1 = code('"VIES: "', 26, BLANC).move_to(zone + LEFT * 1.2); op = code("..", 26, CHANGE).next_to(t1, RIGHT, buff=0.2)
        t2 = code("vies", 26, CHANGE).next_to(op, RIGHT, buff=0.2)
        self.play(FadeIn(VGroup(t1, op, t2)), FadeIn(p), run_time=0.4); self.wait(0.6)
        t2b = code("3", 26, CHANGE).move_to(t2)
        self.play(Transform(t2, t2b), run_time=0.4); self.wait(0.4)
        joint = code('"VIES: 3"', 26, BLANC).move_to(zone)
        self.play(FadeTransform(VGroup(t1, op, t2), joint), run_time=0.6); self.wait(0.4)
        l = code('print("VIES: " .. vies, 10, 120, 12)', 20, LU).move_to(zone + DOWN * 0.8)
        if l.width > 5.0: l.scale_to_fit_width(5.0)
        ecrit = texte("VIES: 3", 20, BLANC)
        ecrit.move_to(e.pos(10, 120) + RIGHT * ecrit.width / 2 + DOWN * ecrit.height / 2)
        self.play(FadeOut(p), FadeIn(l), run_time=0.3)
        self.play(FadeIn(phrase("print(texte, x, y, couleur) : le texte écrit à l'écran, son coin en (x, y)")), FadeIn(origine(e.pos(10, 120), CHANGE)),
                  TransformFromCopy(joint, ecrit), run_time=0.8)
        self.wait(2.2)
