# Partie 1, « Ennemi contre joueur » (étape de modelage) : la formule de collision AABB.
# Deux boîtes avec leurs nombres ; sur X puis sur Y, deux comparaisons chiffrées ; les nombres
# deviennent des noms (ax, aw, bx…) ; les quatre comparaisons, reliées par and, font la formule ;
# l'ennemi s'écarte : une comparaison devient fausse, plus de collision.
#
#   capture.py anim anim/aabb.py LaFormule -o img/collision-formule.webp --fps 30
from manim import *
from commun import *

PX = 0.16
COIN = LEFT * 6.2 + UP * 2.6
AX, AY = 10, 6
BY = 10


def pos(x, y):
    return COIN + RIGHT * x * PX + DOWN * y * PX


def ligne(t, taille=28):
    """Une ligne de code : les noms de a dans la couleur du joueur, ceux de b dans celle de l'ennemi."""
    t2c = {}
    for n in ("ax", "ay", "aw", "ah"):
        t2c[n] = C_JOUEUR
    for n in ("bx", "by", "bw", "bh"):
        t2c[n] = C_ENNEMI
    return Text(t, font="DejaVu Sans Mono", font_size=taille, color=BLANC, t2c=t2c)


def lampe(ok, r=0.13):
    return Dot(radius=r, color=VRAI if ok else FAUX)


