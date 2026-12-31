# Step 5: one caller at a time, and then several small caches with a lock each. Run: python3 step5.py
import threading
from step3 import LRUCache


class LockedCache:
    def __init__(self, places):
        self.lock, self.cache = threading.Lock(), LRUCache(places)

    def get(self, key, default=None):
        with self.lock:                             # reading needs it too: get writes six pointers
            return self.cache.get(key, default)

    def put(self, key, value):
        with self.lock:
            self.cache.put(key, value)


class PartedCache:
    def __init__(self, places, parts=4):
        if parts < 1 or places < parts:
            raise ValueError("every part needs at least one place")
        self.parts = [LockedCache(places // parts + (n < places % parts)) for n in range(parts)]

    def part(self, key):
        mixed = hash(key) * 0x9E3779B97F4A7C15 & 0xFFFFFFFFFFFFFFFF     # similar keys go to different parts
        return self.parts[mixed * len(self.parts) >> 64]

    def get(self, key, default=None):
        return self.part(key).get(key, default)

    def put(self, key, value):
        self.part(key).put(key, value)


def check(cache):
    ahead, back = list(cache.line.keys()), list(cache.line.keys("prev"))
    assert ahead == back[::-1] and set(ahead) == set(cache.board) and len(ahead) <= cache.places
    return len(ahead)


if __name__ == "__main__":
    for cache in (LockedCache(100), PartedCache(100, 4)):
        wrong = []

        def caller(first):
            for n in range(20_000):
                key = (first + n * n) % 300
                if cache.get(key, key * 2) != key * 2:
                    wrong.append(key)
                cache.put(key, key * 2)

        callers = [threading.Thread(target=caller, args=(n * 37,)) for n in range(8)]
        for thread in callers:
            thread.start()
        for thread in callers:
            thread.join()
        inside = [part.cache for part in getattr(cache, "parts", [cache])]
        print(f"{type(cache).__name__}: 320,000 calls from 8 threads, wrong answers {len(wrong)}, entries {[check(c) for c in inside]}")
