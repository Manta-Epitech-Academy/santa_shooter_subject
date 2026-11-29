-- title:   game title
-- author:  game developer, email, etc.
-- desc:    short description
-- site:    website link
-- license: MIT License (change this to your license of choice)
-- version: 0.1
-- script:  lua



W=240
H=136
t=0
player_x=0
player_y=H/2
prev_x=player_x
player_speed=1.5
bullet_x = -10
bullet_y = -10
bullet_speed = 0
enemy_x = W + 20
enemy_y = math.random() * H
enemy_speed = -1.2
score = 0

-- ciel etoile (regroupees par taille pour la parallaxe)
stars = {}
for i=1,50 do
	local size = math.random(1,3)
	table.insert(stars, {x=math.random(0,W), y=math.random(0,H), size=size, speed=size*0.3})
end

-- sol (carte de tuiles avec defilement automatique)
ground_height = 8
ground_scroll = 0
ground_speed = 1
map_width_px = 30 * 8

-- particules
particles = {}

function spawn_particles(px, py)
	for i=1,8 do
		table.insert(particles, {
			x=px, y=py,
			vx=math.random(-100,100)/100,
			vy=math.random(-100,100)/100,
			life=20
		})
	end
end

-- musique de fond, lancee au demarrage du cart et jouee en boucle
-- la piste 0 est a composer dans l'editeur Music de TIC-80
music(0, -1, -1, true)

-- test de collision AABB entre deux boites (x, y, largeur, hauteur)
function check_collision(ax, ay, aw, ah, bx, by, bw, bh)
	return ax <= bx + bw and ax + aw >= bx and ay <= by + bh and ay + ah >= by
end

function TIC()

	-- update
	if btn(0) then
		player_y=player_y-player_speed
	end
	if btn(1) then
		player_y=player_y+player_speed
	end
	if btn(2) then
		player_x=player_x-player_speed
	end
	if btn(3) then
		player_x=player_x+player_speed
	end
	if player_y > H - 8 then
		player_y = H - 8
	end
	if player_x > W - 8 then
		player_x = W - 8
	end
	if player_x < 0 then
		player_x = 0
	end
	if player_y < 0 then
		player_y = 0
	end
	if btn(4) and bullet_speed == 0 then
		bullet_x = player_x
		bullet_y = player_y
		bullet_speed = 3
		sfx(0) -- son du tir, a personnaliser dans l'editeur SFX
	end
	if bullet_x > W then
		bullet_x = -8
		bullet_y = -8
		bullet_speed = 0
	end
	if enemy_x < 0 then
		enemy_x = W + 20
		enemy_y = math.random() * H
	end
	bullet_x = bullet_x + bullet_speed
	enemy_x = enemy_x + enemy_speed
	if check_collision(bullet_x, bullet_y, 0, 4, enemy_x, enemy_y, 8, 8) then
		spawn_particles(enemy_x + 4, enemy_y + 4)
		sfx(1) -- son de collision, a personnaliser dans l'editeur SFX
		bullet_x = -10
		bullet_y = -10
		bullet_speed = 0
		enemy_x = W + 20
		enemy_y = math.random() * H
		score = score + 100
	end
	if check_collision(player_x, player_y, 0, 0, enemy_x, enemy_y, 8, 8) then
		spawn_particles(player_x + 4, player_y + 4)
		sfx(1)
		player_x = 0
		player_y = H / 2
		enemy_x = W + 20
		enemy_y = math.random() * H
		score = score - 100
	end

	-- vitesse du vaisseau: le defilement accelere en avancant, ralentit en reculant,
	-- mais le vaisseau n'est jamais a l'arret (l'effet est plus marque pour les grosses etoiles)
	local dx = player_x - prev_x
	for i,s in ipairs(stars) do
		local spd = s.speed + dx * s.size
		if spd < s.speed * 0.3 then
			spd = s.speed * 0.3
		end
		s.x = s.x - spd
		if s.x < 0 then s.x = W end
		if s.x > W then s.x = 0 end
	end
	prev_x = player_x

	-- particules: deplacement et duree de vie
	for i=#particles,1,-1 do
		local p = particles[i]
		p.x = p.x + p.vx
		p.y = p.y + p.vy
		p.life = p.life - 1
		if p.life <= 0 then
			table.remove(particles, i)
		end
	end

	-- sol: defilement automatique
	ground_scroll = ground_scroll + ground_speed

	t=t+1

	-- draw
	cls(0)
	for i,s in ipairs(stars) do
		pix(s.x, s.y, 12)
		if s.size > 1 then
			pix(s.x+1, s.y, 12)
		end
	end
	local gx = -(ground_scroll % map_width_px)
	map(0, 16, 30, 1, gx, H - ground_height)
	map(0, 16, 30, 1, gx + map_width_px, H - ground_height)
	for i,p in ipairs(particles) do
		pix(p.x, p.y, 9)
	end
	spr(32, player_x,player_y, 0, 1, 0, 0, 2)
	spr(1, bullet_x, bullet_y, 0, 1, 0, 0, 2)
	spr(16, enemy_x, enemy_y, 0, 1, 0, 0, 2)
	print(string.format("SCORE: %d", score))

end
-- <TILES>
-- 001:00000000000000000000000ccccccccccccccccc0000000c0000000000000000
-- 002:ccccceee8888cceeaaaa0cee888a0ceeccca0ccc0cca0c0c0cca0c0c0cca0c0c
-- 003:eccccccccc888888caaaaaaaca888888cacccccccacccccccacc0ccccacc0ccc
-- 004:ccccceee8888cceeaaaa0cee888a0ceeccca0cccccca0c0c0cca0c0c0cca0c0c
-- 016:0055550005555550555555555525525555555555550000550505505000555500
-- 017:cacccccccaaaaaaacaaacaaacaaaaccccaaaaaaac8888888cc000cccecccccec
-- 018:ccca00ccaaaa0ccecaaa0ceeaaaa0ceeaaaa0cee8888ccee000cceeecccceeee
-- 019:cacccccccaaaaaaacaaacaaacaaaaccccaaaaaaac8888888cc000cccecccccec
-- 020:ccca00ccaaaa0ccecaaa0ceeaaaa0ceeaaaa0cee8888ccee000cceeecccceeee
-- 032:c0000000c2000000c2220000c22222ccc22222ccc2220000c2000000c0000000
-- 033:088888f0088888f008b8b8f0088888f008b8b8f0088888f008b8b8f0088888f0
-- 034:000000000000000000000000088888f008b8b8f0088888f008b8b8f0088888f0
-- 035:000000000000000000000000000220000022220000dbdf0000dddf0000d3df00
-- </TILES>

-- <MAP>
-- 016:122232122232122232122232122232122232122212223212122232122232000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
-- </MAP>

-- <WAVES>
-- 000:00000000ffffffff00000000ffffffff
-- 001:0123456789abcdeffedcba9876543210
-- 002:0123456789abcdef0123456789abcdef
-- </WAVES>

-- <SFX>
-- 000:000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000304000000000
-- 001:000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000504000000000
-- </SFX>

-- <TRACKS>
-- 000:100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
-- </TRACKS>

-- <PALETTE>
-- 000:1a1c2c5d275db13e53ef7d57ffcd75a7f07038b76425717929366f3b5dc941a6f673eff7f4f4f494b0c2566c86333c57
-- </PALETTE>
