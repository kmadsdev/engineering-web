# The slow motion: one price for eight threads, and a new one while they read. A minute of the kitchen is a microsecond here.
# The times are set, the objects are real: the end of number 3 is reported by Python itself. Run: python3 story.py
import os, sys, weakref
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Price

def play():
    rows, ended = [], []
    def note(t, what): rows.append((t, what, len(holders), "gone" if ended else "in memory"))
    arrow = Price(1999, "EUR", "regular")
    weakref.finalize(arrow, ended.append, True)
    holders = {}
    for thread in range(1, 9): holders[thread] = arrow          # all eight look at the arrow once
    note(0, "eight threads look at the arrow and get number 3")
    cents = holders[1].cents
    note(2, f"Gideon's thread reads the amount: {cents}")
    number4 = arrow.reduced(10, "birthday week")
    note(3, "Freya's thread makes number 4, nobody else can see it")
    arrow = number4
    note(9, "one write: the arrow leads to number 4")
    label = holders[1].label
    assert (cents, label) == (1999, "regular")
    note(10, f"Gideon's thread reads the label, still on number 3: {label}")
    oda = arrow
    assert (oda.cents, oda.label) == (1799, "birthday week")
    note(15, f"Aunt Oda's thread looks at the arrow: {oda.cents}, {oda.label}")
    holders.clear()
    note(20, "the last of the eight is done with number 3")
    return rows

if __name__ == "__main__":
    print(" µs  threads that hold number 3   number 3    what happens")
    for t, what, count, state in play():
        print(f"{t:3}  {count:26}   {state:9}   {what}")
