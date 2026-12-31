# Exercise 1: three arrows too many. Which single arrow should go first?
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shop import ARROWS, needs
from step4 import share

added = [(("log", "utils"), ("accounts", "services")), (("accounts", "services"), ("cart", "services")),
         (("cart", "services"), ("checkout", "services"))]
now = ARROWS | set(added)
name = lambda f: "/".join(f)
without = sorted((share(needs(now - {arrow})), arrow) for arrow in now)
print(f"now {share(needs(now)):.1%}")
for value, (a, b) in without[:4]:
    print(f"{value:.1%} without {name(a)} -> {name(b)}")
