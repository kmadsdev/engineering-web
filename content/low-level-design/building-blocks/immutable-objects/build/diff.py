# What changed between two versions? Whatever is the same object needs no look inside.
from step3 import SharedList

def changed(old, new):
    if (old.size, old.width) != (new.size, new.width):
        raise ValueError("only for two versions of the same size and width")
    looks, found = 0, []
    pairs = [(old.root, new.root, 0)]
    for level in range(old.depth):
        below = []
        for a, b, first in pairs:
            for place, (x, y) in enumerate(zip(a, b)):
                looks += 1
                if x is not y: below.append((x, y, (first + place) * old.width))
        pairs = below
    return [(at // old.width, x, y) for x, y, at in pairs if x != y], looks

if __name__ == "__main__":
    number3 = SharedList.of([1999] * 1_000_000)
    number4 = number3.replaced(417_043, 1799).replaced(12, 1799)
    found, looks = changed(number3, number4)
    print(found)
    print(f"{looks} pairs looked at instead of 1,000,000")
