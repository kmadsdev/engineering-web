# Step 2: the same rule without the dict's help. A list by hand: every book knows its two neighbors.
from step1 import Untouched, life

class Node:
    __slots__ = ("key", "prev", "next")

class LinkedLRU:
    def __init__(self, places):
        self.places, self.where, self.writes = places, {}, 0
        self.ends = e = Node()                       # one ring: e.next is the newest book, e.prev the oldest
        e.prev = e.next = e
    def unlink(self, n):
        n.prev.next, n.next.prev = n.next, n.prev
        self.writes += 2
    def to_front(self, n):
        e = self.ends
        n.prev, n.next = e, e.next
        e.next.prev = n
        e.next = n
        self.writes += 4
    def read(self, key):
        n = self.where.get(key)
        if n:
            self.unlink(n)                           # a HIT changes six pointers
            self.to_front(n)
            return True
        if len(self.where) == self.places:
            n = self.ends.prev                       # the oldest one leaves, and its node is used again
            self.unlink(n)
            del self.where[n.key]
        else:
            n = Node()
        n.key = key
        self.where[key] = n
        self.to_front(n)
        return False

if __name__ == "__main__":
    a, b, reads, hits = Untouched(20), LinkedLRU(20), 0, 0
    for _, book in life(1):
        before = b.writes
        hit = b.read(book)
        assert a.read(book) == hit                   # both shelves agree on every single read
        assert not hit or b.writes - before == 6
        reads, hits = reads + 1, hits + hit
    print(f"{reads} reads, {hits} hits, the same answers as step 1")
    print(f"{b.writes} pointers written, 6 on every hit")
