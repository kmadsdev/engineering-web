"""Exercise 4: prices in steps of a cent. Equal over a third, and what it costs."""
from step4 import report


class Price:
    __slots__ = ("cents",)

    def __init__(self, euros):
        object.__setattr__(self, "cents", round(euros * 100))

    def __setattr__(self, name, value):
        raise AttributeError("a Price doesn't change")

    def __eq__(self, other):
        return self.cents == other.cents if isinstance(other, Price) else NotImplemented

    def __hash__(self):
        return hash(self.cents)

    def __repr__(self):
        return f"{self.cents / 100:.2f}"


report("Price", [Price(e) for e in (1.000, 1.006, 1.012)])
for a, b in [(1.006, 1.012), (1.004, 1.006)]:
    print(f"{a} and {b}, {b - a:.3f} apart: equal is {Price(a) == Price(b)}")
