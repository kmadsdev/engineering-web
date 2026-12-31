# A heap out of a finished pile, from the bottom up. Run: python3 step3.py
import random
from step1 import push, sink
from step2 import broken_at

def build(items):
    for i in range(len(items) // 2 - 1, -1, -1):           # the last one that has something below it, then backwards
        sink(items, i)

class Counted(int):
    compared = 0
    def __lt__(self, other):
        Counted.compared += 1
        return int(self) < int(other)

def count(work, values):
    items, Counted.compared = [Counted(v) for v in values], 0
    heap = work(items) or items
    compared = Counted.compared
    assert broken_at(heap) is None and sorted(heap) == sorted(values)
    return compared

def one_by_one(items):
    heap = []
    for item in items:
        push(heap, item)
    return heap

if __name__ == "__main__":
    print("compares per item     in one go   one by one")
    for n in (31, 1023, 65535):
        mixed = random.Random(n).sample(range(n), n)
        for name, values in (("mixed", mixed), ("latest first", range(n, 0, -1))):
            print(f"{n:6,} {name:12}  {count(build, values) / n:9.2f}  {count(one_by_one, values) / n:11.2f}")
