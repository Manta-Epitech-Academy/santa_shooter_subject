# Ton jeu, à toi
<!-- ws: {type: chapter, topology: free} -->

Ton jeu fonctionne. Dans cette partie, tu choisis les fonctionnalités supplémentaires à ajouter, dans l'ordre que tu veux. Certaines demandent d'en avoir fait une autre avant : elle est indiquée dans la fonctionnalité.

## Effets

### Ciel étoilé
<!-- ws: {type: exercise, id: fx-ciel-etoile, points: 400} -->

Un fond noir et cinquante étoiles qui défilent vers la gauche : le joueur semble avancer.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`cls(couleur)`** efface l'écran avec une couleur. 0 est le noir.
>
> Doc TIC-80 (en anglais) : [`cls`](https://github.com/nesbox/TIC-80/wiki/cls)

> 🧰 **La boucle `for`** répète en comptant : `i` prend chaque valeur de 1 à 3.
>
> ```lua
> for i = 1, 3 do
>   print(i)
> end
> --> 1  2  3
> ```
>
> ![for i = 1, 3 : le compteur i passe de 1 à 3, une étoile numérotée par tour, puis la boucle s'arrête. La borne devient un curseur nombre d'étoiles : 10, puis 50 : cinquante tours, cinquante étoiles, trois lignes de code.](img/outil-for.webp)
> <!-- ws:anim {src: img/outil-for.webm, chapters: img/outil-for.vtt} -->
>
> Doc Lua (en anglais) : [`for`](https://www.lua.org/manual/5.3/manual.html#3.3.5)

> 🧰 **Une liste** : `{}` la crée vide, `table.insert` ajoute à la fin, `#liste` compte, `liste[1]` est le premier.
>
> ```lua
> points = {}
> table.insert(points, {x = 10, y = 20})
> table.insert(points, {x = 50, y = 80})
> print(#points, points[2].x)   --> 2  50
> for i = 1, #points do
>   print(points[i].y)          --> 20, puis 80
> end
> ```
>
> ![points = {} : une étagère à cartes, vide, avec une étiquette #points = 0. table.insert pose une carte {x, y} à la fin, trois fois, l'étiquette compte 1, 2, 3. La case x de la carte 2 vaut 50 : un fil la relie à une position sur l'écran. for i = 1, #points : i vaut 1, 2, 3, chaque carte devient une étoile à sa position.](img/outil-liste.webp)
> <!-- ws:anim {src: img/outil-liste.webm, chapters: img/outil-liste.vtt} -->
>
> Doc Lua (en anglais) : [les tables](https://www.lua.org/manual/5.3/manual.html#3.4.9), [`table.insert`](https://www.lua.org/manual/5.3/manual.html#pdf-table.insert)

> 🧰 **`circ(x, y, rayon, couleur)`** dessine un disque. `pix(x, y, couleur)` allume un pixel.
>
> ```lua
> circ(120, 68, 3, 12)   -- un disque blanc de rayon 3, au centre
> ```
>
> Doc TIC-80 (en anglais) : [`circ`](https://github.com/nesbox/TIC-80/wiki/circ), [`pix`](https://github.com/nesbox/TIC-80/wiki/pix)
>
> ![Quatre appels sur l'écran de 240 × 136. circ(60, 40, 6, 12) : un disque de rayon 6 centré en (60, 40). rect(100, 30, 40, 12, 3) : un rectangle de 40 sur 12, son coin en haut à gauche en (100, 30). line(20, 100, 200, 100, 11) : une ligne de (20, 100) à (200, 100). "VIES: " .. vies devient "VIES: 3", et print l'écrit avec son coin en (10, 120).](img/outil-dessin.webp)
> <!-- ws:anim {src: img/outil-dessin.webm, chapters: img/outil-dessin.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : une liste vide, puis une boucle qui y insère
> --   50 étoiles, chacune avec x, y et une taille au hasard (1 à 5)
> function TIC()
>   -- le joueur bouge, il tire, l'ennemi avance
>   -- ✚ une boucle sur la liste : chaque étoile avance vers la gauche ;
>   --   sortie à gauche, elle est replacée à droite
>   cls(0)
>   -- ✚ une boucle sur la liste : chaque étoile est dessinée avec sa taille
>   -- on dessine le joueur, le missile, l'ennemi (après les étoiles : ils passent devant)
> end
> ```
>
> ![Au démarrage, une liste vide, puis une boucle de 1 à 50 qui insère une étoile avec x, y et une taille au hasard. À chaque image, une boucle sur la liste : l'étoile avance vers la gauche ; sortie à gauche, elle est replacée à droite. Après cls, chaque étoile est dessinée avec sa taille.](img/aide-ciel.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** fond noir. Une liste de 50 étoiles, position et taille (1 à 5) au hasard, qui défilent de droite à gauche et reviennent à droite.

![Résultat intermédiaire : le jeu sur fond noir, sans étoiles.](img/etoiles-fond-noir.png)

![Les 50 étoiles défilent vers la gauche, toutes à la même vitesse, le bonnet au milieu.](img/etoiles-defilement.gif)

**C'est réussi si :** il y a toujours des étoiles à l'écran, et elles n'ont pas toutes la même taille.

### Parallaxe
<!-- ws: {type: exercise, id: fx-parallaxe, requires: [fx-ciel-etoile], points: 150} -->

Une grosse étoile paraît proche, une petite paraît loin. Si les grosses vont plus vite que les petites, le ciel semble avoir de la profondeur.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Perspective et parallaxe** : un objet proche paraît plus gros, et plus rapide. Par la fenêtre d'un train, les poteaux filent, les montagnes ne bougent pas.
>
> ![Deux ciels côte à côte, les mêmes étoiles. À gauche, toutes à la même vitesse : pas de profondeur. À droite, un curseur coefficient monte de 0 à 1 : les grosses étoiles, proches, vont plus vite que les petites, le ciel semble avoir de la profondeur. Il redescend : la profondeur disparaît.](img/parallaxe-profondeur.webp)
> <!-- ws:anim {src: img/parallaxe-profondeur.webm, chapters: img/parallaxe-profondeur.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> function TIC()
>   -- ...
>   -- ◀ dans la boucle qui fait avancer les étoiles :
>   --   la vitesse de chaque étoile dépend de sa taille (taille × un coefficient)
>   cls(0)
>   -- on dessine
> end
> ```
>
> ![À chaque image, une boucle sur la liste : la vitesse de l'étoile vaut sa taille multipliée par un coefficient, et l'étoile avance de cette vitesse vers la gauche. Une grosse étoile va vite, une petite lentement.](img/aide-parallaxe.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** là où tu fais avancer les étoiles, la vitesse dépend de la taille.

![Le ciel en parallaxe : les grosses étoiles vont plus vite que les petites, trois vitesses visibles.](img/parallaxe-ciel.gif)

**C'est réussi si :** les étoiles de tailles différentes défilent à des vitesses différentes.

### Vitesse du vaisseau
<!-- ws: {type: exercise, id: fx-bonus-vitesse, requires: [fx-parallaxe], points: 250} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Retenir une valeur de l'image précédente** : une variable qui reçoit `x` à la fin de chaque image garde la position d'avant. La différence entre les deux dit de combien le joueur a avancé depuis l'image précédente.
>
> ![Trois boîtes sous l'écran : ancien_x, x et x - ancien_x. Le joueur avance de 2 : la différence vaut 2. ancien_x prend la valeur de x pour l'image suivante. Le joueur ne bouge pas : 0. Il recule : -1.](img/outil-precedent.webp)
> <!-- ws:anim {src: img/outil-precedent.webm, chapters: img/outil-precedent.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- au démarrage
>   -- ✚ la position du joueur à l'image précédente
> function TIC()
>   -- le joueur bouge avec les flèches
>   -- les étoiles avancent toutes seules, selon leur taille (comme avant)
>   -- ✚ puis chaque étoile avance en plus : ce que le joueur a avancé × sa taille × un petit coefficient
>   -- ✚ on retient la position du joueur pour l'image suivante
>   cls(0)
>   -- on dessine
> end
> ```
>
> ![La logique d'une image : les étoiles avancent toutes seules selon leur taille, sans changement. Puis on calcule de combien le joueur a avancé depuis l'image précédente, et chaque étoile avance en plus de ce mouvement multiplié par sa taille et un petit coefficient. Enfin on retient la position du joueur.](img/aide-vitesse.png)
>
> Le mouvement des étoiles de Ciel étoilé reste tel quel : il donne l'impression d'avancer même sans toucher aux flèches. Cette fonctionnalité ajoute un mouvement en plus, à part. Avec un petit coefficient, quand le joueur recule, le ciel ralentit sans s'arrêter.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** les étoiles accélèrent quand le joueur avance, ralentissent quand il recule, sans jamais s'arrêter.

![Le joueur avance vers la droite : les étoiles défilent plus vite. Il recule : elles ralentissent, sans jamais s'arrêter.](img/fx-vitesse.gif)

**C'est réussi si :** les étoiles défilent plus vite quand le joueur avance, plus lentement quand il recule, et jamais à vitesse 0.

### Particules
<!-- ws: {type: exercise, id: fx-particules, points: 450} -->

Un effet de particules : beaucoup de petits points, chacun avec sa vitesse et sa durée. Ici, l'ennemi touché explose en particules.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Les trois ingrédients** : un émetteur (où elles sont créées), une physique (comment elles bougent), une durée de vie (quand elles sont retirées).
>
> ![Le missile touche l'ennemi, qui reste en silhouette. L'émetteur : huit particules sont créées à ce point, huit cartes dans la liste. La physique : chacune a sa flèche de vitesse et avance d'autant par image. La durée de vie : vie baisse de 1 par image, à 0 la particule est retirée et la liste se vide. Un curseur vie à 50 : les mêmes particules durent plus longtemps et vont plus loin.](img/particules-trois-ingredients.webp)
> <!-- ws:anim {src: img/particules-trois-ingredients.webm, chapters: img/particules-trois-ingredients.vtt} -->

> 🧰 **`table.remove(liste, i)`** retire l'élément `i`. Pour retirer en parcourant, parcours à l'envers : `for i = #liste, 1, -1 do`.
>
> ```lua
> noms = {"a", "b", "c"}
> table.remove(noms, 2)
> print(#noms, noms[2])   --> 2  c
> ```
>
> Doc Lua (en anglais) : [`table.remove`](https://www.lua.org/manual/5.3/manual.html#pdf-table.remove)
>
> ![Pourquoi à l'envers : en avançant, on retire la carte 2, la carte 3 glisse à sa place et i passe à 3 : elle est sautée et reste dans la liste. À l'envers, ce qui glisse a déjà été vu : rien n'est sauté. Le -1 est le pas du for : i part de la fin et descend de 1.](img/outil-envers.webp)
> <!-- ws:anim {src: img/outil-envers.webm, chapters: img/outil-envers.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : une liste de particules, vide
> function TIC()
>   -- ...
>   -- ◀ collision ennemi / missile → une boucle insère 8 particules au point
>   --   de contact, chacune avec une vitesse au hasard (vx, vy) et une vie
>   -- ✚ une boucle à l'envers sur la liste : chaque particule avance de sa
>   --   vitesse, sa vie baisse de 1 ; à 0, elle est retirée de la liste
>   cls(0)
>   -- on dessine
>   -- ✚ une boucle sur la liste : chaque particule est dessinée (circ ou pix)
> end
> ```
>
> ![Si le missile touche l'ennemi, une boucle de 1 à 8 insère une particule au point de contact, avec une vitesse au hasard et une vie de 20. À chaque image, une boucle à l'envers sur la liste : la particule avance de sa vitesse et sa vie baisse de 1 ; à 0, elle est retirée de la liste. Après cls, chaque particule est dessinée.](img/aide-particules.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une liste de particules. À chaque collision, plusieurs sont créées au point de contact, chacune avec sa vitesse et sa vie.

![Le missile touche l'ennemi : huit particules sont créées au point d'impact, s'écartent, puis sont retirées.](img/particules-explosion.gif)

**C'est réussi si :** les particules apparaissent au point de contact, et la liste est vide une seconde plus tard.

### Son et musique
<!-- ws: {type: exercise, id: fx-son, points: 300} -->

Le jeu n'a pas encore de son. Un son au tir, un autre lors d'une collision, et une musique de fond.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`sfx(id)`** joue le son `id`, composé dans l'onglet SFX du studio.
>
> Doc TIC-80 (en anglais) : [`sfx`](https://github.com/nesbox/TIC-80/wiki/sfx), [l'éditeur de sons](https://github.com/nesbox/TIC-80/wiki/SFX-Editor)

> 🧰 **`music(piste)`** lance une piste en boucle. Dans `TIC()`, elle redémarrerait à chaque image : appelle-la une seule fois, en dehors.
>
> Doc TIC-80 (en anglais) : [`music`](https://github.com/nesbox/TIC-80/wiki/music), [l'éditeur de musique](https://github.com/nesbox/TIC-80/wiki/Music-Editor)

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : la musique, une seule fois
> function TIC()
>   -- le joueur bouge
>   -- ◀ Z : le missile est tiré   → un son ici
>   -- l'ennemi avance
>   -- ◀ collision ennemi / joueur → un son ici
>   -- ◀ collision ennemi / missile → un son ici
>   cls(0)
>   -- on dessine
> end
> ```
>
> ![Dans le studio, onglet SFX, on compose le son 0 pour le tir et le son 1 pour un contact ; onglet Music, une boucle courte sur la piste 0. Dans le code, un appel à chaque endroit marqué.](img/aide-son.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un son au départ du missile, un autre dans les deux collisions, et une boucle courte sur la piste 0, lancée au démarrage.

**C'est réussi si :** chaque tir joue un son, chaque collision un autre, et la musique joue en boucle sans s'arrêter.

### Sol
<!-- ws: {type: exercise, id: fx-bonus-sol, points: 300} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`map(x, y, w, h, sx, sy)`** dessine la carte de tuiles peinte dans l'onglet Map. `sx` la décale sur l'écran.
>
> Doc TIC-80 (en anglais) : [`map`](https://github.com/nesbox/TIC-80/wiki/map), [l'éditeur de carte](https://github.com/nesbox/TIC-80/wiki/Map-Editor)
>
> ![La bande de sol est dessinée deux fois : en sx égal à moins le décalage, et 240 pixels plus à droite. Le décalage grandit, les deux copies glissent vers la gauche. À 240, la deuxième copie est exactement à la place de la première : le décalage repart de 0 et l'image ne saute pas.](img/outil-sol.webp)
> <!-- ws:anim {src: img/outil-sol.webm, chapters: img/outil-sol.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : le décalage du sol, à 0
> function TIC()
>   -- ...
>   -- ✚ le décalage grandit d'un pixel par image ; s'il dépasse la largeur de la bande, il repart de 0
>   cls(0)
>   -- on dessine le ciel
>   -- ✚ on dessine la bande de sol deux fois, côte à côte, décalée vers la gauche
>   -- on dessine le joueur, le missile, l'ennemi
> end
> ```
>
> ![Le décalage grandit d'un pixel par image. S'il dépasse la largeur de la bande, il repart de 0. La bande est dessinée en x égal à moins le décalage, et une deuxième juste à sa droite, pour qu'il n'y ait pas de trou quand la première sort de l'écran.](img/aide-sol.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une bande de sol dans la carte, qui défile toute seule en bas de l'écran.

![Une bande de sol en bas de l'écran, qui défile toute seule sans trou ni saut.](img/fx-sol.gif)

**C'est réussi si :** le sol défile sans trou ni saut.

## Jeu

### Score
<!-- ws: {type: exercise, id: jeu-score, points: 150} -->

Chaque ennemi touché rapporte des points, et le total est affiché à l'écran.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`print(texte, x, y, couleur)`** écrit sur l'écran. Après `cls`, sinon le texte est effacé.
>
> ```lua
> print("BONJOUR", 10, 20)
> ```
>
> Doc TIC-80 (en anglais) : [`print`](https://github.com/nesbox/TIC-80/wiki/print#parameters)

> 🧰 **`..`** colle un texte et un nombre.
>
> ```lua
> vies = 3
> print("VIES: " .. vies)   --> VIES: 3
> ```
>
> Doc Lua (en anglais) : [la concaténation](https://www.lua.org/manual/5.3/manual.html#3.4.6)
>
> ![Quatre appels sur l'écran de 240 × 136. circ(60, 40, 6, 12) : un disque de rayon 6 centré en (60, 40). rect(100, 30, 40, 12, 3) : un rectangle de 40 sur 12, son coin en haut à gauche en (100, 30). line(20, 100, 200, 100, 11) : une ligne de (20, 100) à (200, 100). "VIES: " .. vies devient "VIES: 3", et print l'écrit avec son coin en (10, 120).](img/outil-dessin.webp)
> <!-- ws:anim {src: img/outil-dessin.webm, chapters: img/outil-dessin.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : le score, à 0
> function TIC()
>   -- ...
>   -- ◀ collision ennemi / missile → le score augmente de 100 ici
>   cls(0)
>   -- on dessine
>   -- ✚ on écrit le score, en dernier, par-dessus le reste
> end
> ```
>
> ![Si le missile touche l'ennemi, le score augmente de 100 ; sinon rien. Après cls, on écrit SCORE et le nombre.](img/aide-score.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une variable `score`, +100 par ennemi touché, affichée à l'écran.

![Le missile touche l'ennemi : le missile et l'ennemi disparaissent et le score passe de 0 à 100.](img/collision-tir-score.gif)

**C'est réussi si :** le score monte à chaque ennemi touché, pas quand le missile le rate.

### Munitions
<!-- ws: {type: exercise, id: gameplay-munitions, points: 300} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`rect(x, y, largeur, hauteur, couleur)`** dessine un rectangle plein : un carré par munition, ou `print` pour un nombre.
>
> Doc TIC-80 (en anglais) : [`rect`](https://github.com/nesbox/TIC-80/wiki/rect)
>
> ![Quatre appels sur l'écran de 240 × 136. circ(60, 40, 6, 12) : un disque de rayon 6 centré en (60, 40). rect(100, 30, 40, 12, 3) : un rectangle de 40 sur 12, son coin en haut à gauche en (100, 30). line(20, 100, 200, 100, 11) : une ligne de (20, 100) à (200, 100). "VIES: " .. vies devient "VIES: 3", et print l'écrit avec son coin en (10, 120).](img/outil-dessin.webp)
> <!-- ws:anim {src: img/outil-dessin.webm, chapters: img/outil-dessin.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : les munitions (5), et un compteur de recharge à 0
> function TIC()
>   -- ◀ Z : le missile est tiré   → seulement s'il reste des munitions ; un tir en retire une
>   -- ✚ le compteur augmente de 1 ; à 60, une munition de plus (5 au plus) et le compteur repart de 0
>   cls(0)
>   -- on dessine
>   -- ✚ on affiche les munitions
> end
> ```
>
> ![Si Z est appuyé et qu'il reste des munitions, le missile est tiré et une munition est retirée ; sans munition, le bouton ne tire pas. À chaque image le compteur augmente de 1 ; à 60, une munition de plus, 5 au plus, et le compteur repart de 0.](img/aide-munitions.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un nombre de tirs affiché, qui baisse à chaque tir et remonte avec le temps.

![Z enfoncé : chaque tir retire une munition. À zéro, le bouton ne fait rien ; les munitions remontent avec le temps et le tir repart.](img/jeu-munitions.gif)

**C'est réussi si :** à zéro munition, le bouton ne tire pas ; quand une munition revient, il tire de nouveau.

### Difficulté
<!-- ws: {type: exercise, id: gameplay-difficulte, points: 200} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : le temps de jeu, à 0
> function TIC()
>   -- ✚ le temps de jeu augmente de 1
>   -- ◀ l'ennemi avance : vitesse = vitesse de départ − temps ÷ un grand nombre (elle est négative : elle grandit vers la gauche)
>   -- ...
> end
> ```
>
> ![À chaque image le temps de jeu augmente de 1. La vitesse de l'ennemi vaut sa vitesse de départ moins le temps divisé par un grand nombre : elle est négative, donc elle grandit vers la gauche, et l'ennemi avance de cette vitesse.](img/aide-difficulte.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un réglage qui grandit avec le temps de jeu : la vitesse ou le nombre des ennemis.

![Le temps passe et la vitesse des ennemis grandit : après une minute, ils traversent bien plus vite.](img/jeu-difficulte.gif)

**C'est réussi si :** après une minute, les ennemis vont nettement plus vite qu'au début.

## Les tables

Trois étapes d'aide : le joueur d'abord, puis le missile ou l'ennemi selon ce que tu veux construire.

### Tables : le joueur
<!-- ws: {type: exercise, id: refactor-joueur, points: 300} -->
<!-- étape de modelage : la forme de la table et des fonctions est donnée volontairement -->

Les vagues, le boss et le double tir demandent plusieurs ennemis ou plusieurs missiles. Avant cela, chaque objet du jeu regroupe ses valeurs et ses fonctions dans une table. Le jeu reste le même ; seul le code est réorganisé.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une table avec des cases nommées** : `player.x` se lit « la case `x` de la boîte `player` ».
>
> ![Cinq variables éparpillées, en rouge pour le joueur et en vert pour l'ennemi : x, y, ex, ey, vex. Les deux du joueur se rangent dans une boîte player, avec des cases x et y. player.x se lit : la case x de la boîte player, ici 20. Puis les trois de l'ennemi forment une boîte enemy, avec des cases x, y, speed](img/refactor-tables.webp)
> <!-- ws:anim {src: img/refactor-tables.webm, chapters: img/refactor-tables.vtt} -->

> 🧰 **Une fonction dans une table, et `self`** : écrite avec `:`, la fonction reçoit la table sous le nom `self`.
>
> ```lua
> chat = {nom = "Félix", faim = 3}
> function chat:manger()
>   self.faim = self.faim - 1
> end
> chat:manger()
> print(chat.faim)   --> 2
> ```
>
> ![chat est une table avec une case nom et une jauge faim à 3. function chat:manger() est une fonction de cette table. chat:manger() : la carte entre dans la fonction sous le nom self, sa jauge baisse d'un cran, et elle ressort à 2. Puis la carte player entre dans player:update(), dont le corps est le commentaire bouger, et ressort déplacée.](img/outil-self.webp)
> <!-- ws:anim {src: img/outil-self.webm, chapters: img/outil-self.vtt} -->
>
> Référence (en anglais) : [Programming in Lua, chapitre 16](https://www.lua.org/pil/16.html). Juste le principe : pas de classes ni d'héritage ici.
<!-- /ws:toolbox -->

Le premier objet à ranger. Sa forme t'est donnée ; à toi d'y déplacer le code.

```lua
player = {x = 20, y = 60}

function player:update()
  -- le mouvement et les limites
end

function player:draw()
  -- l'affichage
end
```

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** `TIC()` appelle `player:update()` puis `player:draw()`, et plus rien d'autre pour le joueur.

**C'est réussi si :** le bonnet bouge et s'arrête aux bords exactement comme avant.

### Tables : le missile
<!-- ws: {type: exercise, id: refactor-bullet, requires: [refactor-joueur], points: 300} -->
<!-- étape de modelage : la forme de la fonction qui fabrique un missile est donnée volontairement -->

Les armes tirent plusieurs missiles à la fois. Une seule table `bullet` ne suffit pas : il faut pouvoir en fabriquer autant qu'on veut. Une fonction le fait : à chaque appel, elle crée une nouvelle table, avec ses propres nombres et ses fonctions, et la renvoie.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une fonction qui fabrique une table** : chaque appel crée une table neuve. Deux appels, deux missiles, chacun avec son `x` et son `y`.
>
> ![nouveau_missile est un tampon. Chaque appel imprime une nouvelle carte avec ses propres nombres : un premier missile en x = 20, y = 54, un deuxième en x = 20, y = 66. Le premier avance, le deuxième ne bouge pas : ce sont deux tables différentes. Avec bullet = b1 puis bullet2 = bullet, il n'y a qu'une carte, deux noms.](img/outil-fabrique.webp)
> <!-- ws:anim {src: img/outil-fabrique.webm, chapters: img/outil-fabrique.vtt} -->
>
> Les animations des tables et de `self` sont dans « Tables : le joueur ».
<!-- /ws:toolbox -->

La forme t'est donnée ; à toi d'y déplacer le code du missile.

```lua
function nouveau_missile(x, y)
  m = {x = x, y = y, speed = 0}

  function m:update()
    -- le mouvement, et la remise prêt à être tiré
  end

  function m:draw()
    -- l'affichage
  end

  return m
end

bullet = nouveau_missile(-10, -10)
```

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** `bullet` est fabriqué par `nouveau_missile`. `TIC()` appelle `bullet:update()` puis `bullet:draw()`. La collision avec l'ennemi lit `bullet.x` et `bullet.y`.

**C'est réussi si :** plus de <var class="missile">mx</var>, <var class="missile">my</var>, <var class="missile">vmx</var>, et le tir marche comme avant.

### Tables : l'ennemi
<!-- ws: {type: exercise, id: refactor-enemy, requires: [refactor-joueur], points: 200} -->
<!-- étape de modelage : la forme de la fonction qui fabrique un ennemi est donnée volontairement -->

Les vagues et le boss demandent plusieurs ennemis. Même méthode que le missile : une fonction fabrique un ennemi neuf à chaque appel. L'animation de la fabrique est dans « Tables : le missile ».

```lua
function nouvel_ennemi(x, y)
  e = {x = x, y = y, speed = -1}

  function e:update()
    -- le mouvement, et le replacement à droite
  end

  function e:draw()
    -- l'affichage
  end

  return e
end

enemy = nouvel_ennemi(240, 60)
```

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** `enemy` est fabriqué par `nouvel_ennemi`. `TIC()` appelle `enemy:update()` puis `enemy:draw()`. Les deux collisions lisent `enemy.x` et `enemy.y`.

**C'est réussi si :** plus de <var class="ennemi">ex</var>, <var class="ennemi">ey</var>, <var class="ennemi">vex</var>, et l'ennemi traverse comme avant.

## Ennemis

### Sinusoïde
<!-- ws: {type: exercise, id: gameplay-sinusoide, points: 300} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`math.sin(t)`** renvoie un nombre entre -1 et 1 qui monte et descend quand `t` grandit. Multiplié, il devient une hauteur en pixels.
>
> ![math.sin, la hauteur d'un point qui tourne : elle monte et descend entre 1 et -1. Cette hauteur devient celle de l'ennemi, qui avance et ondule. Le curseur amplitude règle la hauteur des vagues, le curseur vitesse les resserre. Amplitude 100 : la vague dépasse l'écran, l'ennemi sort par le haut et le bas.](img/outil-sinus.webp)
> <!-- ws:anim {src: img/outil-sinus.webm, chapters: img/outil-sinus.vtt} -->
>
> Doc Lua (en anglais) : [`math.sin`](https://www.lua.org/manual/5.3/manual.html#pdf-math.sin)

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : un compteur d'images t, et la hauteur de départ de l'ennemi
> function TIC()
>   -- ✚ t augmente de 1
>   -- l'ennemi avance vers la gauche (comme avant)
>   -- ◀ sa hauteur affichée = hauteur de départ + math.sin(t × vitesse) × amplitude
>   -- ◀ replacé à droite : une nouvelle hauteur de départ, au hasard
>   -- ...
> end
> ```
>
> ![Quand l'ennemi est replacé à droite, on tire au hasard une hauteur de départ, qui ne change plus pendant le trajet. À chaque image, t augmente de 1, et la hauteur affichée vaut la hauteur de départ plus math.sin de t fois la vitesse, multiplié par l'amplitude.](img/aide-sinus.png)
>
> Deux hauteurs : la hauteur de départ, fixe pendant tout le trajet, et la hauteur affichée, recalculée à chaque image à partir de la hauteur de départ. Si la hauteur affichée est calculée à partir de la hauteur de l'image précédente, les vagues s'ajoutent les unes aux autres et l'ennemi finit par sortir de l'écran.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** l'ennemi avance vers la gauche en ondulant de haut en bas. `math.sin` et un compteur d'images sont tes outils.

**C'est réussi si :** des vagues régulières, sans jamais sortir par le haut ou le bas.

### Vagues
<!-- ws: {type: exercise, id: gameplay-vagues, requires: [refactor-enemy], points: 500} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une liste d'ennemis**, comme ta liste d'étoiles. `table.remove(liste, i)` retire l'élément `i` ; quand `#liste` vaut 0, la vague est passée.
>
> ![Une vague : une liste d'ennemis, une carte par ennemi. À chaque image, la boucle fait avancer chaque ennemi. Un ennemi touché est retiré de la liste, les cartes suivantes glissent. Quand le nombre d'ennemis vaut 0, la vague suivante arrive.](img/outil-vagues.webp)
> <!-- ws:anim {src: img/outil-vagues.webm, chapters: img/outil-vagues.vtt} -->
>
> Doc Lua (en anglais) : [`table.remove`](https://www.lua.org/manual/5.3/manual.html#pdf-table.remove)

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ◀ au démarrage : enemy → une liste enemies, remplie par 3 appels à nouvel_ennemi
> function TIC()
>   -- ◀ l'ennemi avance → pour chaque ennemi de la liste
>   -- ◀ collision missile / ennemi → pour chaque ennemi ; un ennemi touché est retiré de la liste
>   -- ✚ un ennemi sorti à gauche est retiré de la liste
>   -- ✚ la liste est vide ? 3 nouveaux appels à nouvel_ennemi, à droite
>   cls(0)
>   -- ◀ on dessine l'ennemi → pour chaque ennemi de la liste
> end
> ```
>
> ![À chaque image, chaque ennemi de la liste avance. S'il est touché par le missile ou sorti à gauche, il est retiré de la liste. Quand la liste est vide, on la remplit de 3 nouveaux ennemis à droite.](img/aide-vagues.png)
>
> Au plus simple : 3 ennemis par vague, tous à la même vitesse. Un ennemi sorti à gauche est retiré, comme un ennemi touché : la vague se termine toujours. Pour retirer en parcourant la liste, parcours-la à l'envers, comme les particules.

> 🧰 **Si tu as aussi fait Double tir** : il y a une liste de missiles ET une liste d'ennemis. La collision devient « chaque missile contre chaque ennemi » : une boucle sur les missiles, et dedans, une boucle sur les ennemis.
>
> ```lua
> -- pour chaque missile de bullets
> --   pour chaque ennemi de enemies
> --     ce missile touche cet ennemi ? les deux sont retirés de leur liste
> ```
>
> ![Une boucle dans une boucle : le premier missile est comparé à chaque ennemi, un par un, puis le deuxième missile à chaque ennemi. Le compteur des missiles avance d'un cran quand celui des ennemis a fait le tour. Puis : si le missile est retiré tout de suite, la boucle des ennemis relit un missile qui n'existe plus et Lua affiche une erreur. Avec une variable touche, l'ennemi est retiré, touche devient true, et le missile est retiré une fois la boucle des ennemis finie.](img/outil-imbrique.webp)
> <!-- ws:anim {src: img/outil-imbrique.webm, chapters: img/outil-imbrique.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** 3 ennemis arrivent ensemble, rangés dans une liste comme tes étoiles. Quand ils sont tous touchés ou sortis à gauche, 3 nouveaux arrivent.

**C'est réussi si :** les collisions marchent avec chaque ennemi de la vague.

### Boss
<!-- ws: {type: exercise, id: gameplay-boss, requires: [refactor-enemy], points: 450} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`spr(id, x, y, transparence, échelle)`** : le 5e paramètre agrandit le sprite, 3 pour trois fois plus grand. **`rect(x, y, largeur, hauteur, couleur)`** dessine un rectangle plein, pour la barre de vie.
>
> Doc TIC-80 (en anglais) : [`spr`](https://github.com/nesbox/TIC-80/wiki/spr), [`rect`](https://github.com/nesbox/TIC-80/wiki/rect)
>
> ![Quatre appels sur l'écran de 240 × 136. circ(60, 40, 6, 12) : un disque de rayon 6 centré en (60, 40). rect(100, 30, 40, 12, 3) : un rectangle de 40 sur 12, son coin en haut à gauche en (100, 30). line(20, 100, 200, 100, 11) : une ligne de (20, 100) à (200, 100). "VIES: " .. vies devient "VIES: 3", et print l'écrit avec son coin en (10, 120).](img/outil-dessin.webp)
> <!-- ws:anim {src: img/outil-dessin.webm, chapters: img/outil-dessin.vtt} -->

> 🧰 **Une case de plus dans la table** : un boss est un ennemi avec des points de vie.
>
> ![Le boss est un ennemi avec une case de plus dans sa table, vie, et une barre au-dessus de lui. Chaque missile qui le touche lui retire 1 : la barre baisse, le boss reste. À 0 seulement, le boss est retiré et le score monte de 500.](img/outil-boss.webp)
> <!-- ws:anim {src: img/outil-boss.webm, chapters: img/outil-boss.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : une table boss, avec x, y, vie et present = false
> -- ✚ et un compteur d'ennemis touchés, à 0
> function TIC()
>   -- ◀ collision missile / ennemi → le compteur augmente de 1
>   -- ✚ le compteur vaut 5 et pas de boss ? le boss apparaît à droite, vie = 5 ; le compteur repart de 0
>   -- ✚ s'il est présent : il avance
>   -- ✚ collision missile / boss : vie moins 1, missile remis prêt à être tiré ; vie à 0 : present = false, score + 500
>   cls(0)
>   -- ✚ s'il est présent : dessiné en grand, avec sa barre de vie
> end
> ```
>
> ![Chaque ennemi touché fait augmenter un compteur ; à 5, le boss apparaît à droite avec 5 de vie et le compteur repart de 0. Chaque missile qui touche le boss lui retire 1 de vie et le missile est remis prêt à être tiré ; à 0, le boss est retiré et le score augmente de 500.](img/aide-boss.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un ennemi plus gros, qu'il faut toucher plusieurs fois, et qui apparaît après 5 ennemis touchés.

**C'est réussi si :** la barre de vie du boss baisse à chaque missile, et le boss vaincu rapporte plus de points qu'un ennemi.

## Armes

### Double tir
<!-- ws: {type: exercise, id: gameplay-double-tir, requires: [refactor-bullet], points: 400} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`btnp(numéro)`** est vrai seulement à l'image où le bouton vient d'être appuyé ; `btn` est vrai à chaque image tant qu'il est enfoncé.
>
> Doc TIC-80 (en anglais) : [`btnp`](https://github.com/nesbox/TIC-80/wiki/btnp)
>
> ![Une frise de 8 images. Z reste enfoncé de l'image 2 à l'image 6. btn(4) est vrai à chacune de ces 5 images : 5 tirs. btnp(4) est vrai seulement à l'image 2 : 1 tir.](img/outil-btnp.webp)
> <!-- ws:anim {src: img/outil-btnp.webm, chapters: img/outil-btnp.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ◀ au démarrage : la table bullet → une liste bullets, vide
> -- ◀ ton tir actuel devient une fonction tir_simple() : elle insère 1 missile (nouveau_missile) dans la liste
> -- ✚ une fonction tir_double() : elle insère 2 missiles, en y - 6 et en y + 6
> function TIC()
>   -- ◀ Z vient d'être appuyé (btnp) : on appelle tir_double()
>   -- ◀ le missile avance → pour chaque missile de la liste ; sorti à droite : retiré
>   -- ◀ collision missile / ennemi → pour chaque missile ; un missile qui touche est retiré
>   cls(0)
>   -- ◀ on dessine le missile → pour chaque missile de la liste
> end
> ```
>
> ![Quand Z vient d'être appuyé (btnp), deux missiles sont insérés dans la liste, en y moins 6 et en y plus 6. À chaque image, chaque missile avance ; sorti à droite ou s'il touche un ennemi, il est retiré de la liste.](img/aide-double.png)
>
> Avec `btn`, deux missiles seraient insérés à chaque image tant que Z est enfoncé : `btnp(4)` est vrai seulement à l'image de l'appui. Cette fonctionnalité crée la liste des missiles : Triple tir et Tir plus rapide la réutilisent.

> 🧰 **Si tu as aussi fait Vagues** : il y a une liste de missiles ET une liste d'ennemis. La collision devient « chaque missile contre chaque ennemi » : une boucle sur les missiles, et dedans, une boucle sur les ennemis.
>
> ```lua
> -- pour chaque missile de bullets
> --   pour chaque ennemi de enemies
> --     ce missile touche cet ennemi ? les deux sont retirés de leur liste
> ```
>
> ![Une boucle dans une boucle : le premier missile est comparé à chaque ennemi, un par un, puis le deuxième missile à chaque ennemi. Le compteur des missiles avance d'un cran quand celui des ennemis a fait le tour. Puis : si le missile est retiré tout de suite, la boucle des ennemis relit un missile qui n'existe plus et Lua affiche une erreur. Avec une variable touche, l'ennemi est retiré, touche devient true, et le missile est retiré une fois la boucle des ennemis finie.](img/outil-imbrique.webp)
> <!-- ws:anim {src: img/outil-imbrique.webm, chapters: img/outil-imbrique.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** deux missiles au même appui, un au-dessus et un en dessous. Ton tir simple reste dans sa fonction `tir_simple()` : il resservira dans « Changer d'arme ».

![Un appui sur Z : deux missiles sont tirés, un au-dessus et un en dessous, et chacun touche son ennemi.](img/armes-double.gif)

**C'est réussi si :** chaque missile touche séparément.

### Triple tir
<!-- ws: {type: exercise, id: gameplay-triple-tir, requires: [gameplay-double-tir], points: 200} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> function TIC()
>   -- ✚ une fonction tir_triple() : 3 missiles insérés, chacun avec sa vitesse en y (vers le haut, 0, vers le bas)
>   -- ◀ Z vient d'être appuyé : on appelle tir_triple() ; tir_simple() et tir_double() restent
>   -- ◀ pour chaque missile : il avance en x et en y
>   -- ...
> end
> ```
>
> ![Quand Z vient d'être appuyé, trois missiles sont insérés, avec une vitesse en y de moins 0,7, 0 et 0,7. À chaque image, chaque missile avance en x et en y ; sorti de l'écran, il est retiré de la liste.](img/aide-triple.png)

> 🧰 **Si tu as aussi fait Vagues** : la collision est « chaque missile contre chaque ennemi », comme dans Double tir : une boucle sur les missiles, et dedans, une boucle sur les ennemis.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** trois missiles tirés en même temps : un tout droit, un vers le haut, un vers le bas.

![Un appui sur Z : trois missiles sont tirés, un tout droit, un vers le haut, un vers le bas, et ils s'écartent en avançant.](img/armes-triple.gif)

**C'est réussi si :** les trois missiles s'écartent en avançant.

### Tir plus rapide
<!-- ws: {type: exercise, id: gameplay-tir-rapide, requires: [gameplay-double-tir], points: 200} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Un temps de recharge** : un compteur d'images qui descend de 1 à chaque image ; on ne tire que quand il vaut 0, et un tir le remet au départ.
>
> ![Z reste enfoncé : un missile est tiré, puis la jauge de recharge se vide d'un cran par image ; tant qu'elle n'est pas vide, rien ne part. Le curseur recharge à 10 : les tirs sont plus serrés. À 0 : un missile à chaque image, les missiles forment un trait continu.](img/outil-recharge.webp)
> <!-- ws:anim {src: img/outil-recharge.webm, chapters: img/outil-recharge.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : recharge = 0, et l'attente entre deux tirs (10 images par exemple)
> function TIC()
>   -- ✚ la recharge est au-dessus de 0 ? elle diminue de 1
>   -- ◀ Z enfoncé (btn) et recharge à 0 : un missile inséré, la recharge reprend la valeur de l'attente
>   -- pour chaque missile : il avance ...
> end
> ```
>
> ![À chaque image, si la recharge est au-dessus de 0 elle diminue de 1 ; sinon, si Z est enfoncé, un missile est tiré et la recharge reprend la valeur de l'attente.](img/aide-rapide.png)
>
> Ici `btn` et non `btnp` : le tir continue tant que Z est enfoncé, et c'est la recharge qui règle la cadence.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** moins d'attente entre deux tirs, réglée par un compteur d'images.

**C'est réussi si :** un seul nombre change la cadence.

### Homing missile
<!-- ws: {type: exercise, id: gameplay-homing-missile, requires: [refactor-bullet], points: 300} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une vitesse qui se corrige** : à chaque image, on ajoute à la vitesse du missile une petite part de la direction vers l'ennemi.
>
> ![Au ralenti, à chaque image une petite correction orange tourne la flèche de vitesse du missile vers l'ennemi, qui monte et descend. À vitesse réelle, le missile vire et le suit. Correction 0 : il va tout droit et rate. Correction 1 : il tourne d'un coup, sans virage.](img/outil-homing.webp)
> <!-- ws:anim {src: img/outil-homing.webm, chapters: img/outil-homing.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : le missile a une vitesse en y, vy = 0
> function TIC()
>   -- ✚ l'ennemi est plus bas que le missile ? vy augmente un peu ; plus haut ? vy diminue un peu
>   -- ✚ vy reste entre -2 et 2
>   -- ◀ le missile avance en x, et maintenant aussi en y
>   -- ◀ remis prêt à être tiré : vy = 0
> end
> ```
>
> ![À chaque image, si l'ennemi est plus bas que le missile, vy augmente de 0,1, sinon vy diminue de 0,1 ; vy reste entre moins 2 et 2. Puis le missile avance en x et en y.](img/aide-homing.png)

> 🧰 **Si tu as aussi fait Vagues** : le missile suit le premier ennemi de la liste, `enemies[1]`. Quand la liste est vide, il va tout droit.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** à chaque image, la vitesse verticale du missile se corrige un peu vers l'ennemi.

**C'est réussi si :** le missile tourne pour suivre un ennemi qui change de hauteur.

### Laser
<!-- ws: {type: exercise, id: gameplay-laser, points: 250} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`line(x0, y0, x1, y1, couleur)`** trace une ligne du point (x0, y0) au point (x1, y1).
>
> Doc TIC-80 (en anglais) : [`line`](https://github.com/nesbox/TIC-80/wiki/line)
>
> ![Quatre appels sur l'écran de 240 × 136. circ(60, 40, 6, 12) : un disque de rayon 6 centré en (60, 40). rect(100, 30, 40, 12, 3) : un rectangle de 40 sur 12, son coin en haut à gauche en (100, 30). line(20, 100, 200, 100, 11) : une ligne de (20, 100) à (200, 100). "VIES: " .. vies devient "VIES: 3", et print l'écrit avec son coin en (10, 120).](img/outil-dessin.webp)
> <!-- ws:anim {src: img/outil-dessin.webm, chapters: img/outil-dessin.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> function TIC()
>   -- le joueur bouge
>   -- ✚ une fonction tir_laser() : l'ennemi est touché s'il est à droite du joueur et si la ligne passe entre son y et y + 8
>   -- ✚ Z enfoncé ? on appelle tir_laser() ; les autres tirs restent dans leurs fonctions
>   cls(0)
>   -- ✚ Z enfoncé ? une ligne du joueur jusqu'au bord droit
>   -- on dessine
> end
> ```
>
> ![Quand Z est enfoncé, une ligne part de la sortie du bonnet jusqu'à x égal 240. L'ennemi est touché s'il est à droite du joueur et si la ligne passe entre son y et y plus 8 ; il est alors replacé à droite.](img/aide-laser.png)
>
> Le test est la moitié de la collision de la partie 1 : seulement l'axe Y, plus la condition « à droite du joueur ».

> 🧰 **Si tu as aussi fait Vagues** : le test se fait pour chaque ennemi de la liste ; chaque ennemi traversé par la ligne est touché.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** bouton enfoncé, une ligne part du joueur vers la droite et touche tout ennemi qu'elle croise. Aucun missile n'est tiré : le laser traverse immédiatement l'écran et touche les ennemis sur son chemin.

![Z enfoncé : une ligne part du joueur vers la droite et touche sans délai l'ennemi qu'elle croise.](img/armes-laser.gif)

**C'est réussi si :** la ligne est visible tant que Z est enfoncé, et l'ennemi qu'elle croise est touché à la même image.

### Changer d'arme
<!-- ws: {type: exercise, id: gameplay-changer-arme, points: 250} -->

Chaque arme que tu as codée est une fonction : `tir_simple()`, `tir_double()`, `tir_laser()`… Cette fonctionnalité les réunit : un bouton fait passer d'une arme à l'autre. Fais-la quand tu as codé au moins deux armes.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`btnp(numéro)`** est vrai seulement à l'image où le bouton vient d'être appuyé. Avec `btn`, l'arme changerait à chaque image tant que le bouton est enfoncé.
>
> | numéro | touche |
> |---|---|
> | 4 | Z, le tir |
> | 5 | X |
>
> Doc TIC-80 (en anglais) : [`btnp`](https://github.com/nesbox/TIC-80/wiki/btnp)
>
> ![Une frise de 8 images. Z reste enfoncé de l'image 2 à l'image 6. btn(4) est vrai à chacune de ces 5 images : 5 tirs. btnp(4) est vrai seulement à l'image 2 : 1 tir.](img/outil-btnp.webp)
> <!-- ws:anim {src: img/outil-btnp.webm, chapters: img/outil-btnp.vtt} -->

> 🧰 **Une variable qui dit quelle arme est active** : un nombre, 1 pour la première arme, 2 pour la deuxième. Au tir, un `if` par arme appelle la fonction de cette arme.
>
> ![mode = mode + 1, puis si mode dépasse 3, il revient à 1. Chaque appui sur X fait passer au mode suivant et le carré change de couleur : 1, 2, 3, puis 1 de nouveau.](img/outil-cycle.webp)
> <!-- ws:anim {src: img/outil-cycle.webm, chapters: img/outil-cycle.vtt} -->

> 🗺️ **Où et comment.** Le plan de ton code : `-- ✚` à ajouter, `-- ◀` à changer. Le reste ne bouge pas.
>
> ```lua
> -- ✚ au démarrage : arme = 1
> function TIC()
>   -- ✚ X vient d'être appuyé (btnp(5)) ? arme passe à la suivante ; après la dernière, revient à 1
>   -- ◀ Z : selon arme, on appelle tir_simple(), tir_double() ou tir_laser()
>   cls(0)
>   -- on dessine
>   -- ✚ on écrit le nom de l'arme active
> end
> ```
>
> ![Quand X vient d'être appuyé, arme passe à la suivante, et revient à 1 après la dernière. Quand Z est appuyé, un if par arme choisit le code de tir de l'arme active, et seulement celui-là.](img/aide-changer.png)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** X fait passer à l'arme suivante, et après la dernière, revient à la première. Z tire avec l'arme active. Le nom de l'arme active est affiché à l'écran.

![X change l'arme : SIMPLE, DOUBLE, puis LASER, et Z tire avec l'arme affichée en haut à gauche.](img/armes-changer.gif)

**C'est réussi si :** chaque appui sur X change le nom affiché, et Z tire avec l'arme affichée.

## Fin de l'atelier

Tu décides quand cette partie est finie : valide cette étape quand tu as fait les fonctionnalités qui t'intéressaient.

Merci d'avoir suivi l'atelier. Ton avis nous aide à l'améliorer pour les prochains.
