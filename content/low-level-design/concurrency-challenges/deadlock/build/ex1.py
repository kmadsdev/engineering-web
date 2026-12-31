# Exercise 1: a ring of three transfers. Run: python3 ex1.py
from step2 import as_written, explore
ring = [(17, 42), (42, 99), (99, 17)]
print("as written:", ", ".join(explore([as_written(*t) for t in ring])[0]))
for turned in range(3):
    plans = [as_written(*(reversed(t) if n == turned else t)) for n, t in enumerate(ring)]
    print(f"transfer {turned + 1} takes its locks the other way round: stuck {explore(plans)[0]}")
