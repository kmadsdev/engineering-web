# Exercise 2: an order takes over the lines of another one, and one day the other one is itself.
from step2 import Yard
from step3 import Order

class Wrong(Order):
    def take_over(self, other):
        self.destroy()
        for part in other.lines:
            self.add(*self.yard.read(part))

class Right(Order):
    def take_over(self, other):
        fresh = [self.yard.take(self.yard.read(part)) for part in other.lines]     # first the new ones
        self.destroy()                                                             # then the old ones go
        self.lines = fresh

for kind in (Wrong, Right):
    yard = Yard()
    first, second = kind(yard, 1007), kind(yard, 1008)
    first.add("kettle", 4200, 1)
    second.add("blanket", 2500, 2)
    second.take_over(first)
    print(f"{kind.__name__:6} 1008 takes over 1007:", first.total(), second.total(), end=" | ")
    first.take_over(first)
    print("1007 takes over itself:", first.total())
