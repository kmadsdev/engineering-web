"""Exercise 2: how long may each step be late? Run: python3 ex2.py"""
from step1 import ARROWS, MINUTES
from step3 import longest
from step4 import rest

end = longest(MINUTES, ARROWS)[0]
flipped = [(then, first) for first, then in ARROWS]
until = rest(MINUTES, flipped)                # with all arrows turned round: the longest chain up to the end of a step
after = rest(MINUTES, ARROWS)                 # the longest chain from its start to the end of everything
for step in MINUTES:
    room = end - (until[step] - MINUTES[step]) - after[step]
    print(f"{step:9} starts at minute {until[step] - MINUTES[step]:2}, may be {room} minutes late")
