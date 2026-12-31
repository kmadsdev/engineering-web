"""Step 2: one photo is a sorted pile. Merge two by two until one pile is left."""
import step1

EIGHT = [(5, "a"), (2, ""), (9, ""), (1, ""), (5, "b"), (6, ""), (3, ""), (8, "")]

def one_round(piles):
    joined = [step1.merge(piles[k], piles[k + 1]) for k in range(0, len(piles) - 1, 2)]
    return joined + piles[len(joined) * 2:]        # a last pile without a partner waits

def sort(photos):
    piles = [[photo] for photo in photos]
    while len(piles) > 1:
        piles = one_round(piles)
    return piles[0] if piles else []

def show(piles):
    return " | ".join(" ".join(f"{day}{name}" for day, name in pile) for pile in piles)

if __name__ == "__main__":
    piles = [[photo] for photo in EIGHT]
    print("start  ", show(piles))
    while len(piles) > 1:
        before = step1.looks
        piles = one_round(piles)
        print(f"{step1.looks - before} looks", show(piles))
    print(step1.looks, "looks in all")