class LaFormule(Scene):
    def construct(self):
        bx = ValueTracker(15)
        a = sprite("joueur", PX, 1, pos(AX, AY))
        a_boite = Rectangle(width=8 * PX, height=8 * PX, stroke_color=C_JOUEUR, stroke_width=3).move_to(pos(AX + 4, AY + 4))
        b = always_redraw(lambda: sprite("ennemi", PX, 1, pos(bx.get_value(), BY)))
        b_boite = always_redraw(lambda: Rectangle(width=8 * PX, height=8 * PX, stroke_color=C_ENNEMI, stroke_width=3).move_to(pos(bx.get_value() + 4, BY + 4)))
        a_orig = origine(pos(AX, AY), couleur=C_JOUEUR, rayon=0.07)
        b_orig = always_redraw(lambda: origine(pos(bx.get_value(), BY), couleur=C_ENNEMI, rayon=0.07))
        self.add(a, a_boite, b, b_boite, a_orig, b_orig)

        # Les nombres de chaque boîte, posés à côté.
        na = VGroup(ligne("x = 10", 24), ligne("y = 6", 24), ligne("largeur 8", 24), ligne("hauteur 8", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(pos(0, 22), DOWN, buff=0.1).align_to(pos(0, 0), LEFT)
        for m in na: m.set_color(C_JOUEUR)
        nb = VGroup(ligne("x = 15", 24), ligne("y = 10", 24), ligne("largeur 8", 24), ligne("hauteur 8", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(na, RIGHT, buff=1.0).align_to(na, UP)
        for m in nb: m.set_color(C_ENNEMI)
        ta = texte("a : le bonnet", 20, DOUX).next_to(na, UP, buff=0.15).align_to(na, LEFT)
        tb = texte("b : l'ennemi", 20, DOUX).next_to(nb, UP, buff=0.15).align_to(nb, LEFT)

        self.next_section("deux boîtes, et leurs nombres")
        p = phrase("deux boîtes de 8 × 8 : a est en (10, 6), b en (15, 10)")
        self.play(FadeIn(p), FadeIn(na), FadeIn(nb), FadeIn(ta), FadeIn(tb), run_time=0.6); self.wait(1.6)

        # Les comparaisons chiffrées, à droite.
        X0 = RIGHT * 2.6 + UP * 2.4
        chiffres = ["10 < 15 + 8", "10 + 8 > 15", "6 < 10 + 8", "6 + 8 > 10"]
        noms = ["ax < bx + bw", "ax + aw > bx", "ay < by + bh", "ay + ah > by"]
        lignes = [ligne(t) for t in chiffres]
        for k, l in enumerate(lignes):
            l.move_to(X0 + DOWN * k * 0.75 + RIGHT * l.width / 2)
        lampes = [lampe(True).move_to([X0[0] + 4.2, l.get_y(), 0]) for l in lignes]
        tx = texte("sur X", 20, DOUX).next_to(VGroup(*lignes[:2]), LEFT, buff=0.4)
        ty = texte("sur Y", 20, DOUX).next_to(VGroup(*lignes[2:]), LEFT, buff=0.4)

        self.next_section("sur X : le début de a avant la fin de b, la fin de a après le début de b")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("sur X : 10 est avant 15 + 8, et 10 + 8 est après 15 : les deux segments se chevauchent")
        self.play(FadeIn(p), FadeIn(tx), FadeIn(lignes[0]), run_time=0.4); self.play(FadeIn(lampes[0]), run_time=0.25)
        self.play(FadeIn(lignes[1]), run_time=0.4); self.play(FadeIn(lampes[1]), run_time=0.25); self.wait(1.2)

        self.next_section("sur Y : les deux mêmes comparaisons")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("sur Y, la même chose avec les y et les hauteurs")
        self.play(FadeIn(p), FadeIn(ty), FadeIn(lignes[2]), run_time=0.4); self.play(FadeIn(lampes[2]), run_time=0.25)
        self.play(FadeIn(lignes[3]), run_time=0.4); self.play(FadeIn(lampes[3]), run_time=0.25); self.wait(1.2)

        self.next_section("les nombres deviennent des noms")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("les nombres deviennent des noms : ax, ay, aw, ah pour a ; bx, by, bw, bh pour b")
        na2 = VGroup(ligne("ax = 10", 24), ligne("ay = 6", 24), ligne("aw = 8", 24), ligne("ah = 8", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(na, aligned_edge=UL)
        nb2 = VGroup(ligne("bx = 15", 24), ligne("by = 10", 24), ligne("bw = 8", 24), ligne("bh = 8", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(nb, aligned_edge=UL)
        nouv = [ligne(t) for t in noms]
        for l, n in zip(lignes, nouv):
            n.move_to([X0[0] + n.width / 2, l.get_y(), 0])
        self.play(FadeIn(p), FadeTransform(na, na2), FadeTransform(nb, nb2), run_time=0.8)
        self.play(*[FadeTransform(l, n) for l, n in zip(lignes, nouv)], run_time=1.0)
        self.wait(1.4)

        self.next_section("les quatre, reliées par and : la formule")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("les quatre vraies en même temps, reliées par and : c'est la formule de collision")
        formule = VGroup(ligne("if ax < bx + bw and ax + aw > bx and", 26),
                         ligne("   ay < by + bh and ay + ah > by then", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(DOWN * 1.9 + RIGHT * 2.9)
        self.play(FadeIn(p), *[FadeOut(l) for l in lampes], FadeOut(tx), FadeOut(ty), run_time=0.3)
        self.play(*[FadeTransform(n, formule) for n in nouv], run_time=1.2)
        verdict = always_redraw(lambda: VGroup(texte("collision :", 24, DOUX), texte("oui" if bx.get_value() < AX + 8 else "non", 24,
                                                                                    VRAI if bx.get_value() < AX + 8 else FAUX)).arrange(RIGHT, buff=0.15).next_to(formule, UP, buff=0.35).align_to(formule, RIGHT))
        self.play(FadeIn(verdict), run_time=0.3); self.wait(1.2)

        self.next_section("b s'écarte : une comparaison devient fausse")
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("b s'écarte jusqu'à bx = 20 : ax + aw > bx devient faux, plus de collision")
        bx_lbl = always_redraw(lambda: ligne(f"bx = {int(bx.get_value())}", 24).move_to(nb2[0], aligned_edge=LEFT))
        self.remove(nb2[0]); self.add(bx_lbl)
        terme = formule[0][13:21]          # « ax + aw > bx » : les lettres, sans les espaces
        self.play(FadeIn(p), bx.animate.set_value(20), run_time=1.6)
        self.play(terme.animate.set_color(FAUX), run_time=0.3)
        self.wait(2.0)
