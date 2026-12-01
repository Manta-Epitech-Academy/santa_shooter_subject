# Partie 1, boîte à outils « == » et « and » (Missile prêt à être tiré) : = stocke, == compare ;
# and est vrai seulement si les deux côtés sont vrais. Exemple : le double saut d'un jeu de
# plateforme, `if btn(4) and sauts < 2 then` ; le troisième appui ne fait rien.
#
#   capture.py anim anim/et.py LeEt -o img/outil-et.webp --fps 30
from manim import *
from commun import *

# Un petit personnage de 8 × 8 pixels (0 transparent), indices de la palette du jeu.
PERSO = ["00044000",
         "00444400",
         "00044000",
         "03333330",
         "00333300",
         "00e00e00",
         "00e00e00",
         "0ff00ff0"]
SOL = 108                 # le haut du sol, en pixels du jeu
TAILLE = 3                # échelle du personnage
IMPULSION, GRAVITE = 4.0, 0.25


def lampe(etat, r=0.16):
    return Dot(radius=r, color=VRAI if etat else FAUX)


def personnage(ecran, x, y):
    g = VGroup()
    cote = ecran.px * TAILLE
    coin = ecran.pos(x, y)
    for r, ligne in enumerate(PERSO):
        for c, ch in enumerate(ligne):
            if ch != "0":
                g.add(Square(side_length=cote, fill_color=PALETTE[int(ch, 16)], fill_opacity=1, stroke_width=0)
                      .move_to(coin + RIGHT * (c + 0.5) * cote + DOWN * (r + 0.5) * cote))
    return g


