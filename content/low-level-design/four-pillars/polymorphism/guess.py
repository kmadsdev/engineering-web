# The guess "the same as last time": how often it's wrong, what that costs, and one wrong guess in slow motion.
import random
NS = 0.41                                            # one cycle at 2.44 GHz
BASE, PRICE = 2.2, 6.9                               # ns, from the rows for 2 and 16 kinds at random of kinds.c
def wrong(row): return sum(a != b for a, b in zip(row, row[1:])) / (len(row) - 1)
dice = random.Random(42)
print("kinds  wrong guesses  1 - 1/k   expected time")
for k in (2, 3, 4, 8, 16):
    share = wrong([dice.randrange(k) for _ in range(200_000)])
    assert abs(share - (1 - 1 / k)) < 0.005
    print(f"{k:5} {share:11.1%} {1 - 1 / k:10.1%} {BASE + (1 - 1 / k) * PRICE:9.2f} ns")
STEP, LOAD, RESTART = 3, 4, 9                        # cycles: a new door every 3, a load from the nearest cache, starting again
door3, door4 = 0, STEP
times = [("door 3 begins, guess rect_area", door3), ("door 4 begins, guess rect_area", door4), ("door 3: its card is here", door3 + LOAD),
         ("door 4: its card is here", door4 + LOAD), ("door 3: address = rect_area, right", door3 + 2 * LOAD), ("door 4: address = tri_area, wrong", door4 + 2 * LOAD),
         ("door 4: tri_area begins", door4 + 2 * LOAD + RESTART)]
assert times[-1][1] - door4 == 17 and abs(17 * NS - PRICE) < 0.1
print()
for what, cycle in times: print(f"{cycle * NS:4.1f} ns  cycle {cycle:2}  {what}")
