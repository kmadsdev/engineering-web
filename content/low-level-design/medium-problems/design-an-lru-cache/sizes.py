# What one entry takes in Python: our own cache, OrderedDict and lru_cache. Run: python3 sizes.py
import collections
import functools
import os
import sys
import tracemalloc
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import Node
from step3 import LRUCache


def filled(make):
    """Bytes per entry that a full cache of 1,000 entries holds, keys and values included."""
    tracemalloc.start()
    before = tracemalloc.get_traced_memory()[0]
    cache = make()
    size = tracemalloc.get_traced_memory()[0] - before
    tracemalloc.stop()
    return size / 1000, cache


def own():
    cache = LRUCache(1000)
    for n in range(1000):
        cache.put(1_000_000 + n, bytes(1024))
    return cache


def ordered():
    cache = collections.OrderedDict()
    for n in range(1000):
        cache[1_000_000 + n] = bytes(1024)
    return cache


def ready_made():
    cache = functools.lru_cache(maxsize=1000)(lambda key: bytes(1024))
    for n in range(1000):
        cache(1_000_000 + n)
    return cache


if __name__ == "__main__":
    key, value, node = 1_000_000, bytes(1024), Node()
    print(f"Python {sys.version_info[0]}.{sys.version_info[1]}: key {sys.getsizeof(key)}, value {sys.getsizeof(value):,}, node {sys.getsizeof(node)} bytes")
    for name, make in (("our own cache", own), ("OrderedDict", ordered), ("lru_cache", ready_made)):
        size, cache = filled(make)
        print(f"{name:14} {size:8,.0f} bytes per entry, {size - sys.getsizeof(key) - sys.getsizeof(value):4.0f} of them are neither key nor value")
