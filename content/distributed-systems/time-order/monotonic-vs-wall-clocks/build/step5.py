# Step 5: a time limit goes to a second machine, in three forms. 1,500 of 4,500 ms are used up.
from step4 import Machine

ROAD = 5                                  # ms on the way
shop = Machine(wall=18_000_000, mono=1_000_000)       # started 1,000 s ago, wall clock 1,300 ms fast
bank = Machine(wall=18_000_000 - 1300, mono=88_000)   # started 88 s ago, wall clock right

wall_end, mono_end = shop.wall() + 4500, shop.mono() + 4500
shop.run(1500); bank.run(1500)
left = mono_end - shop.mono()
shop.run(ROAD); bank.run(ROAD)            # the message travels

right = mono_end - shop.mono()
for form, believes in (("end on the wall clock", wall_end - bank.wall()),
                       ("reading of the counter", mono_end - bank.mono()),
                       ("time left", left)):
    print(f"{form:23s} the bank believes {believes:9,.0f} ms are left   wrong by {believes - right:+9,.0f} ms")
assert left - right == ROAD
