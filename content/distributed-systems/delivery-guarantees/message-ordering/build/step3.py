# Step 3: the blue is empty, so "7001 paid" fails at first. Say what the worker does: aside or park.
import sys
from collections import deque
from step1 import EVENTS, Shop, run
from step2 import deal

def work(name, pile, shop, park):
    waiting, blocked = deque(), set()                  # slips put aside, and orders that must wait
    while pile:
        order, event = pile.popleft()
        if (order, event) == (7001, "paid") or order in blocked:
            print(f"  {name:<6} {order} {event}: put aside")
            waiting.append((order, event))
            if park:
                blocked.add(order)                     # from now on everything of this order waits too
        else:
            shop.handle(name, order, event)
    for order, event in waiting:                       # the blue is here
        shop.handle(name, order, event)

if __name__ == "__main__":
    shop, piles, park = Shop(), deal(EVENTS, 2), {"aside": False, "park": True}[sys.argv[1]]
    run([(work, "Cyril", piles[1], shop, park), (work, "Priya", piles[0], shop, park)])
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status[7001] == ("canceled" if park else "paid")
