# No list at all: search among the possible answers.
from step1 import first_yes

orders = [12, 7, 15, 9, 20, 6, 11, 8, 14, 10, 5, 13]    # kg, in the order of the streets
asked = []

def trips(van):                        # load until the next order doesn't fit
    n, load = 1, 0
    for kg in orders:
        if load + kg > van:
            n, load = n + 1, 0
        load += kg
    return n

def enough(van):
    asked.append(van)
    return trips(van) <= 4

if __name__ == "__main__":
    lo, hi = max(orders) - 1, sum(orders)      # 19 kg can't carry the 20, 130 kg carries all at once
    best = first_yes(lo, hi, enough)
    print("asked", *asked)
    print(f"smallest van: {best} kg, {trips(best)} trips. With {best - 1} kg: {trips(best - 1)} trips")
    assert best == next(v for v in range(lo + 1, hi + 1) if trips(v) <= 4)       # the walk agrees

    n = 2_000_000
    root = first_yes(0, n, lambda r: r * r > n) - 1
    print(f"whole square root of {n:,}: {root:,}, because {root}² = {root**2:,} and {root + 1}² = {(root + 1)**2:,}")
