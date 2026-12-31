# Step 5: the test. Every service gets each event twice, late, and with a kill at each moment.
from step3 import *

RIGHT = 40                                           # 42 kettles, two orders. Typed by hand, not computed
RUNS = {"once": (7001, 7002), "in a row": (7001, 7001, 7002, 7002), "all again": (7001, 7002, 7001, 7002), "old one": (7001, 7002, 7001)}
MOMENTS = ("before", "inside", "between", "after")

def test(*services):
    print(" " * 12 + "".join(f"{name:>11}" for name in RUNS) + "     killed")
    for service in services:
        ends = [feed(service, orders)[-1] for orders in RUNS.values()]
        kills = {play(service, f"7001:{moment}", show=False) for moment in MOMENTS}
        ends.append(min(kills, key=lambda stock: (stock == RIGHT, stock)))        # the wrong one, if there is one
        print(f"{service.__name__:12}" + "".join(f"{stock:7} {'ok ' if stock == RIGHT else 'BAD'}" for stock in ends))

if __name__ == "__main__":
    main(globals(), lambda: test(Service, State, Versioned, Flagged))
