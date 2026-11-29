-- title: santa
-- script: lua

W=240
H=136
px=20
py=60
t=0
arme=1
noms={"SIMPLE","DOUBLE","LASER"}
shots={}
function TIC()
	t=t+1
	if btnp(5) then arme=arme%3+1 end
	local laser=false
	if btnp(4) and arme==1 then table.insert(shots,{x=px+8,y=py}) end
	if btnp(4) and arme==2 then table.insert(shots,{x=px+8,y=py-6}) table.insert(shots,{x=px+8,y=py+6}) end
	if btn(4) and arme==3 then laser=true end
	for i=#shots,1,-1 do local s=shots[i] s.x=s.x+3 if s.x>W then table.remove(shots,i) end end
	cls(0)
	if laser then line(px+16,py+4,W,py+4,2) line(px+16,py+3,W,py+3,4) end
	spr(0,px,py,0,1,0,0,2)
	for i,s in ipairs(shots) do spr(1,s.x,s.y,0,1,0,0,2) end
	print("ARME : "..noms[arme],4,4,12)
	print("X : changer",170,4,13)
end

-- <TILES>
-- 000:c0000000c2000000c2220000c22222ccc22222ccc2220000c2000000c0000000
-- 001:00000000000000000000000ccccccccccccccccc0000000c0000000000000000
-- 002:ccccceee8888cceeaaaa0cee888a0ceeccca0ccc0cca0c0c0cca0c0c0cca0c0c
-- 003:eccccccccc888888caaaaaaaca888888cacccccccacccccccacc0ccccacc0ccc
-- 004:ccccceee8888cceeaaaa0cee888a0ceeccca0cccccca0c0c0cca0c0c0cca0c0c
-- 016:0055550005555550555555555525525555555555550000550505505000555500
-- 017:cacccccccaaaaaaacaaacaaacaaaaccccaaaaaaac8888888cc000cccecccccec
-- 018:ccca00ccaaaa0ccecaaa0ceeaaaa0ceeaaaa0cee8888ccee000cceeecccceeee
-- 019:cacccccccaaaaaaacaaacaaacaaaaccccaaaaaaac8888888cc000cccecccccec
-- 020:ccca00ccaaaa0ccecaaa0ceeaaaa0ceeaaaa0cee8888ccee000cceeecccceeee
-- </TILES>

-- <WAVES>
-- 000:00000000ffffffff00000000ffffffff
-- 001:0123456789abcdeffedcba9876543210
-- 002:0123456789abcdef0123456789abcdef
-- </WAVES>

-- <SFX>
-- 000:000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000304000000000
-- </SFX>

-- <TRACKS>
-- 000:100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
-- </TRACKS>

-- <PALETTE>
-- 000:1a1c2c5d275db13e53ef7d57ffcd75a7f07038b76425717929366f3b5dc941a6f673eff7f4f4f494b0c2566c86333c57
-- </PALETTE>

