# Exercise 1: a submarine that swims and shoots.
from step1 import Duck
from step2 import Figure, Swim, Shoot

class Submarine(Duck):                          # swim lives in Duck, so a duck it is
    def walk(self): return None                 # not really
    def fly(self): return None                  # not really
    def shoot(self): return "shoots"            # written again, the drone has one too

empty = [n for n in ("walk", "fly", "swim", "shoot") if getattr(Submarine("x"), n)() is None]
print("child:", "1 new class,", len(empty), "empty methods:", ", ".join(empty))

submarine = Figure("submarine", Swim(), Shoot(8))
print("parts: 0 new classes;", submarine.do("swim") + ";", submarine.do("shoot") + ";", submarine.do("fly"))
