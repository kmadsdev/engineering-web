# The walk through the shop's imports with a clock: 1 ms to find, read and run each file. python3 slow.py
import sys
from os.path import abspath, dirname, join
sys.path.insert(0, join(dirname(abspath(__file__)), "build"))
from step2 import SHOP

now, stroke, rope, came, left, rows = 0, 0, [], {}, {}, []

def note(what):
    rows.append((now, what, " ".join(rope)))

def visit(u):
    global now, stroke
    stroke += 1
    came[u] = stroke
    rope.append(u)
    note(f"{stroke:2}  comes to {u}")
    now += 1                            # the file is read, its imports are known
    for v in SHOP[u]:
        if v not in came:
            visit(v)
        elif v not in left:
            note(f"    {u} -> {v} is gray: circle " + " > ".join(rope[rope.index(v):] + [v]))
        else:
            note(f"    {u} -> {v} is black: skip")
    stroke += 1
    left[u] = stroke
    rope.pop()
    note(f"{stroke:2}  leaves {u}")

visit("app")
assert now == len(SHOP) == 7 and stroke == 14
print(f" ms  {'stroke':80} rope")
for t, what, on in rows:
    print(f"{t:3}  {what:80} {on or '-'}")
