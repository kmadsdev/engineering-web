"""Break it: number the orders from 1, and let a stranger count and read. Run: python3 break.py"""
import random, secrets
from step1 import new_id

dice = random.Random(31)
shops = {"teapots": {}, "stranger": {}}              # who owns which order

def order_all(number_of):                            # 269 orders of the teapot shop between two of the stranger
    orders, mine = {}, []
    for n in range(4118, 4389):
        owner = "stranger" if n in (4118, 4388) else "teapots"
        public = number_of(n)
        orders[public] = {"owner": owner, "total": 100 * dice.randint(15, 200)}
        mine += [public] if owner == "stranger" else []
    return orders, mine

def get(orders, public, who, check_owner):
    order = orders.get(public)
    if order is None or (check_owner and order["owner"] != who):
        return 404                                   # the same answer for "not yours" and "doesn't exist"
    return 200

orders, (first, last) = order_all(lambda n: n)
print(f"numbers: my orders are {first} and {last}, so others ordered {last - first - 1} times in between")
print("numbers, nobody checks the owner:", sum(get(orders, n, "stranger", False) == 200 for n in range(first + 1, last)), "foreign orders read")
print("numbers, the owner is checked:   ", sum(get(orders, n, "stranger", True) == 200 for n in range(first + 1, last)), "read, but still counted")

orders, mine = order_all(lambda n: new_id("ord", dice.choice))
tries = sum(get(orders, new_id("ord", dice.choice), "stranger", False) == 200 for _ in range(100_000))
print("random ids, 100,000 guesses:     ", tries, "foreign orders read")
leaked = next(p for p, o in orders.items() if o["owner"] == "teapots")          # from a forwarded e-mail
print("random id, seen in an e-mail:    ", get(orders, leaked, "stranger", False), "without the check,", get(orders, leaked, "stranger", True), "with it")
