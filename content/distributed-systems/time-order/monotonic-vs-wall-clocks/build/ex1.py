# Exercise 1: a wait of one second on the wall clock, and somebody corrects the clock by an hour after 400 ms.
from step2 import Machine, wait
HOUR = 3_600_000
for turn in (-HOUR, +HOUR):
    m = Machine()
    true, _ = wait(m, m.wall, 1000, {400: lambda: m.step(turn)})
    print(f"hand turned by {turn:+10,} ms   the wait takes {true:9,.0f} ms")
