# answer5.py: is one old value per append enough?
from step4 import SteadyArray


class Tight(SteadyArray):
    def append(self, value):
        if self.size == len(self.new):
            assert self.moved == len(self.old), "the last move isn't finished"
            self.old, self.new, self.moved = self.new, [None] * (2 * len(self.new)), 0
        self.new[self.size] = value
        self.size += 1
        if self.moved < len(self.old):          # one, where step4 moves two
            self.new[self.moved] = self.old[self.moved]
            self.moved += 1


array = Tight()
for n in range(1, 5_001):
    array.append(n - 1)
    if n in (2_047, 2_048):
        print("append %d: %d old values still wait" % (n, len(array.old) - array.moved))
    if n % 500 == 0:
        assert [array.get(i) for i in range(n)] == list(range(n))
print("5,000 appends, every value in its place")
