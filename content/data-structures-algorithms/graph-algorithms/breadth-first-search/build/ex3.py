"""Exercise 3: some steps are free. Free ones go to the front of the queue, the others to its end."""
from collections import deque


def search(roads, start):
    cost, queue = {start: 0}, deque([start])
    while queue:
        place = queue.popleft()
        for other, price in roads[place]:                # price is 0 or 1
            if other not in cost or cost[place] + price < cost[other]:
                cost[other] = cost[place] + price
                (queue.append if price else queue.appendleft)(other)
    return cost


roads = {"home": [("shop", 1), ("stairs", 0)], "stairs": [("cellar", 0)], "cellar": [("shop", 0), ("street", 1)],
         "shop": [("street", 1)], "street": []}
print(search(roads, "home"))
assert search(roads, "home") == {"home": 0, "stairs": 0, "cellar": 0, "shop": 0, "street": 1}
