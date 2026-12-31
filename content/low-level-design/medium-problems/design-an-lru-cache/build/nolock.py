# Break it: eight threads and the cache of step 3, without a lock. Run: python3 nolock.py
import itertools
import sys
import threading
from step3 import LRUCache

RUNS, torn, crashed = 10, 0, 0


def walk(cache, way):
    try:
        return list(itertools.islice(cache.line.keys(way), 1000))       # islice: the line may be a circle now
    except AttributeError:                          # a hand that holds nobody
        return None


for _ in range(RUNS):
    cache, errors = LRUCache(100), []

    def caller(first):
        try:
            for n in range(20_000):
                key = (first + n * n) % 300
                cache.get(key)
                cache.put(key, key * 2)
        except Exception as error:                  # a torn line can end anywhere: remember what it was
            errors.append(error)

    callers = [threading.Thread(target=caller, args=(n * 37,)) for n in range(8)]
    for thread in callers:
        thread.start()
    for thread in callers:
        thread.join()
    ahead, back = walk(cache, "next"), walk(cache, "prev")
    torn += None in (ahead, back) or ahead != back[::-1] or set(ahead) != set(cache.board)
    crashed += bool(errors)
print(f"Python {sys.version_info[0]}.{sys.version_info[1]}, no lock. A torn line in at least half of the {RUNS} runs: {'yes' if torn * 2 >= RUNS else 'no'}")
if "count" in sys.argv:
    print(f"{torn} runs with a torn line, {crashed} that ended in an error")
