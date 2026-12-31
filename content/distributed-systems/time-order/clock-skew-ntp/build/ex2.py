# Exercise 2: the hill turned around. Three minutes there, nine minutes back.
from step2 import ask, serve
offset, delay = ask(serve(ahead=1.0, up=0.3, there=0.1, down=0.9))
print(f"measured {offset:.1f} s, the truth is 1.0 s, on the road {delay:.1f} s")
print(f"error {offset - 1.0:.1f} s, and the bound of {delay / 2:.1f} s still holds")