class LeEt(Scene):
    def construct(self):
        # 1. = stocke, == compare.
        self.next_section("= stocke, == compare")
        def boite(v):
            return VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.12, stroke_color=CHANGE, fill_color=PANNEAU, fill_opacity=1),
                          code(str(v), 30, CHANGE))
        l1 = code("sauts = 0", 30).move_to(UP * 2 + LEFT * 3)
        b = boite(0).next_to(l1, RIGHT, buff=0.8)
        nb = texte("sauts", 20, DOUX).next_to(b, UP, buff=0.1)
        p = phrase("sauts = 0 : le = stocke 0 dans la boîte sauts")
        self.play(FadeIn(l1), FadeIn(b), FadeIn(nb), FadeIn(p), run_time=0.5); self.wait(1.6)
        l2 = code("sauts == 0", 30).move_to(UP * 0.6 + LEFT * 3)
        r2 = VGroup(lampe(True), texte("vrai", 22, VRAI)).arrange(RIGHT, buff=0.15).next_to(l2, RIGHT, buff=0.8)
        l3 = code("sauts == 2", 30).move_to(DOWN * 0.6 + LEFT * 3)
        r3 = VGroup(lampe(False), texte("faux", 22, FAUX)).arrange(RIGHT, buff=0.15).next_to(l3, RIGHT, buff=0.8)
        self.play(FadeOut(p), run_time=0.2)
        p = phrase("== compare : la réponse est vrai ou faux, la boîte ne change pas")
        self.play(FadeIn(p), FadeIn(l2), run_time=0.4); self.play(FadeIn(r2), run_time=0.3); self.wait(0.6)
        self.play(FadeIn(l3), run_time=0.4); self.play(FadeIn(r3), run_time=0.3); self.wait(1.6)
        self.play(*[FadeOut(m) for m in [l1, b, nb, l2, r2, l3, r3, p]], run_time=0.4)

        # 2. Le double saut.
        self.next_section("and : deux sauts, pas de troisième")
        ligne = code("if btn(4) and sauts < 2 then", 30).move_to(UP * 3.0)
        cote_a, cote_b = ligne[2:8], ligne[11:18]
        ecran = Ecran(px=0.026, centre=DOWN * 0.15)
        sol = Rectangle(width=W * ecran.px, height=(H - SOL) * ecran.px, fill_color=PALETTE[7], fill_opacity=1, stroke_width=0)\
            .align_to(ecran.cadre, DOWN).align_to(ecran.cadre, LEFT)
        etat = {"x": 30.0, "y": SOL - 8 * TAILLE, "vy": 0.0, "sauts": 0, "acc": 0.0}
        vitesse = ValueTracker(0.0)          # 0 : figé ; ralenti pendant l'explication, puis plus vite
        horloge = Mobject()
        def tic(m, dt):
            etat["acc"] += dt * 60 * vitesse.get_value()
            while etat["acc"] >= 1:
                etat["acc"] -= 1
                if etat["y"] < SOL - 8 * TAILLE or etat["vy"] < 0:
                    etat["x"] += 1.6          # il avance tant qu'il est en l'air
                etat["vy"] += GRAVITE
                etat["y"] += etat["vy"]
                if etat["y"] >= SOL - 8 * TAILLE:
                    etat["y"], etat["vy"], etat["sauts"] = SOL - 8 * TAILLE, 0.0, 0
        horloge.add_updater(tic)
        perso = always_redraw(lambda: personnage(ecran, etat["x"], etat["y"]))
        trace = Sillage(lambda: ecran.pos(etat["x"] + 4 * TAILLE, etat["y"] + 4 * TAILLE), couleur=ALERTE, epaisseur=3, longueur=400, saut=1.0, opacite=0.6)
        compteur = always_redraw(lambda: VGroup(
            RoundedRectangle(width=1.3, height=0.8, corner_radius=0.12, stroke_color=CHANGE, fill_color=PANNEAU, fill_opacity=1),
            code(str(etat["sauts"]), 30, CHANGE)).move_to(RIGHT * 5.4 + UP * 0.6))
        ncpt = texte("sauts", 20, DOUX).move_to(RIGHT * 5.4 + UP * 1.25)
        touche = manette("Z", False, 0.8).move_to(LEFT * 5.4 + UP * 0.6)
        self.add(horloge, ecran.cadre, sol, trace, perso, compteur, ncpt)
        self.play(FadeIn(ligne), FadeIn(touche), run_time=0.5)

        def appui():
            """Z est appuyée : rend (vrai côté b), et fait sauter si c'est vrai."""
            ok = etat["sauts"] < 2
            if ok:
                etat["vy"], etat["sauts"] = -IMPULSION, etat["sauts"] + 1
            return ok

        lampes = []
        def montrer(ok, msg=None, rt=0.25):
            for m in lampes: self.remove(m)
            lampes.clear()
            la = lampe(True).next_to(cote_a, DOWN, buff=0.25); lb = lampe(ok).next_to(cote_b, DOWN, buff=0.25)
            lampes.extend([la, lb])
            self.add(la, lb)
            if msg:
                self.play(FadeIn(msg), Transform(touche, manette("Z", True, 0.8).move_to(touche)), run_time=rt)
            else:
                self.play(Transform(touche, manette("Z", True, 0.8).move_to(touche)), run_time=rt)
            self.play(Transform(touche, manette("Z", False, 0.8).move_to(touche)), run_time=0.15)

        textes = ["au sol, sauts vaut 0 : 0 < 2 est vrai, il saute, sauts passe à 1",
                  "en l'air, sauts vaut 1 : 1 < 2 est vrai, deuxième saut, sauts passe à 2",
                  "sauts vaut 2 : 2 < 2 est faux, pas de troisième saut, il retombe"]
        p = None
        for k, t in enumerate(textes):
            if p is not None: self.play(FadeOut(p), run_time=0.15)
            ok = appui()
            p = phrase(t, VRAI if ok else FAUX)
            vitesse.set_value(0.3)
            montrer(ok, p)
            if ok:
                self.wait(16 / (60 * 0.3) - 0.4)       # jusqu'au sommet du saut
                vitesse.set_value(0); self.wait(1.6)    # figé le temps de lire
            else:
                self.wait(2.4)                          # il retombe jusqu'au sol
        self.play(FadeOut(p), run_time=0.15)
        p = phrase("au sol, sauts repart de 0 : le double saut est de nouveau possible")
        self.play(FadeIn(p), run_time=0.3); self.wait(1.4)

        # 3. En continu, sans pause.
        self.next_section("en continu : vrai, vrai, faux")
        self.play(FadeOut(p), *[FadeOut(m) for m in lampes], run_time=0.2)
        lampes.clear()
        p = phrase("Z, Z, Z : vrai, vrai, faux. Deux sauts, puis il retombe")
        etat["x"] = 30.0; trace.pts = []
        self.play(FadeIn(p), run_time=0.3)
        vitesse.set_value(0.6)
        rang = VGroup()
        for k in range(3):
            ok = appui()
            d = lampe(ok, 0.14)
            rang.add(d); rang.arrange(RIGHT, buff=0.25).next_to(touche, DOWN, buff=0.35)
            self.add(rang)
            montrer(ok, rt=0.1)
            self.wait(0.5)
        self.wait(1.8)
