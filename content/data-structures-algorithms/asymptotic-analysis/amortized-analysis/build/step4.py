# step4.py: two buffers, and two old values move with every append
from itertools import product


class SteadyArray:
    def __init__(self):
        self.old, self.new = [], [None]
        self.moved = 0                          # old values that have moved already
        self.size = 0
        self.stores = 0

    def append(self, value):
        if self.size == len(self.new):          # full: open a second buffer, move nothing yet
            assert self.moved == len(self.old), "the last move isn't finished"
            self.old, self.new = self.new, [None] * (2 * len(self.new))
            self.moved = 0
        self.new[self.size] = value
        self.size += 1
        self.stores += 1
        for _ in range(2):
            if self.moved < len(self.old):
                self.new[self.moved] = self.old[self.moved]
                self.moved += 1
                self.stores += 1

    def pop(self):
        value = self.get(self.size - 1)
        self.size -= 1
        if self.size < len(self.old):           # it must not be moved later
            del self.old[self.size:]
            self.moved = min(self.moved, self.size)
        return value

    def get(self, i):
        if not 0 <= i < self.size:
            raise IndexError(i)
        waiting = self.moved <= i < len(self.old)
        return self.old[i] if waiting else self.new[i]


if __name__ == "__main__":
    array, worst, finished = SteadyArray(), 0, 0
    for n in range(1_000_000):
        before = array.stores
        array.append(n)
        worst = max(worst, array.stores - before)
        if n + 1 in (1_024, 1_025, 1_535, 1_536):
            print("append %5d: %d stores, %4d old values still wait" % (
                n + 1, array.stores - before, len(array.old) - array.moved))
            assert all(array.get(i) == i for i in range(array.size))
    print("1,000,000 appends:", array.stores, "stores, and never more than", worst, "for one append")
    for start in (9, 17):                       # both begin in the middle of a move
        for row in product("+-", repeat=10):
            array, model = SteadyArray(), []
            for step, operation in enumerate("+" * start + "".join(row)):
                if operation == "+":
                    before = array.stores
                    array.append(step)
                    model.append(step)
                    assert array.stores - before <= 3
                elif model:
                    assert array.pop() == model.pop()
                assert [array.get(i) for i in range(array.size)] == model
    print("2,048 rows with pops in the middle of a move: every value in its place")
