# The fault that takes hours: three times, each before the next, and the last before the first. python3 two_times.py
from datetime import datetime, timezone
from itertools import permutations
from zoneinfo import ZoneInfo
from step1 import find, garden
from step2 import in_order
from step3 import dig_out

BERLIN = ZoneInfo("Europe/Berlin")                        # on 25 October 2026 the clock goes from 3:00 back to 2:00
a = datetime(2026, 10, 25, 2, 30, fold=0, tzinfo=BERLIN)  # 2:30 the first time
b = datetime(2026, 10, 25, 0, 50, tzinfo=timezone.utc)
c = datetime(2026, 10, 25, 2, 10, fold=1, tzinfo=BERLIN)  # 2:10 the second time
NAMES = {id(a): "a", id(b): "b", id(c): "c"}
def show(times): return " ".join(NAMES[id(t)] for t in times)

def lost(root):                                           # everything that stands there and can't be found
    return [name for name in in_order(root) if find(root, name) is None]

def circles(things):                                      # x before y, y before z, but z before x (or equal to it)
    return [(x, y, z) for x, y, z in permutations(things, 3) if x < y and y < z and not x < z]

if __name__ == "__main__":
    for name, t in ("a", a), ("b", b), ("c", c): print(name, t.isoformat(), "=", t.astimezone(timezone.utc).strftime("%H:%M UTC"))
    print("a < b:", a < b, "| b < c:", b < c, "| c < a:", c < a)
    for order in (a, b, c), (b, a, c), (c, a, b): print("arrive as", show(order), "-> in order", show(in_order(garden(order))))
    root = dig_out(garden([a, b, c]), a)
    print("a is called off. In the garden:", show(in_order(root)), "| can't be found:", show(lost(root)))
    print("circles:", [show(x) for x in circles([a, b, c])])
    clean = [t.astimezone(timezone.utc) for t in (a, b, c)]
    print("all in UTC, circles:", circles(clean), "| in order:", *[t.strftime("%H:%M") for t in in_order(garden(clean))])
    nan = float("nan")
    root = garden([nan, 1.0, 2.0])
    print("nan, 1, 2 planted. In the garden:", *in_order(root))
    root = garden([1.0, nan, 2.0])
    print("1, nan, 2 planted. In the garden:", *in_order(root))
