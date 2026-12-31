# step2.py, step 2: how full is the fullest shard? 500,000 shops, the largest has 4 % of all orders. Run: python3 step2.py
import hashlib
from step1 import KEYS, QUESTIONS, SHARDS, shards_asked

SHOPS, STEEPNESS, SLOTS, TERABYTES = 500_000, 0.9133, 1024, 2


def slot(value):
    """A hash: the same value always gets the same one of 1,024 slots."""
    return int.from_bytes(hashlib.sha256(str(value).encode()).digest()[:8], "big") % SLOTS


def shop_shares():
    """Shop 1 is the largest, shop n has 1 / n^0.9133 of its orders. All shares together are 1."""
    size = [n ** -STEEPNESS for n in range(1, SHOPS + 1)]
    whole = sum(size)
    return [s / whole for s in size]


def fill(shares, place=lambda shop: [slot(f"shop:{shop}")]):
    """The share of all orders on each shard. place() names the slots over which a shop is spread."""
    shards = [0.0] * SHARDS
    for shop, share in enumerate(shares, 1):
        slots = place(shop)
        for s in slots:
            shards[s % SHARDS] += share / len(slots)
    return shards


def busiest(key, rows):
    """Queries a second on the busiest shard. A question that asks one shard asks the one with its rows."""
    load = [0.0] * SHARDS
    for q, (rate, known) in QUESTIONS.items():
        n = shards_asked(q, key)
        for i in range(SHARDS):
            if key == "created_at" and n < SHARDS:     # new orders, new lists, today's sales: the newest shard
                load[i] += rate if i == SHARDS - 1 else rate * (n - 1) * (i == SHARDS - 2)
            else:
                load[i] += rate if n == SHARDS else rate * n * rows[i]
    return max(load), sum(load) / SHARDS


if __name__ == "__main__":
    shares = shop_shares()
    assert abs(shares[0] - 0.04) < 0.0001
    by_shop, even = fill(shares), [1 / SHARDS] * SHARDS
    print("key          fullest shard        busiest shard, queries/s   mean of all")
    for key in KEYS:
        rows = by_shop if key == "shop_id" else even
        top, mean = busiest(key, rows)
        print(f"{key:11}{max(rows):7.1%} = {max(rows) * TERABYTES * 1000:3.0f} GB{top:23,.0f}{mean:19,.0f}")
    home = slot("shop:1") % SHARDS
    print(f"shop 1 lives on shard {home}, which holds {by_shop[home]:.1%}. "
          f"Shops 1 to 5: " + ", ".join(f"{s:.1%}" for s in shares[:5]))
