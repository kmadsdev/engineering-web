# Exercise 2: delete a key, tested with every row of up to 6 calls. Run: python3 ex2.py
import itertools
from step1 import SlowCache
from step3 import LRUCache
from step4 import MISS, same


class Deleting(LRUCache):
    def delete(self, key):
        node = self.board.pop(key, None)            # off the board first, then out of the line
        if node is None:
            return False
        self.line.take_out(node)
        return True


class SlowDeleting(SlowCache):
    def delete(self, key):
        before = len(self.line)
        self.line = [entry for entry in self.line if entry[0] != key]
        return len(self.line) < before


calls = [(what, key) for what in ("put", "get", "delete") for key in (1, 2)]
rows = 0
for length in range(1, 7):
    for row in itertools.product(calls, repeat=length):
        fast, slow, rows = Deleting(2), SlowDeleting(2), rows + 1
        for number, (what, key) in enumerate(row):
            if what == "put":
                answers = fast.put(key, number), slow.put(key, number)
            elif what == "get":
                answers = fast.get(key, MISS), slow.get(key, MISS)
            else:
                answers = fast.delete(key), slow.delete(key)
            assert answers[0] is answers[1], row
        assert same(fast, slow), row
print(f"{rows:,} rows of put, get and delete: all right")
