# Break it: two mistakes that only parts can make.
import sys
from step2 import Figure, Shoot

def shared():
    one = Shoot(2)
    a, b = Figure("drone A", one), Figure("drone B", one)
    for figure in (a, a, b): print(figure.do("shoot"))

class Shield:                       # takes 5 off each hit
    def hit(self, points): return max(0, points - 5)
class Rubber:                       # halves each hit
    def hit(self, points): return points // 2

def order():
    for parts in ((Shield(), Rubber()), (Rubber(), Shield())):
        points = 20
        for part in parts: points = part.hit(points)
        print(" then ".join(type(p).__name__ for p in parts), "-> a hit of 20 costs", points)

wish = sys.argv[1] if len(sys.argv) > 1 else ""
if wish not in ("shared", "order"): sys.exit("say what to break: shared or order")
{"shared": shared, "order": order}[wish]()
