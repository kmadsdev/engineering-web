# step4.py, step 4: the largest shop gets several slots, by the number of the order. Run: python3 step4.py
from step1 import SHARDS
from step2 import SLOTS, fill, shop_shares, slot

LARGE = {1: 4}                         # shop: number of parts. All others have one


def slots_of(shop, large=LARGE):
    """Neighboring slots lie on different shards, so the parts never meet."""
    return [(slot(f"shop:{shop}") + part) % SLOTS for part in range(large.get(shop, 1))]


def slot_of_order(shop, n, large=LARGE):
    slots = slots_of(shop, large)
    return slots[n % len(slots)]


if __name__ == "__main__":
    shares = shop_shares()
    print("parts of shop 1   fullest shard   its list asks   lists of all shops, shard queries/s")
    for parts in (1, 2, 4, 8, 16):
        rows = fill(shares, lambda shop: slots_of(shop, {1: parts}))
        lists = 6000 * (1 - shares[0]) + 6000 * shares[0] * parts
        print(f"{parts:8}{max(rows):18.1%} = {max(rows) * 2000:3.0f} GB{parts:10}{lists:20,.0f}")
    whole = fill(shares, lambda shop: slots_of(shop, {1: 1}))
    others = [r - (shares[0] if i == slot('shop:1') % SHARDS else 0) for i, r in enumerate(whole)]
    assert max(others) < max(whole)
    print(f"without shop 1 the fullest shard would hold {max(others):.1%}")
