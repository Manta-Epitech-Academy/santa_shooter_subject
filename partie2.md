# Ton jeu, à toi
<!-- ws: {type: chapter, topology: free} -->

Ton jeu marche. Maintenant, il devient le tien : choisis les cartes qui te tentent, dans l'ordre que tu veux. Certaines en attendent une autre, elle est indiquée sur la carte.

## Effets

### Ciel étoilé
<!-- ws: {type: exercise, id: fx-ciel-etoile} -->

Un fond noir et cinquante étoiles qui défilent vers la gauche : le joueur semble avancer dans la nuit.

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
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** fond noir. Une liste de 50 étoiles, position et taille (1 à 5) au hasard, qui défilent de droite à gauche et reviennent à droite.

![Résultat intermédiaire : le jeu sur fond noir, sans étoiles.](img/etoiles-fond-noir.png)

![Les 50 étoiles défilent vers la gauche, toutes à la même vitesse, le bonnet au milieu.](img/etoiles-defilement.gif)

**C'est réussi si :** le ciel ne se vide jamais, et les étoiles n'ont pas toutes la même taille.

### Parallaxe
<!-- ws: {type: exercise, id: fx-parallaxe, requires: [fx-ciel-etoile]} -->

Une grosse étoile est proche, une petite est loin. Si les proches vont plus vite, l'œil voit de la profondeur.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Perspective et parallaxe** : un objet proche paraît plus gros, et plus rapide. Par la fenêtre d'un train, les poteaux filent, les montagnes ne bougent pas.
>
> ![Deux ciels côte à côte, les mêmes étoiles. À gauche, toutes à la même vitesse : plat. À droite, un curseur coefficient monte de 0 à 1 : les grosses étoiles, proches, vont plus vite que les petites, on voit de la profondeur. Il redescend : la profondeur disparaît.](img/parallaxe-profondeur.webp)
> <!-- ws:anim {src: img/parallaxe-profondeur.webm, chapters: img/parallaxe-profondeur.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** là où tu fais avancer les étoiles, la vitesse dépend de la taille.

![Le ciel en parallaxe : les grosses étoiles vont plus vite que les petites, trois vitesses visibles.](img/parallaxe-ciel.gif)

**C'est réussi si :** des couches d'étoiles glissent à des vitesses différentes.

### Vitesse du vaisseau
<!-- ws: {type: exercise, id: fx-bonus-vitesse, requires: [fx-parallaxe]} -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** les étoiles accélèrent quand le joueur avance, ralentissent quand il recule, sans jamais s'arrêter.

![Le joueur avance vers la droite : les étoiles défilent plus vite. Il recule : elles ralentissent, sans jamais s'arrêter.](img/fx-vitesse.gif)

**C'est réussi si :** on sent l'accélération rien qu'en regardant le ciel.

### Particules
<!-- ws: {type: exercise, id: fx-particules} -->

Poussière, neige, flammes, explosion : un effet de particules. Ici, l'ennemi explose quand il est touché.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Les trois ingrédients** : un émetteur (où elles naissent), une physique (comment elles bougent), une longévité (quand elles disparaissent).
>
> ![Le missile touche l'ennemi, qui reste en silhouette. L'émetteur : huit particules naissent à ce point, huit cartes dans la liste. La physique : chacune a sa flèche de vitesse et avance d'autant par image. La longévité : vie baisse de 1 par image, à 0 la particule est retirée et la liste se vide. Un curseur vie à 50 : les mêmes particules durent plus longtemps et vont plus loin.](img/particules-trois-ingredients.webp)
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
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une liste de particules. À chaque collision, plusieurs naissent au point de contact, chacune avec sa vitesse et sa vie.

![Le missile touche l'ennemi : huit particules naissent au point d'impact, s'écartent, puis sont retirées. Le score monte de 100.](img/particules-explosion.gif)

**C'est réussi si :** l'explosion part du contact, et il ne reste rien une seconde plus tard.

### Son et musique
<!-- ws: {type: exercise, id: fx-son} -->

Un jeu muet paraît vide. Un bruit au tir, un autre au contact, et une musique de fond.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`sfx(id)`** joue le son `id`, composé dans l'onglet SFX du studio.
>
> Doc TIC-80 (en anglais) : [`sfx`](https://github.com/nesbox/TIC-80/wiki/sfx), [l'éditeur de sons](https://github.com/nesbox/TIC-80/wiki/SFX-Editor)

> 🧰 **`music(piste)`** lance une piste en boucle. Dans `TIC()`, elle redémarrerait à chaque image : appelle-la une seule fois, en dehors.
>
> Doc TIC-80 (en anglais) : [`music`](https://github.com/nesbox/TIC-80/wiki/music), [l'éditeur de musique](https://github.com/nesbox/TIC-80/wiki/Music-Editor)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un son au départ du missile, un autre dans les deux collisions, et une boucle courte sur la piste 0, lancée au démarrage.

**C'est réussi si :** chaque tir fait un bruit, chaque contact un autre, et la musique joue sans à-coups.

### Sol
<!-- ws: {type: exercise, id: fx-bonus-sol} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`map(x, y, w, h, sx, sy)`** dessine la carte de tuiles peinte dans l'onglet Map. `sx` la décale sur l'écran.
>
> Doc TIC-80 (en anglais) : [`map`](https://github.com/nesbox/TIC-80/wiki/map), [l'éditeur de carte](https://github.com/nesbox/TIC-80/wiki/Map-Editor)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une bande de sol dans la carte, qui défile toute seule en bas de l'écran.

![Une bande de sol en bas de l'écran, qui défile toute seule sans trou ni saut.](img/fx-sol.gif)

**C'est réussi si :** le sol défile sans trou ni saut.

## Jeu

### Score
<!-- ws: {type: exercise, id: jeu-score} -->

Toucher un ennemi doit se voir et se compter : un nombre à l'écran qui monte.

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
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une variable `score`, +100 par ennemi touché, affichée à l'écran.

![Le missile touche l'ennemi : le missile et l'ennemi disparaissent et le score passe de 0 à 100.](img/collision-tir-score.gif)

**C'est réussi si :** le score monte à chaque ennemi touché, pas quand le missile le rate.

### Munitions
<!-- ws: {type: exercise, id: gameplay-munitions} -->

**Ton objectif :** un nombre de tirs affiché, qui baisse à chaque tir et remonte avec le temps.

![Z enfoncé : chaque tir retire une munition. À zéro, le bouton ne fait rien ; les munitions remontent avec le temps et le tir repart.](img/jeu-munitions.gif)

**C'est réussi si :** à zéro, le bouton ne fait rien, puis refonctionne.

### Difficulté
<!-- ws: {type: exercise, id: gameplay-difficulte} -->

**Ton objectif :** un réglage qui grandit avec le temps de jeu : la vitesse ou le nombre des ennemis.

![Le temps passe et la vitesse des ennemis grandit : après une minute, ils traversent bien plus vite.](img/jeu-difficulte.gif)

**C'est réussi si :** la partie est visiblement plus dure après une minute.

## Les tables

Trois étapes d'aide : le joueur d'abord, puis le missile ou l'ennemi selon ce que tu veux construire.

### Tables : le joueur
<!-- ws: {type: exercise, id: refactor-joueur} -->
<!-- étape de modelage : la forme de la table et des fonctions est donnée volontairement -->

Les vagues, le boss, le double tir veulent plusieurs ennemis ou plusieurs missiles. Avant, chaque objet du jeu range ses valeurs et ses fonctions dans une table. Le jeu ne change pas : il se range.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une table avec des cases nommées** : `player.x` se lit « la case `x` de la boîte `player` ».
>
> ![Six variables éparpillées, en rouge pour le joueur et en vert pour l'ennemi : x, y, player_speed, ex, ey, vex. Les trois du joueur se rangent dans une boîte player, avec des cases x, y, speed. player.x se lit : la case x de la boîte player. Puis les trois de l'ennemi forment une boîte enemy, avec les mêmes noms de cases.](img/refactor-tables.webp)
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
player = {x = 0, y = 68, speed = 1.5}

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
<!-- ws: {type: exercise, id: refactor-bullet, requires: [refactor-joueur]} -->

La même forme que le joueur, pour le missile. C'est elle que les armes attendent. Les animations des tables et de `self` sont dans « Tables : le joueur ».

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une table `bullet` avec <var class="missile">x</var>, <var class="missile">y</var>, <var class="missile">speed</var>, `bullet:update()` pour le mouvement et la remise prêt à être tiré, `bullet:draw()`. La collision avec l'ennemi lit `bullet.x` et `bullet.y`.

**C'est réussi si :** plus de <var class="missile">mx</var>, <var class="missile">my</var>, <var class="missile">vmx</var>, et le tir marche comme avant.

### Tables : l'ennemi
<!-- ws: {type: exercise, id: refactor-enemy, requires: [refactor-joueur]} -->

La même forme, pour l'ennemi. C'est elle que les nouveaux ennemis attendent. Les animations des tables et de `self` sont dans « Tables : le joueur ».

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une table `enemy`, `enemy:update()` pour le mouvement et le replacement à droite, `enemy:draw()`. Les deux collisions lisent `enemy.x` et `enemy.y`.

**C'est réussi si :** plus de <var class="ennemi">ex</var>, <var class="ennemi">ey</var>, <var class="ennemi">vex</var>, <var class="ennemi">vey</var>, et l'ennemi traverse comme avant.

## Ennemis

### Sinusoïde
<!-- ws: {type: exercise, id: gameplay-sinusoide} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`math.sin(t)`** renvoie un nombre entre -1 et 1 qui monte et descend quand `t` grandit. Multiplié, il devient une hauteur en pixels.
>
> ![math.sin, l'ombre d'un point qui tourne : elle monte et descend entre 1 et -1. L'ombre devient la hauteur de l'ennemi, qui avance et ondule. Le curseur amplitude règle la hauteur des vagues, le curseur vitesse les resserre. Amplitude 100 : la vague dépasse l'écran, l'ennemi sort par le haut et le bas.](img/outil-sinus.webp)
> <!-- ws:anim {src: img/outil-sinus.webm, chapters: img/outil-sinus.vtt} -->
>
> Doc Lua (en anglais) : [`math.sin`](https://www.lua.org/manual/5.3/manual.html#pdf-math.sin)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** l'ennemi avance vers la gauche en ondulant de haut en bas. `math.sin` et un compteur d'images sont tes outils.

**C'est réussi si :** des vagues régulières, sans jamais sortir par le haut ou le bas.

### Vagues
<!-- ws: {type: exercise, id: gameplay-vagues, requires: [refactor-enemy]} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une liste d'ennemis**, comme ta liste d'étoiles. `table.remove(liste, i)` retire l'élément `i` ; quand `#liste` vaut 0, la vague est passée.
>
> ![Une vague : une liste d'ennemis, une carte par ennemi. À chaque image, la boucle fait avancer chaque ennemi. Un ennemi touché est retiré de la liste, les cartes suivantes glissent. Quand le nombre d'ennemis vaut 0, la vague suivante arrive.](img/outil-vagues.webp)
> <!-- ws:anim {src: img/outil-vagues.webm, chapters: img/outil-vagues.vtt} -->
>
> Doc Lua (en anglais) : [`table.remove`](https://www.lua.org/manual/5.3/manual.html#pdf-table.remove)
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** plusieurs ennemis apparaissent en groupe, dans une liste, comme tes étoiles. La vague suivante arrive quand la première est passée ou détruite.

**C'est réussi si :** les collisions marchent avec chaque ennemi de la vague.

### Boss
<!-- ws: {type: exercise, id: gameplay-boss, requires: [refactor-enemy]} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une case de plus dans la table** : un boss est un ennemi avec des points de vie.
>
> ![Le boss est un ennemi avec une case de plus dans sa table, vie, et une barre au-dessus de lui. Chaque missile qui le touche lui retire 1 : la barre baisse, le boss reste. À 0 seulement, le boss est retiré et le score monte de 500.](img/outil-boss.webp)
> <!-- ws:anim {src: img/outil-boss.webm, chapters: img/outil-boss.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un ennemi plus gros, qui encaisse plusieurs missiles, et qui apparaît de temps en temps.

**C'est réussi si :** on voit le boss encaisser, et sa destruction rapporte plus.

## Armes

### Double tir
<!-- ws: {type: exercise, id: gameplay-double-tir, requires: [refactor-bullet]} -->

**Ton objectif :** deux missiles au même appui, un au-dessus et un en dessous.

![Un appui sur Z : deux missiles sont tirés, un au-dessus et un en dessous, et chacun touche son ennemi.](img/armes-double.gif)

**C'est réussi si :** chaque missile touche séparément.

### Triple tir
<!-- ws: {type: exercise, id: gameplay-triple-tir, requires: [gameplay-double-tir]} -->

**Ton objectif :** trois missiles tirés en même temps : un tout droit, un vers le haut, un vers le bas.

![Un appui sur Z : trois missiles sont tirés, un tout droit, un vers le haut, un vers le bas, et ils s'écartent en avançant.](img/armes-triple.gif)

**C'est réussi si :** les trois missiles s'écartent en avançant.

### Tir plus rapide
<!-- ws: {type: exercise, id: gameplay-tir-rapide, requires: [refactor-bullet]} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Un temps de recharge** : un compteur d'images qui descend de 1 à chaque image ; on ne tire que quand il vaut 0, et un tir le remet au départ.
>
> ![Z reste enfoncé : un missile est tiré, puis la jauge de recharge se vide d'un cran par image ; tant qu'elle n'est pas vide, rien ne part. Le curseur recharge à 10 : les tirs sont plus serrés. À 0 : un missile à chaque image, un trait continu, trop facile.](img/outil-recharge.webp)
> <!-- ws:anim {src: img/outil-recharge.webm, chapters: img/outil-recharge.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** moins d'attente entre deux tirs, réglée par un compteur d'images.

**C'est réussi si :** un seul nombre change la cadence.

### Homing missile
<!-- ws: {type: exercise, id: gameplay-homing-missile, requires: [refactor-bullet]} -->

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une vitesse qui se corrige** : à chaque image, on ajoute à la vitesse du missile une petite part de la direction vers l'ennemi.
>
> ![Au ralenti, à chaque image une petite correction orange tourne la flèche de vitesse du missile vers l'ennemi, qui monte et descend. À vitesse réelle, le missile vire et le suit. Correction 0 : il file tout droit et rate. Correction 1 : il tourne d'un coup, sans virage.](img/outil-homing.webp)
> <!-- ws:anim {src: img/outil-homing.webm, chapters: img/outil-homing.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** à chaque image, la vitesse du missile se corrige vers l'ennemi le plus proche.

**C'est réussi si :** le missile tourne pour suivre un ennemi qui change de hauteur.

### Laser
<!-- ws: {type: exercise, id: gameplay-laser} -->

**Ton objectif :** bouton enfoncé, une ligne part du joueur vers la droite et touche tout ennemi qu'elle croise. Rien ne se déplace.

![Z enfoncé : une ligne part du joueur vers la droite et touche sans délai l'ennemi qu'elle croise.](img/armes-laser.gif)

**C'est réussi si :** le laser se voit, et touche sans délai.

### Changer d'arme
<!-- ws: {type: exercise, id: gameplay-changer-arme} -->

Chaque arme que tu as codée existe seule, dans sa propre carte. Cette carte les réunit : un bouton fait passer d'une arme à l'autre. Fais-la quand tu as codé au moins deux armes.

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

> 🧰 **Une variable qui dit quelle arme est active** : un nombre, 1 pour la première arme, 2 pour la deuxième. Au tir, un `if` par arme choisit le code de tir à exécuter.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** X fait passer à l'arme suivante, et après la dernière, revient à la première. Z tire avec l'arme active. Le nom de l'arme active est affiché à l'écran.

![X change l'arme : SIMPLE, DOUBLE, puis LASER, et Z tire avec l'arme affichée en haut à gauche.](img/armes-changer.gif)

**C'est réussi si :** chaque appui sur X change le nom affiché, et Z tire avec l'arme affichée.

## Fin de l'atelier

Tu décides quand cette partie est finie : valide cette étape quand tu as fait les cartes qui t'intéressaient.

Merci d'avoir suivi l'atelier. Ton avis nous aide à l'améliorer pour les prochains.
