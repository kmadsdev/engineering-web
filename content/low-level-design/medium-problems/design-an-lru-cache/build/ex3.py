# Exercise 3: the limit counts bytes, not entries. Run: python3 ex3.py
from step3 import LRUCache


class WeighedCache(LRUCache):
    def __init__(self, limit, weigh=len):
        super().__init__(limit)                     # places now means bytes
        self.weigh, self.used = weigh, 0

    def put(self, key, value):
        weight = self.weigh(value)
        if key in self.board:                       # the old value goes in any case, or get would bring it back
            node = self.board.pop(key)
            self.line.take_out(node)
            self.used -= self.weigh(node.value)
        if weight > self.places:                    # too large even for an empty cache
            return False
        while self.used + weight > self.places:
            self.evict()
        self.places, places = float("inf"), self.places
        super().put(key, value)                     # the parent may not evict: it would count entries
        self.places = places
        self.used += weight
        return True

    def evict(self):
        self.used -= self.weigh(self.line.tail.prev.value)
        super().evict()


cache = WeighedCache(100)
for name, size in (("a", 40), ("b", 30), ("c", 30)):
    cache.put(name, bytes(size))
print("a 40, b 30, c 30      ", list(cache.line.keys()), cache.used, "bytes")
cache.put("d", bytes(60))
print("d 60 pushes out two   ", list(cache.line.keys()), cache.used, "bytes")
print("e 101 is refused      ", cache.put("e", bytes(101)), list(cache.line.keys()), cache.used, "bytes")
print("d becomes too large   ", cache.put("d", bytes(500)), list(cache.line.keys()), cache.used, "bytes")
assert cache.used == sum(len(node.value) for node in cache.board.values())
