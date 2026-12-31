# Answer 2: "was this asked for before?" with two filters that take turns.
from step2 import Bloom


class Before:
    def __init__(self, keys, error):
        self.size = keys, error
        self.new, self.old, self.count = Bloom(*self.size), Bloom(*self.size), 0

    def seen(self, key):                     # answers, and remembers the key
        if key in self.new:
            return True
        known = key in self.old
        if self.count == self.size[0]:       # full: the oldest marks go
            self.old, self.new, self.count = self.new, Bloom(*self.size), 0
        self.new.add(key)
        self.count += 1
        return known


b, plain = Before(10_000, 0.01), Bloom(10_000, 0.01)
wrong = [0, 0]
for i in range(100_000):                     # every name comes once, so each yes is wrong
    key = f"file {i}"
    if i >= 90_000:
        wrong[0] += b.seen(key)
        wrong[1] += key in plain
    else:
        b.seen(key)
    plain.add(key)
print(f"last 10,000 names: two filters {wrong[0]} wrong yes, one filter {wrong[1]:,}")
print("asked again at once:", b.seen("file 99999"), "- asked again after 40,000 others:", b.seen("file 59999"))
