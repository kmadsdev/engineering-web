# step2.py: every append puts coins into a jar, every store takes one out
import sys
from step1 import Array


class JarArray(Array):
    def __init__(self, coins):
        super().__init__()
        self.coins = coins
        self.jar = 0

    def append(self, value):
        before = self.stores
        super().append(value)
        self.jar += self.coins - (self.stores - before)


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "3"
    if word not in ("1", "2", "3", "4"):
        sys.exit("How many coins per append? Say 1, 2, 3 or 4.")
    array = JarArray(int(word))
    print(" appends     stores  coins paid  left in the jar")
    for n in range(1, 1_000_001):
        array.append(n)
        if array.jar < 0:
            print("%8d  the jar is %d short: %d coins are too few" % (n, -array.jar, array.coins))
            break
        if array.coins == 3:                    # the potential says the same without counting
            assert array.jar == 2 * array.size - len(array.buffer) + 1
        if n in (16, 17, 1_024, 1_025, 1_000_000):
            print("%8d  %9d  %10d  %15d" % (n, array.stores, n * array.coins, array.jar))
