# Card, blocks or list in Python: python3 race.py (measured with .research/lab)
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import club, by_card, by_list
from step5 import pack, intersect, length
def best(f, n=15):
    t = []
    for _ in range(n): s = time.perf_counter(); f(); t.append(time.perf_counter() - s)
    return min(t) * 1e3
lists, cards = club()
sets = {k: set(v) for k, v in lists.items()}
p = {k: pack(v) for k, v in lists.items()}
def blocks():
    h = intersect(p["active"], p["brazil"]); return length(h) - length(intersect(h, p["paused"]))
print(f"three cards, AND and AND NOT     {best(lambda: cards['active'] & cards['brazil'] & ~cards['paused']):7.3f} ms")
print(f"the same, and the holes counted  {best(lambda: by_card(cards)):7.3f} ms")
print(f"blocks of step 5                 {best(blocks):7.3f} ms")
print(f"sets that exist already          {best(lambda: len(sets['active'] & sets['brazil'] - sets['paused'])):7.3f} ms")
print(f"lists, sets built each time      {best(lambda: by_list(lists)):7.3f} ms")
