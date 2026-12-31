# 21 servers, 3 copies of each key, some empty servers join. How many keys lose their majority? Run: python3 monzo.py
import random
from math import comb

def formula(old, new):
    """Share of keys with 0, 1, 2, 3 empty owners, if any 3 servers are equally likely."""
    return [comb(new, k) * comb(old, 3 - k) / comb(old + new, 3) for k in range(4)]

def ring(old, new, tokens=16, rounds=300, keys=300):
    """The same on a ring: every server has 16 random places, a key belongs to the next 3 different servers."""
    rnd, found = random.Random(1), [0] * 4
    for _ in range(rounds):
        places = sorted((rnd.random(), server) for server in range(old + new) for _ in range(tokens))
        for _ in range(keys):
            i, owners = rnd.randrange(len(places)), set()   # start at a random place
            while len(owners) < 3:
                owners.add(places[i % len(places)][1])
                i += 1
            found[sum(server >= old for server in owners)] += 1
    return [f / sum(found) for f in found]

print("empty servers    keys with 0, 1, 2, 3 empty owners      2 or 3    a read of 2 finds only empty ones")
for new in (1, 2, 6):
    for name, share in (("formula", formula(21, new)), ("ring", ring(21, new))):
        blind = share[2] / 3 + share[3]                     # with 2 of 3 empty, one pair of three is all empty
        print(f"{new} {name:9}", *(f"{s:9.1%}" for s in share), f"{share[2] + share[3]:12.1%} {blind:12.1%}")
