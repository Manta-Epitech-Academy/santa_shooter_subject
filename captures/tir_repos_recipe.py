import sys, pathlib
sys.path.insert(0, "/home/kc/Work/santa_shooter_subject/captures")
import lib
lib.URL = "http://127.0.0.1:8095/runtime/tic80/3892c7a/?repl=off"
# The student's code at the end of the « Tir » step: the missile rests at (10, 10), Z fires it.
BODY = """x = 20
y = 60
mx = 10
my = 10
vmx = 0

function TIC()
  if btn(0) then y = y - 1 end
  if btn(1) then y = y + 1 end
  if btn(2) then x = x - 1 end
  if btn(3) then x = x + 1 end
  if btn(4) then
    mx = x
    my = y
    vmx = 3
  end
  mx = mx + vmx
  cls(13)
  spr(0, x, y, 0, 1, 0, 0, 2)
  spr(1, mx, my, 0, 1, 0, 0, 2)
end
"""
during = [{"at": 0.2, "js": "(() => { const c = document.getElementById('canvas'); const b = c.getBoundingClientRect(); c.dispatchEvent(new MouseEvent('mousemove', {clientX: b.left + 2, clientY: b.top + 2, bubbles: true})); })()"},
          {"at": 1.6, "js": lib.down("KeyZ")}, {"at": 1.75, "js": lib.up("KeyZ")}]
steps = lib.boot_pad(lib.cart(BODY)) + [{"wait": 0.3},
  {"gif": "tir-premier-propose", "selector": "#tic-frame", "seconds": 5.5, "fps": 10, "dither": "none", "during": during}]
rec = lib.recipe(steps, out=sys.argv[1])
print(lib.write("tom-tir", rec))
