# Two copies of cart 42 compare what they have: every message whole, with its size. Run: python3 wire.py
import hashlib, json
from datetime import datetime, timezone

EASTER = int(datetime(2026, 4, 5, 10, 0, tzinfo=timezone.utc).timestamp()) * 1_000_000   # microseconds, as Cassandra counts

def cell(value, ms, by):
    return {"v": value, "t": EASTER + ms * 1000, "by": by}         # v is null: gone

def fingerprint(cart):
    text = json.dumps(cart, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()[:16]

def newer(x, y):                                                   # the later time wins, then "gone", then the larger value
    key = lambda c: (c["t"], c["v"] is None, str(c["v"]))
    return max(x, y, key=key)

def send(who, message):
    text = json.dumps(message, separators=(",", ":"))
    print(f"{who}  {len(text.encode()):3} bytes  {text}")
    return json.loads(text)

if __name__ == "__main__":
    old = {"aspic": cell(1, -7_200_000, "A"), "eggs": cell(3, -7_200_000, "A")}
    a = {**old, "aspic": cell(None, -60_000, "B"), "milk": cell(1, 0, "A")}
    d = {**old, "eggs": cell(4, -30_000, "D")}

    q = send("D -> A", {"cart": 42, "print": fingerprint(d)})
    assert q["print"] != fingerprint(a)
    times = send("A -> D", {"cart": 42, "times": {k: c["t"] for k, c in a.items()}})["times"]
    mine = {k: c for k, c in d.items() if c["t"] > times.get(k, 0)}
    want = [k for k, t in times.items() if t > d.get(k, {"t": 0})["t"]]
    m3 = send("D -> A", {"cart": 42, "cells": mine, "want": want})
    m4 = send("A -> D", {"cart": 42, "cells": {k: a[k] for k in m3["want"]}})
    for cart, cells in ((a, m3["cells"]), (d, m4["cells"])):
        for k, c in cells.items():
            cart[k] = newer(cart.get(k, c), c)
    assert a == d
    print("both:", {k: c["v"] for k, c in sorted(a.items())}, "print", fingerprint(a))
