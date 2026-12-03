# Le jeu de base

Un joueur qui bouge et qui tire, des ennemis à toucher. Les étapes se font dans l'ordre : ses outils, un objectif, l'image à obtenir.

# Démarrer

## Découvrir TIC-80
<!-- ws: {type: exercise, id: intro-tic80, validation: quiz, points: 150} -->

TIC-80 est une console de jeu virtuelle : un écran de 240 × 136 pixels, une manette, et un éditeur pour écrire le jeu en Lua. Dans cette étape, tu lances un jeu, tu changes une ligne de son code, et tu réponds à deux questions.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **La fenêtre TIC-80** a deux zones : à gauche le jeu et sa console, à droite l'éditeur de code.
>
> ![Le bouton Ouvrir TIC-80, encadré, ouvre la fenêtre à côté du sujet : à gauche le jeu avec sa console, encadrée, à droite l'éditeur de code.](img/tic80-fenetre.png)

> 🧰 **La console** est la zone du jeu quand aucun jeu ne tourne. Clique dedans, tape `run` puis Entrée : le jeu se lance.

> 🧰 **Le menu de TIC-80** : pendant le jeu, appuie sur <kbd>Échap</kbd>. Les flèches choisissent une ligne, <kbd>Z</kbd> la valide.
>
> | ligne du menu | effet |
> |---|---|
> | RESTART GAME | relance le jeu, avec ton code tel qu'il est dans l'éditeur |
> | OPEN STUDIO | ouvre le studio : sprites, carte, sons, musique. <kbd>Échap</kbd> y ramène à la console, puis `run` |

> 🧰 **Un jeu, c'est une boucle.** TIC-80 appelle ta fonction `TIC` 60 fois par seconde : à chaque appel, le jeu change ses nombres, efface l'écran, puis dessine.
>
> ![La boucle de jeu, avec le personnage du jeu d'exemple, x en bleu comme lui. x = 0 s'exécute une fois. Puis TIC tourne : x = 0 + 1 donne x = 1, cls vide l'écran, spr dessine le personnage à la position x. Tour après tour, de plus en plus vite : le personnage avance d'un pixel par image.](img/intro-boucle.webp)
> <!-- ws:anim {src: img/intro-boucle.webm, chapters: img/intro-boucle.vtt} -->
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** lancer le jeu d'exemple, puis changer son texte.

1. Clique sur **Ouvrir TIC-80** : la fenêtre s'ouvre à côté des instructions.
   <!-- ws:cue runtime -->
2. Clique dans la console, tape `run` puis Entrée. Le jeu d'exemple démarre : les flèches déplacent le personnage.

   ![Dans la console, run puis Entrée : le jeu d'exemple démarre, le personnage se déplace avec les flèches et le texte HELLO WORLD! est affiché.](img/intro-run.gif)

3. Appuie sur <kbd>Échap</kbd> : le menu de TIC-80 s'ouvre.
4. Dans l'éditeur, trouve la ligne avec `"HELLO WORLD!"` et remplace ce texte par `"JOYEUX NOEL"`. Dans le menu, choisis RESTART GAME : JOYEUX NOEL s'affiche.

**C'est réussi si :** JOYEUX NOEL s'affiche dans le jeu, et tu as répondu aux deux questions.

<!-- ws: {type: quiz, id: intro-tic80-1, title: "La boucle de jeu", kind: single} -->
> Dans le jeu d'exemple, `x=96` est écrit hors de `TIC()`, et `if btn(3) then x=x+1 end` dedans. Tu gardes la flèche droite enfoncée une seconde : de combien de pixels le personnage avance-t-il ?
- A. 1 pixel
- B. 60 pixels
- C. 96 pixels

<!-- ws: {type: quiz, id: intro-tic80-2, title: "Changer le code", kind: single} -->
> Tu as remplacé « HELLO WORLD! » par « JOYEUX NOEL » dans l'éditeur, mais le jeu affiche toujours HELLO WORLD!. Que manque-t-il ?
- A. Relancer le jeu : Échap, puis RESTART GAME
- B. Redessiner le texte dans le studio
- C. Attendre 60 images

# Le joueur

## Sprite
<!-- ws: {type: exercise, id: mouvement-joueur-sprite, points: 250} -->
<!-- étape de modelage : le squelette et la ligne spr sont donnés volontairement -->

Un sprite, c'est un dessin de 8 pixels sur 8. Le tien : le bonnet du Père Noël.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **Le studio** : lance le jeu, appuie sur <kbd>Échap</kbd>, puis choisis OPEN STUDIO. Choisis la case 0, dessine pixel par pixel.
>
> ![Pendant le jeu, Échap ouvre le menu de TIC-80. La flèche du bas descend jusqu'à OPEN STUDIO, Z l'ouvre : l'éditeur de sprites s'affiche.](img/sprite-studio.gif)
>
> ![On choisit la case #0, puis on dessine le sprite pixel par pixel : d'abord le blanc, ensuite le rouge.](img/sprite-dessin.gif)

> 🧰 **L'écran** fait 240 pixels sur 136. Le point (0, 0) est en haut à gauche.
>
> ![L'écran de TIC-80. Le point 0 est en haut à gauche. X augmente vers la droite, Y augmente vers le bas. Les pointillés montrent la position X et la position Y du joueur.](img/ecran-axes.png)

> 🧰 **Un programme TIC-80** a trois zones. Efface le code du jeu d'exemple et pars de ce squelette :
>
> ```lua
> -- au démarrage : les variables, écrites une seule fois
>
> function TIC()
>   -- mettre à jour : ce qui change à chaque image
>   cls(0)
>   -- dessiner : spr, print, après cls
> end
> ```
>
> Toutes les étapes suivantes ajoutent du code dans l'une de ces trois zones.

> 🧰 **`spr(id, x, y, transparence)`** dessine le sprite de la case `id` à la position `x`, `y`. Le 4ᵉ paramètre est la couleur à rendre invisible : 0, le noir.
>
> ```lua
> spr(0, 20, 100, 0)   -- le sprite de la case 0, en x = 20 et y = 100, sans le noir
> ```
>
> ![Dans la palette, la couleur encadrée est le noir, la couleur numéro 0. C'est elle qui devient transparente.](img/sprite-palette-transparence.png)
>
> Doc TIC-80 (en anglais) : [`spr`](https://github.com/nesbox/TIC-80/wiki/spr#parameters), [`cls`](https://github.com/nesbox/TIC-80/wiki/cls#description)
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** le squelette à la place du jeu d'exemple, et ton bonnet dans le jeu, sans le carré noir autour.

![Le sprite du joueur dans le jeu (agrandi à droite). Les pixels noirs autour du bonnet sont encore visibles.](img/sprite-ecran-sans-transparence.png)

![Le même sprite avec la transparence : il ne reste que le bonnet.](img/sprite-ecran-avec-transparence.png)

**C'est réussi si :** le bonnet est seul sur le fond, comme sur la deuxième image.

## Contrôles
<!-- ws: {type: exercise, id: mouvement-joueur-input, points: 350} -->

Le bonnet s'affiche. Maintenant, il bouge avec les flèches.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **Une variable** stocke une valeur. Crée-la en haut du code, hors de `function TIC()` : dans `TIC()`, elle serait remise à sa valeur de départ 60 fois par seconde.
>
> ```lua
> vies = 3
> print(vies)   --> 3
> ```
>
> ![player x devient x, en rouge comme le bonnet. x = 20 : la boîte x contient 20, et le jeu dessine le bonnet à 20. x = 120 : le bonnet est à 120. Écrite dans TIC(), la ligne x = 20 s'exécute à chaque tour : x est remis à 20, le bonnet n'avance pas malgré l'appui sur le bouton. Hors de TIC(), la boîte est initialisée une seule fois et le bonnet avance.](img/outil-variable.webp)
> <!-- ws:anim {src: img/outil-variable.webm, chapters: img/outil-variable.vtt} -->
>
> Doc Lua (en anglais) : [les variables](https://www.lua.org/manual/5.3/manual.html#3.2)

> 🧰 **Incrémenter** : Lua calcule la droite du `=`, puis stocke le résultat à gauche.
>
> ```lua
> compteur = 0
> compteur = compteur + 1   --> 1
> compteur = compteur - 1   --> 0
> ```
>
> ![Le bonnet porte son nombre x, player x qui devient x, en rouge : sa position, 20, avec un point à son origine. x = x + 1 : x prend 1 de plus, le bonnet avance d'un pixel sur une loupe où chaque pixel se voit. Encore : 22, 23, 24. La loupe se referme sur l'écran : x continue, 60 fois par seconde, avec un compteur d'images.](img/outil-incrementer.webp)
> <!-- ws:anim {src: img/outil-incrementer.webm, chapters: img/outil-incrementer.vtt} -->
>
> Doc Lua (en anglais) : [l'affectation](https://www.lua.org/manual/5.3/manual.html#3.3.3), [`+` et `-`](https://www.lua.org/manual/5.3/manual.html#3.4.1)

> 🧰 **`btn(numéro)`** est vrai tant que la touche est enfoncée.
>
> | Numéro | Touche |
> |---|---|
> | 0 | flèche haut |
> | 1 | flèche bas |
> | 2 | flèche gauche |
> | 3 | flèche droite |
> | 4 | Z |
> | 5 | X |
>
> Doc TIC-80 (en anglais) : [`btn`](https://github.com/nesbox/TIC-80/wiki/btn#parameters)

> 🧰 **`if`** : le bloc s'exécute seulement si la condition est vraie. Chaque `if` se ferme par `end`.
>
> ```lua
> temperature = 35
> if temperature > 30 then
>   print("il fait chaud")
> end
> ```
>
> ![Trois panneaux. À gauche la touche flèche droite. Au milieu la question btn(3) ? avec deux branches : vrai, le bonnet avance ; faux, rien. À droite l'écran. Touche relâchée : la branche faux s'allume, le bonnet ne bouge pas. Touche appuyée : la branche vrai s'allume, le bonnet avance. 60 fois par seconde, la question est posée.](img/outil-if.webp)
> <!-- ws:anim {src: img/outil-if.webm, chapters: img/outil-if.vtt} -->
>
> Doc Lua (en anglais) : [`if`](https://www.lua.org/manual/5.3/manual.html#3.3.4), [les comparaisons](https://www.lua.org/manual/5.3/manual.html#3.4.4)
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** deux variables <var class="joueur">x</var> et <var class="joueur">y</var>, changées par les flèches, utilisées par `spr`.

🔤 <var class="joueur">x</var>, <var class="joueur">y</var> : variables qui représentent la position du joueur.

![Le joueur se déplace avec les flèches du clavier. La manette sous le jeu allume les touches au moment où elles sont appuyées.](img/input-deplacement.gif)

**C'est réussi si :** le bonnet avance tant que la flèche est enfoncée, dans les quatre directions.

## Rester dans les limites de l'écran
<!-- ws: {type: exercise, id: mouvement-joueur-limites, points: 200} -->

Trop loin, le bonnet sort de l'écran. Il doit s'arrêter contre les bords.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **L'écran**, rappel : (0, 0) en haut à gauche, x augmente vers la droite, y augmente vers le bas. Voir l'étape Sprite.

> 🧰 **Les quatre bords** : `x` et `y` sont le coin en haut à gauche d'un sprite de 8 pixels.
>
> ![Les quatre bords, avec player x et player y qui deviennent x et y, en rouge, collés au bonnet. À gauche, x vaut 0. En haut, y vaut 0. À droite, avec x = 240 le sprite est déjà sorti : une loupe montre ses 8 pixels, son bord droit est x + 8, il touche quand x + 8 vaut 240. En bas, pareil avec y + 8 et 136. Quatre bords, quatre conditions.](img/limites-bords.webp)
> <!-- ws:anim {src: img/limites-bords.webm, chapters: img/limites-bords.vtt} -->
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** quatre conditions, une par bord.

![Avant : sans conditions, le joueur sort de l'écran et on ne le voit plus.](img/limites-avant.gif)

![Après : avec les conditions, le joueur s'arrête contre les bords de l'écran.](img/limites-apres.gif)

**C'est réussi si :** le bonnet reste entièrement visible, flèche enfoncée ou pas.

# Le missile

## Sprite
<!-- ws: {type: exercise, id: bullet-sprite, points: 100} -->

Le joueur va tirer des missiles. D'abord, le missile s'affiche à l'écran.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 Les outils de cette étape : le studio, `spr`, une variable. Tu les as déjà.
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** un missile dessiné dans une autre case, affiché en (10, 10) par deux variables <var class="missile">mx</var> et <var class="missile">my</var>.

🔤 <var class="missile">mx</var>, <var class="missile">my</var> : variables qui représentent la position du missile.

![Le bonnet et le missile affichés en même temps, le missile en haut à gauche, en (10, 10).](img/missile-position.png)

**C'est réussi si :** missile et bonnet sont visibles en même temps.

## Tir
<!-- ws: {type: exercise, id: bullet-input, points: 300} -->

Un appui sur le bouton de tir lance le missile tout droit, depuis le joueur.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **Le vecteur vitesse** : de combien la position change à chaque image. Une variable, ajoutée à la position à chaque tour de `TIC`.
>
> ```lua
> position = 0
> vitesse = 3
> position = position + vitesse   --> 3
> position = position + vitesse   --> 6
> ```
>
> | `vitesse` | La position... |
> |---|---|
> | `1` | augmente doucement |
> | `5` | augmente vite |
> | `-2` | diminue |
> | `0` | ne change pas |
>
> ![Trois chapitres. Au ralenti, avec une vitesse de +24 pour bien voir : à chaque image, mx augmente de 24, 8 puis 32 puis 56, avec un compteur d'images. Quatre missiles, leur vitesse écrite à gauche : avec 0 le missile ne bouge pas, avec -2 il recule, plus la flèche est longue, plus il va vite. Une vitesse de +2 sur x et de +1 sur y : l'objet avance en diagonale.](img/vitesse-vecteur.webp)
> <!-- ws:anim {src: img/vitesse-vecteur.webm, chapters: img/vitesse-vecteur.vtt} -->

> 🧰 **Le tir, image par image** : au repos, le missile attend là où l'étape d'avant l'a placé. Au tir, il prend la position du joueur et une vitesse ; ensuite, à chaque image, sa position augmente de sa vitesse.
>
> ![Le missile attend en haut à gauche : mx = 10, my = 10, et sa vitesse vaut 0. Z appuyée : il prend la position du joueur, mx = 20 et my = 60, et une vitesse de 3. Au ralenti, à chaque image, mx augmente de vmx : 20, 23, 26, avec un compteur d'images. À vitesse réelle, il traverse l'écran ; sorti à droite, mx continue d'augmenter et le missile n'est plus visible.](img/tir-repos.webp)
> <!-- ws:anim {src: img/tir-repos.webm, chapters: img/tir-repos.vtt} -->
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** une vitesse <var class="missile">vmx</var>. Au tir, le missile prend la position du joueur et une vitesse ; à chaque image, il avance.

🔤 <var class="missile">vmx</var> : variable qui représente la vitesse du missile en x (horizontale).

![Le missile attend en haut à gauche, là où l'étape d'avant l'a placé. Appui sur Z : il part de la position du joueur et traverse l'écran vers la droite. La manette sous le jeu allume le bouton au moment de l'appui.](img/tir-premier.gif)

**C'est réussi si :** le missile part du bonnet et traverse l'écran sans dévier.

## Missile prêt à être tiré
<!-- ws: {type: exercise, id: bullet-logique, points: 300} -->

Si tu appuies plusieurs fois sur le bouton, le missile est replacé devant le joueur alors qu'il est déjà tiré. Et une fois sorti de l'écran, il n'est jamais remis prêt à être tiré.

![Le problème : à chaque appui sur le bouton de tir, le missile est replacé devant le joueur, même s'il est déjà tiré.](img/tir-spam-avant.gif)

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **`==`** compare deux valeurs. `=` stocke : `if sauts = 0 then` est une erreur.
>
> ```lua
> sauts = 0
> print(sauts == 0)   --> true
> print(sauts == 2)   --> false
> ```
>
> Doc Lua (en anglais) : [les comparaisons](https://www.lua.org/manual/5.3/manual.html#3.4.4)

> 🧰 **`and`** : vrai seulement si les deux conditions sont vraies.
>
> ```lua
> age = 15
> billet = true
> print(age >= 12 and billet)   --> true
> billet = false
> print(age >= 12 and billet)   --> false
> ```
>
> Doc Lua (en anglais) : [`and`, `or`, `not`](https://www.lua.org/manual/5.3/manual.html#3.4.5)
>
> ![sauts = 0 : le = stocke 0 dans la boîte sauts. sauts == 0 compare : vrai ; sauts == 2 : faux, la boîte ne change pas. Puis if btn(4) and sauts < 2 then, avec un petit personnage qui saute : au sol, sauts vaut 0, Z appuyée, les deux côtés vrais, il saute et sauts passe à 1 ; en l'air, sauts vaut 1, deuxième saut, sauts passe à 2 ; sauts vaut 2, 2 < 2 est faux, pas de troisième saut, il retombe et sauts repart de 0. Puis en continu : Z, Z, Z, vrai, vrai, faux.](img/outil-et.webp)
> <!-- ws:anim {src: img/outil-et.webm, chapters: img/outil-et.vtt} -->

> 🧰 **Un seul missile, deux états : prêt à être tiré, tiré.** Sa vitesse dit dans lequel il est.
>
> ![Un seul missile, deux états. Ses trois nombres, en bleu : missile x, missile y, vitesse missile x deviennent mx, my, vmx. Prêt à être tiré : hors de l'écran, vitesse 0, les nombres posés à côté. Appui sur Z : tiré depuis le joueur, vmx = 3, les nombres sont rangés sur le côté, reliés par un fil. Au ralenti, à chaque image vmx s'ajoute à mx, avec un compteur d'images. Sorti à droite : remis hors de l'écran, prêt à être tiré. Puis un curseur vmx : à 0 le missile ne part pas, à 8 il va plus vite, à -3 il recule.](img/tir-cycle.webp)
> <!-- ws:anim {src: img/tir-cycle.webm, chapters: img/tir-cycle.vtt} -->
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** le missile est tiré seulement s'il est prêt à être tiré. Sorti à droite, il est remis en (-10, -10), vitesse 0 : prêt à être tiré.

![Avec la nouvelle condition : le missile part une seule fois, les appuis suivants ne font plus rien.](img/tir-spam-apres.gif)

![Zoom sur le coin en haut à gauche de l'écran. Le missile est en (-10, -10), dans la zone sombre : il est en dehors de l'écran et le joueur ne le voit pas.](img/missile-hors-ecran.png)

**C'est réussi si :** jamais deux missiles en même temps, et toujours un tir possible après la sortie.

# L'ennemi

## Sprite
<!-- ws: {type: exercise, id: enemy-sprite, points: 100} -->

Un ennemi, immobile pour l'instant.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **Le studio**, comme pour ton bonnet : <kbd>Échap</kbd>, puis OPEN STUDIO.
>
> ![Depuis le jeu qui tourne : la touche Échap (à gauche de la manette) ouvre le menu de TIC-80, la flèche du bas descend jusqu'à OPEN STUDIO, le bouton A l'ouvre. On choisit ensuite une case libre et on dessine l'ennemi pixel par pixel : d'abord le vert, ensuite les deux yeux rouges.](img/ennemi-dessin.gif)
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** ton ennemi, dans une case libre, affiché quelque part sur l'écran.

![Le joueur et l'ennemi affichés en même temps à l'écran.](img/ennemi-ecran.png)

**C'est réussi si :** bonnet, missile et ennemi sont tous les trois à l'écran.

## Mouvement
<!-- ws: {type: exercise, id: enemy-mouvement, points: 250} -->

L'ennemi avance tout seul vers la gauche. Sorti à gauche, il est replacé à droite, à une hauteur au hasard.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **`math.random(min, max)`** : un nombre entier au hasard, entre `min` et `max`. Nouveau à chaque appel.
>
> ```lua
> de = math.random(1, 6)
> print(de)   --> 4 (ou 1, 2, 3, 5, 6 : comme un dé)
> ```
>
> ![math.random(1, 6) : une roue de loterie, trois tours, trois nombres : 4, 1, 6. Puis math.random(0, 128), une roue graduée de 0 à 128 avec un repère entre 128 et 0 : elle tombe sur 101. 101 devient enemy y, puis ey, en vert comme l'ennemi : sa hauteur. enemy x, ex, vaut 232. L'ennemi avance vers la gauche : ex baisse, ey reste 101.](img/outil-random.webp)
> <!-- ws:anim {src: img/outil-random.webm, chapters: img/outil-random.vtt} -->
>
> Doc Lua (en anglais) : [`math.random`](https://www.lua.org/manual/5.3/manual.html#pdf-math.random)

> 🧰 **Une vitesse négative** va vers la gauche : le missile à `-2` de l'étape Le missile recule.
>
> ```lua
> x = 100
> vitesse = -2
> x = x + vitesse   --> 98
> ```
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** <var class="ennemi">ex</var>, <var class="ennemi">ey</var>, <var class="ennemi">vex</var>. Il commence un peu à droite de l'écran, à un <var class="ennemi">ey</var> aléatoire, et y est replacé quand il sort à gauche.

🔤 <var class="ennemi">ex</var>, <var class="ennemi">ey</var> : variables qui représentent la position de l'ennemi. <var class="ennemi">vex</var> : sa vitesse en x (horizontale).

![L'ennemi traverse l'écran de droite à gauche. À chaque nouveau passage, sa hauteur est choisie au hasard.](img/ennemi-mouvement.gif)

**C'est réussi si :** après chaque sortie, l'ennemi est replacé à droite, à une hauteur tirée au hasard.

# Collision

## Ennemi contre joueur
<!-- ws: {type: exercise, id: collision-enemy-player, points: 500} -->
<!-- étape de modelage : la formule de collision (AABB) est donnée volontairement ; « Missile contre ennemi » est la mise en pratique -->

L'ennemi passe sur le bonnet sans que rien n'arrive. Quand ils se touchent, les deux sont replacés à leur position de départ.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **La boîte de collision** d'un sprite va de `x` à `x + 8` et de `y` à `y + 8`.
>
> ![Un sprite agrandi : il fait 8 pixels de large et 8 pixels de haut. Le cadre blanc est sa boîte de collision.](img/collision-dimensions.png)
>
> ![La boîte du sprite va de X à X + largeur sur l'axe horizontal, et de Y à Y + hauteur sur l'axe vertical.](img/collision-boite-position.png)

> 🧰 **Deux boîtes se touchent** quand elles se chevauchent sur X et sur Y. Quelles comparaisons sont vraies de 10–18 contre 15–23, et fausses contre 20–28 ?
>
> ![Deux boîtes, de x à x + 8 et de y à y + 8. Sur l'axe X, le segment du joueur va de 10 à 18, celui de l'ennemi de 15 à 23 : le verdict axe X : oui est écrit sur l'axe. L'ennemi glisse jusqu'à 20 à 28 : axe X : non. Sur l'axe Y, la même question. Oui sur X mais non sur Y : pas de collision. Non sur X, oui sur Y : pas de collision. Oui sur les deux axes : collision.](img/collision-deux-axes.webp)
> <!-- ws:anim {src: img/collision-deux-axes.webm, chapters: img/collision-deux-axes.vtt} -->
>
> ![Pas de collision : les deux boîtes ne se touchent pas.](img/collision-non.png)
>
> ![Collision : les deux boîtes se chevauchent (zone rayée).](img/collision-oui.png)

> 🧰 **La formule de collision** (AABB : des boîtes alignées sur les axes). Quatre comparaisons, deux par axe, reliées par `and`. Pour une boîte a et une boîte b :
>
> ```lua
> if ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by then
>   -- les deux boîtes se touchent
> end
> ```
>
> Ici, a est le bonnet (`x`, `y`), b l'ennemi (`ex`, `ey`), et les deux font 8 pixels de côté.
>
> ![Deux boîtes : a, le bonnet, en (10, 6), b, l'ennemi, en (15, 10), toutes les deux de 8 sur 8. Sur X, 10 < 15 + 8 et 10 + 8 > 15 : vrai. Sur Y, 6 < 10 + 8 et 6 + 8 > 10 : vrai. Les nombres deviennent des noms : ax, ay, aw, ah pour a, bx, by, bw, bh pour b. Les quatre comparaisons, reliées par and, deviennent la formule : collision oui. Puis b s'écarte jusqu'à bx = 20 : ax + aw > bx devient faux, plus de collision.](img/collision-formule.webp)
> <!-- ws:anim {src: img/collision-formule.webm, chapters: img/collision-formule.vtt} -->
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** une condition qui détecte le contact, et réinitialise les deux positions.

![L'ennemi arrive sur le bonnet : au contact, les deux sont replacés à leur position de départ.](img/collision-contact.gif)

**C'est réussi si :** le contact renvoie les deux sprites au départ, un passage à côté ne fait rien.

## Missile contre ennemi
<!-- ws: {type: exercise, id: collision-enemy-bullet, points: 200} -->

Même méthode entre le missile et l'ennemi. Cette fois, c'est le missile qui touche l'ennemi.

### Mise en application
<!-- ws:doit -->

**Ton objectif :** une condition qui détecte le contact entre le missile et l'ennemi. Le missile est remis prêt à être tiré, l'ennemi replacé à droite.

![Le missile touche l'ennemi : le missile est remis prêt à être tiré, l'ennemi est replacé à droite à une autre hauteur.](img/collision-tir.gif)

**C'est réussi si :** l'ennemi touché repart de la droite, et un missile qui le rate ne fait rien.

## Bonus : fonction check_collision
<!-- ws: {type: exercise, id: collision-check-collision, optional: true, points: 300} -->

Tes deux tests font le même calcul avec des variables différentes. Un calcul écrit deux fois s'écrit une seule fois, dans une fonction.

<!-- ws:toolbox -->
### Boîte à outils

> 🧰 **Une fonction** reçoit des valeurs entre parenthèses et renvoie un résultat avec `return`.
>
> ```lua
> function double(n)
>   return n * 2
> end
> print(double(4))   --> 8
> ```
>
> Une fonction peut recevoir plusieurs valeurs : ses paramètres sont séparés par des virgules, et les valeurs de l'appel y entrent dans l'ordre.
>
> ```lua
> function aire(largeur, hauteur)
>   return largeur * hauteur
> end
> print(aire(3, 4))   --> 12
> ```
>
> ![function double(n) : une machine nommée double. print(double(4)) : 4 entre et devient n, return renvoie n * 2, 8 s'affiche. double(10) : le même calcul, 20. Puis function aire(largeur, hauteur) : deux paramètres ; aire(3, 4) : 3 entre dans largeur, 4 dans hauteur, 12 sort. Dans le jeu, les nombres des deux boîtes entrent dans check_collision et true ou false ressort.](img/outil-fonction.webp)
> <!-- ws:anim {src: img/outil-fonction.webm, chapters: img/outil-fonction.vtt} -->
>
> Doc Lua (en anglais) : [les fonctions](https://www.lua.org/manual/5.3/manual.html#3.4.11)
<!-- /ws:toolbox -->

### Mise en application
<!-- ws:doit -->

**Ton objectif :** `check_collision` reçoit deux boîtes (position, largeur, hauteur) et répond `true` ou `false`. Tes deux tests l'appellent.

**C'est réussi si :** le jeu joue comme avant, avec un seul calcul de collision.

## Fin de la partie 1

Ton jeu est jouable : le joueur bouge, il tire, les ennemis arrivent et les missiles les touchent.

La suite est à toi : des fonctionnalités supplémentaires, effets, score, ennemis, armes, dans l'ordre que tu veux.
