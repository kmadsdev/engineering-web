# Exercise 1: a sixth button on Goran's desk, and a sixth circle.
from step1 import ARROWS

more = {**ARROWS, ("on the track", "stop"): "stopped", ("stopped", "start"): "on the track"}
states = {s for s, _ in more} | set(more.values())
buttons = {b for _, b in more}
print(f"{len(states)} circles x {len(buttons)} buttons = {len(states) * len(buttons)} pairs, {len(more)} arrows, {len(states) * len(buttons) - len(more)} without an arrow")
print("stop in 'bars locked':", more.get(("bars locked", "stop"), "nothing happens"))
