"""One search on 100 servers, answer by answer, with the numbers of build/step4.py. Run: python3 one_search.py"""
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import answer

PATIENCE = 9.8


def trace(seed):
    rng = random.Random(seed)
    first = [answer(rng) for _ in range(100)]
    late = {i: PATIENCE + answer(rng) for i, t in enumerate(first) if t > PATIENCE}
    return first, late


def find():
    """The first search in which exactly one server is slow and five are late."""
    for seed in range(1000):
        first, late = trace(seed)
        if sum(t > 100 for t in first) == 1 and len(late) == 5 and max(late.values()) < 100:
            return seed


SEED = find()

if __name__ == "__main__":
    first, late = trace(SEED)
    order = sorted(first)
    slow = first.index(order[-1])
    for n in (1, 50, 95, 99):
        print(f"{order[n - 1]:6.1f} ms  answer {n} of 100 is there")
    print(f"{PATIENCE:6.1f} ms  {len(late)} servers haven't answered, their copies get the question")
    print(f"{late[slow]:6.1f} ms  the copy of server {slow} answers")
    print(f"{first[slow]:6.1f} ms  server {slow} itself would have answered")
    print(f"with the second question {max(min(t, late.get(i, t)) for i, t in enumerate(first)):.1f} ms, without it {max(first):.1f} ms")
