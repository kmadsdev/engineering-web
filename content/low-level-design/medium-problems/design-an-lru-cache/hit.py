# What a hit costs in Python, in four caches with 1,000 entries. Run: python3 hit.py
import collections
import functools
import os
import random
import statistics
import sys
import time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import LRUCache

ENTRIES, CALLS, ROUNDS = 1000, 40_000, 15
dice = random.Random(118)
ASKED = [1_000_000 + dice.randrange(ENTRIES) for _ in range(CALLS)]
NEW = [2_000_000 + n for n in range(CALLS)]


class OnlyFind(LRUCache):
    def get(self, key, default=None):
        node = self.board.get(key)
        if node is None:
            return default
        return node.value


def fill(cache):
    for n in range(ENTRIES):
        cache.put(1_000_000 + n, n)
    return cache


plain = {1_000_000 + n: n for n in range(ENTRIES)}
order = collections.OrderedDict(plain)
own, find, full = fill(LRUCache(ENTRIES)), fill(OnlyFind(ENTRIES)), fill(LRUCache(ENTRIES))


@functools.lru_cache(maxsize=ENTRIES)
def ready(key):
    return key - 1_000_000


for asked in plain:
    ready(asked)


def nothing():
    for key in ASKED:
        pass


def a_dict():
    get = plain.get
    for key in ASKED:
        get(key)


def ordered():
    move = order.move_to_end
    for key in ASKED:
        if key in order:
            move(key)
            order[key]


def call(function, keys=ASKED):
    for key in keys:
        function(key)


def new_entries():
    put = full.put
    for key in NEW:
        put(key, key)


ROWS = [("empty loop", nothing), ("dict, no order kept", a_dict), ("functools.lru_cache", lambda: call(ready)), ("OrderedDict, move_to_end", ordered),
        ("our cache, only finds", lambda: call(find.get)), ("our cache, finds and moves", lambda: call(own.get)), ("our cache, a new entry pushes one out", new_entries)]

times = {name: [] for name, run in ROWS}
for _ in range(ROUNDS):
    for name, run in ROWS:
        begin = time.perf_counter()
        run()
        times[name].append((time.perf_counter() - begin) / CALLS * 1e9)
mid = {name: statistics.median(rounds) for name, rounds in times.items()}
assert ready.cache_info().misses == ENTRIES and len(own.board) == len(full.board) == ENTRIES
print(f"Python {sys.version_info[0]}.{sys.version_info[1]}, 1,000 entries, median of {ROUNDS} rounds, the empty loop taken off")
for name, run in ROWS[1:]:
    print(f"{name:38} {mid[name] - mid['empty loop']:5.0f} ns")
print(f"so the six pointers and three more calls: {mid['our cache, finds and moves'] - mid['our cache, only finds']:.0f} ns")
