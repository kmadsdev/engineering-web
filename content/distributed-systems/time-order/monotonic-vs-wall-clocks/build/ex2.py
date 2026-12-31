# Exercise 2: "a negative duration becomes 0". Is that a cure?
from step2 import Machine
for turn in (-1300, -100, +1300):
    m = Machine(); start = m.wall()
    m.run(120); m.step(turn); m.run(80)
    d = m.wall() - start
    print(f"hand turned by {turn:+6,} ms   raw {d:+6,.0f} ms   after max(0, d) {max(0, d):5,.0f} ms   truth 200 ms")
