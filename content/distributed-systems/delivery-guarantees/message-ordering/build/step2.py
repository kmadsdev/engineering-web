# Step 2: a pile per worker. The number of the order decides which pile a slip goes to.
from collections import deque
from step1 import EVENTS, Shop, run, work

def deal(events, n):
    piles = [deque() for _ in range(n)]
    for order, event in events:
        piles[order % n].append((order, event))        # same order, same pile
    return piles

if __name__ == "__main__":
    shop, piles = Shop(), deal(EVENTS, 2)
    run([(work, "Cyril", piles[1], shop), (work, "Priya", piles[0], shop)])
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status == {7001: "canceled", 7002: "paid", 7003: "created"}
