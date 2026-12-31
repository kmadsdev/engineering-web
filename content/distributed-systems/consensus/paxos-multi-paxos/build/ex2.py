# Exercise 2: two of three acceptors hold T1, but under different numbers. Is T1 chosen?
from step3 import Group

g = Group(3)                                     # 1 and 3 want T1, 2 and 4 want T2
g.ask(1, 0), g.ask(1, 1), g.tell(1, 0)           # number 1: only S1 notes T1
g.ask(2, 1), g.ask(2, 2), g.tell(2, 1)           # number 2: S2 and S3 know nothing. Only S2 notes T2
g.ask(3, 0), g.ask(3, 2), g.tell(3, 2)           # number 3: S1 shows T1. Only S3 notes it
print("on the disks:", ", ".join(f"{v.name} {v.value} under {v.ballot}" for v in g.voters), "| chosen:", g.chosen() or "nothing")
g.ask(4, 0), g.ask(4, 1)                         # number 4 hears T1 under 1 and T2 under 2
g.tell(4, 0), g.tell(4, 1)
print("after number 4:", ", ".join(f"{v.name} {v.value} under {v.ballot}" for v in g.voters), "| chosen:", *g.chosen())
assert g.chosen() == {"T2"}
