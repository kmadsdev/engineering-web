# Exercise 3: how much traffic fills the line of a loop? Run: python3 answer3.py
from step1 import addresses
from step3 import send, world

what, here, crossings = send(world(), int(addresses(["10.20.15.9"])[0]), 64)
there = (crossings + 1) // 2                           # the first and the last crossing go from A to B
assert (what, here, crossings, there) == ("time exceeded", "B", 63, 32)
print(f"{crossings} crossings, {there} of them from A to B")
print(f"1000 Mbit/s / {there} = {1000 / there:.2f} Mbit/s of such packets fill the line from A to B")
