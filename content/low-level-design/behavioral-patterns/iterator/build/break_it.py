# Break it: a place made of a name is only as good as the name.
# Run: python3 break_it.py
from step2 import Register, by_name

register = Register(["Ada", "Ada", "Liv", "Zeno"])
print("two children called Ada:   ", *by_name(register))

register = Register(["Ada", "Liv", "Zeno"])
walk = by_name(register)
seen = [next(walk)]
register.remove("Ada")          # the same child, under a corrected name
register.add("Wilma")
print("Ada's name becomes Wilma:  ", *seen, *walk)
