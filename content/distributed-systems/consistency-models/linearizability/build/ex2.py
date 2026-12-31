# Exercise 2: what do operations without an answer cost the checker?
from step2 import NEVER, Op, check

for lost in (0, 2, 4, 8, 12):
    history = [Op(f"P{i}", i, NEVER, "write", f"v{i}") for i in range(lost)]
    history += [Op("Reto", 20, 21, "write", "closed"), Op("Carla", 22, 23, "read", "groomed")]
    order, _, looked = check(history)
    assert order is None and looked == (lost + 1) * 2 ** lost + 1
    print(f"{lost:2} without an answer: {looked:7,} states")
