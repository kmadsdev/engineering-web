# Exercise 3: a caller who only wants to read. Three acceptors, and T1 was accepted by A alone. Run: python3 ex3.py [close]
import sys
from step1 import Acceptor, pick

close = "close" in sys.argv[1:]                  # with it, a reader who finds nothing has "nothing" accepted
a, b, c = Acceptor("A"), Acceptor("B"), Acceptor("C")


def read(n, *voters):
    promises = [p for p in (v.prepare(n) for v in voters) if p[0] == "promise"]
    if len(promises) < 2:
        return "no majority, try a higher number"
    value = pick(promises, "nothing")
    if value != "nothing" or close:              # finish what was begun, before anybody hears of it
        if [v.accept(n, value)[0] for v in voters].count("accepted") < 2:
            return "no majority, try a higher number"
    return value


for v in (a, b):
    v.prepare(1)
a.accept(1, "T1")                                # the caller of number 1 dies here
first, second = read(2, b, c), read(3, a, b)
print(f"first read, from B and C: {first}. Second read, from A and B: {second}")
print("a third one with the old number 2:", read(2, b, c))
assert (second == "nothing") == close
