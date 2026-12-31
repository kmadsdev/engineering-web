# Step 4: every short row of calls, then 100,000 random ones, against the slow list of step 1. Run: python3 step4.py
import itertools
import random
from step1 import SlowCache
from step3 import LRUCache

MISS = object()                                     # an answer that no cache can hold as a value


def same(fast, slow):
    """Do board and line hold the same entries, in the same order from both ends, as the slow list says?"""
    want = [key for key, value in slow.line]
    line = list(itertools.islice(fast.line.keys(), len(want) + 1))      # islice: a circle must not hang the test
    back = list(itertools.islice(fast.line.keys("prev"), len(want) + 1))
    return (line == want and back == want[::-1] and set(fast.board) == set(want)
            and all(fast.board[key].key == key and fast.board[key].value == value for key, value in slow.line))


def play(make, places, calls, look="every"):
    """Gives the number of the first call after which something is wrong, or None. look: every, last or never."""
    fast, slow = make(places), SlowCache(places)
    try:
        for number, (what, key) in enumerate(calls, 1):
            if what == "get":
                if fast.get(key, MISS) is not slow.get(key, MISS):
                    return number
            else:
                value = None if number == 1 else number     # the first value is None: a cache may hold that too
                fast.put(key, value)
                slow.put(key, value)
            if (look == "every" or look == "last" and number == len(calls)) and not same(fast, slow):
                return number
    except (AttributeError, KeyError):              # the cache itself crashed
        return number
    return None


KINDS = [(what, key) for what in ("put", "get") for key in (1, 2, 3)]


def shortest(make, places, longest, look="last"):
    """Tries all rows of 1, 2, 3 ... calls on 3 keys. Gives (rows tried, first row that fails or None)."""
    tried = 0
    for length in range(1, longest + 1):
        for calls in itertools.product(KINDS, repeat=length):
            tried += 1
            if play(make, places, calls, look) is not None:
                return tried, calls
    return tried, None


def random_calls(count, keys, seed):
    dice = random.Random(seed)
    return [(dice.choice(("get", "put")), dice.randrange(keys)) for _ in range(count)]


if __name__ == "__main__":
    for places, longest in ((2, 6), (1, 5), (0, 5)):
        tried, wrong = shortest(LRUCache, places, longest)
        print(f"{tried:7,} rows of up to {longest} calls, 3 keys, {places} places: first wrong row {wrong}")
    for places, keys, count in ((4, 9, 70_000), (50, 80, 20_000), (100, 400, 10_000)):
        wrong = play(LRUCache, places, random_calls(count, keys, seed=places))
        print(f"{count:7,} random calls, {keys} keys, {places} places: first wrong call {wrong}")
