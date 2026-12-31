# Step 4: the test. A plain Python list is always right, so the shared list has to agree with it.
import random
from step3 import SharedList, nodes

def lengths(width):
    shared, plain, checks = SharedList(width=width), [], 0
    for n in range(1101):
        assert len(shared) == n and all(shared[i] == plain[i] for i in range(n)), (width, n)
        assert SharedList.of(plain, width) == shared, (width, n)
        checks += n
        longer = shared.appended(n * 7)
        assert len(nodes(longer) - nodes(shared)) == longer.depth and len(shared) == n
        shared, plain = longer, plain + [n * 7]
    return checks

def changes(start, seed=5):
    dice, shared, plain = random.Random(seed), start, list(start)
    kept = [(shared, plain)]
    for step in range(1000):
        i = dice.randrange(1000)
        newer = shared.replaced(i, -step)
        if len(nodes(newer) - nodes(shared)) != shared.depth:
            return f"change {step + 1}: {len(nodes(newer) - nodes(shared))} new nodes instead of {shared.depth}"
        shared, plain = newer, plain[:i] + [-step] + plain[i + 1:]
        kept.append((shared, plain))
    wrong = sum(list(s) != p for s, p in kept)
    return f"{len(kept):,} versions kept, {wrong} of them changed later"

if __name__ == "__main__":
    for width in (4, 32):
        print(f"{width:2} places: {lengths(width):,} reads agree;", changes(SharedList.of(range(1000), width)))
