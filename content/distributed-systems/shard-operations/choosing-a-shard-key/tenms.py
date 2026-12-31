# Ten milliseconds of Orchard: 200 questions, kind by kind, against four keys. Run: python3 tenms.py
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import KEYS, QUESTIONS, shards_asked, total
from step2 import shop_shares, slot

ORDERS = random.Random(10).choices(range(1, 500_001), weights=shop_shares(), k=200)       # the shop of each question


def per_shard(q, key):
    """How many of these questions each of the 16 shards works for."""
    first = sum(rate // 100 for rate, _ in list(QUESTIONS.values())[:list(QUESTIONS).index(q)])
    load = [0] * 16
    for i in range(first, first + QUESTIONS[q][0] // 100):
        shop = slot(f"shop:{ORDERS[i]}") % 16
        own = {"order_id": slot(f"order:{i}") % 16, "buyer_id": slot(f"buyer:{i}") % 16, "shop_id": shop, "created_at": 15}[key]
        n = shards_asked(q, key)
        for s in range(16) if n == 16 else {own} if n == 1 else {14, 15} if q != "place an order" else {own, shop}:
            load[s] += 1
    assert sum(load) == QUESTIONS[q][0] // 100 * shards_asked(q, key), (q, key, load)
    return load


if __name__ == "__main__":
    print(f"{'':26}{'in 10 ms':>9}" + "".join(f"{k:>12}" for k in KEYS))
    sums = dict.fromkeys(KEYS, 0)
    for q, (rate, _) in QUESTIONS.items():
        for k in KEYS:
            sums[k] += sum(per_shard(q, k))
        print(f"{q:26}{rate // 100:9}" + "".join(f"{sums[k]:12,}" for k in KEYS))
    assert all(sums[k] * 100 == total(k) for k in KEYS)
    print("shop_id, open one order, shard 0 to 15:", *per_shard("open one order", "shop_id"))
