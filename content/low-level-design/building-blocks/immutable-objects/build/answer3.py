# Exercise 3: what do a thousand versions of a price list weigh?
import random, sys
from step3 import SharedList

def weigh(versions):                    # each tuple counts once, however many versions share it
    seen, total = set(), 0
    for shared in versions:
        level = [shared.root]
        for depth in range(shared.depth, 0, -1):
            level = [node for node in level if id(node) not in seen]
            seen.update(map(id, level)); total += sum(map(sys.getsizeof, level))
            level = [child for node in level for child in node] if depth > 1 else []
    return total

dice, versions = random.Random(5), [SharedList.of([1999] * 100_000)]
for _ in range(999):
    versions.append(versions[-1].replaced(dice.randrange(100_000), 1799))
one = weigh(versions[:1])
print(f"one list: {one / 1e6:.2f} MB")
print(f"1,000 versions that share: {weigh(versions) / 1e6:.2f} MB")
print(f"1,000 plain copies: {1000 * sys.getsizeof([1999] * 100_000) / 1e6:.0f} MB")
