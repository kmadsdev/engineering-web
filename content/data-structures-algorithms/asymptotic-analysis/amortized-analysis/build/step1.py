# step1.py: an array that grows, and a counter for every store
class Array:
    def __init__(self):
        self.buffer = [None]                    # room for one value
        self.size = 0
        self.stores = 0                         # values written into a place so far

    def append(self, value):
        if self.size == len(self.buffer):       # full: move first
            self.move(2 * len(self.buffer))
        self.buffer[self.size] = value
        self.size += 1
        self.stores += 1

    def move(self, capacity):
        new = [None] * capacity
        for i in range(self.size):
            new[i] = self.buffer[i]
            self.stores += 1
        self.buffer = new


if __name__ == "__main__":
    array = Array()
    print("append  capacity  stores now  in all  per append")
    for n in range(1, 18):
        before = array.stores
        array.append("stamp %d" % n)
        print("%6d  %8d  %10d  %6d  %10.2f" % (
            n, len(array.buffer), array.stores - before, array.stores, array.stores / n))
    assert array.stores == 17 + 1 + 2 + 4 + 8 + 16
