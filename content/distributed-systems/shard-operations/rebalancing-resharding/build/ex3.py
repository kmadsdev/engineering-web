# Exercise 3: shard 5 is taken out of service. Run: python3 ex3.py
from collections import Counter
from step5 import plan

owner = {s: s % 16 for s in range(1024)}
rest = [n for n in range(16) if n != 5]
moves = []
for s in [s for s in owner if owner[s] == 5]:           # its 64 slots go to whoever has the fewest
    count = Counter(n for n in owner.values() if n != 5)
    n = min(rest, key=lambda n: count[n]); owner[s] = n; moves.append(s)
print(len(moves), "slots move, the others have", sorted(set(Counter(owner.values()).values())))
print("one could do better:", len(plan({s: 1.0 for s in owner}, owner, rest)[0]), "more moves")
print(f"copying at 50 MB/s from one server: {len(moves) * 125 / 64 / 0.05 / 60:.0f} minutes")
assert len(moves) == 64 and max(Counter(owner.values()).values()) == 69
