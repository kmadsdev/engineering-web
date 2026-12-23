"""Step 3: a range instead of one value. Run: python3 ranges.py"""
import math, random
from units import Q

class Draws:
    """The same number in 40,000 possible worlds."""
    def __init__(self, values): self.values = values
    def __mul__(self, other):
        if isinstance(other, Draws):
            return Draws([a * b for a, b in zip(self.values, other.values)])
        return Draws([a * other for a in self.values])
    __rmul__ = __mul__
    def __rtruediv__(self, one): return Draws([one / a for a in self.values])

def guess(middle, factor, **unit):
    """In 90 of 100 worlds the value lies between middle / factor and middle x factor."""
    step = math.log(factor) / 1.645                # 90 % of a bell curve lie within 1.645 steps
    return Q(Draws([middle * math.exp(random.gauss(0, step)) for _ in range(40000)]), **unit)

def spread(q):
    v = sorted(q.n.values)
    low, middle, high = (v[int(len(v) * share)] for share in (.05, .5, .95))
    return low, middle, high, math.sqrt(high / low)

def chain(**known):
    """Praça's machines before rounding, line by line. A known input has no range."""
    random.seed(6)
    given = dict(users=(50e6, 1.2), opens=(10, 2), peak=(2.94, 1.5), cpu=(0.005, 2))
    f = {name: guess(m, 1 if name in known else x) for name, (m, x) in given.items()}
    yield "users a day", (x := f["users"])
    yield "x opens each", (x := x * f["opens"])
    yield "/ 86,400 s", (x := x / 86400)
    yield "x peak", (x := x * f["peak"])
    yield "x CPU seconds", (x := x * f["cpu"])
    yield "= machines", x * (1 / 0.6 * 3 / 2 / 4)  # 60 % busy, 3 zones for 2, 4 vCPUs each

if __name__ == "__main__":
    for name, q in chain():
        low, middle, high, factor = spread(q)
        print(f"{name:14} {low:>12,.0f} {middle:>12,.0f} {high:>12,.0f}   a factor of {factor:.2f}")
