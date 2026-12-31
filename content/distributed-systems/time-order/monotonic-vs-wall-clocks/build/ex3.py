# Exercise 3: notice that somebody set the clock, without asking anybody. Look at wall - mono once a second.
from step4 import Machine
m = Machine(wall=18_000_000)
plan = {3: ("step", -1300), 6: ("step", 40), 8: ("sleep", 2000)}
last = m.wall() - m.mono()
for second in range(1, 11):
    if second in plan: getattr(m, plan[second][0])(plan[second][1])
    m.run(1000)
    now = m.wall() - m.mono()
    if abs(now - last) > 1: print(f"second {second:2d}: wall - mono moved by {now - last:+7,.0f} ms")
    last = now
