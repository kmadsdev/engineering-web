"""The bill of Orchard Events: connections, memory, rows. Run: python3 capacity.py"""
import json
PER_DAY, NORMAL, LIMIT = 10_000_000, 0.2, 10
RATE = PER_DAY / 86400
ORDER = {"id": "ord_7Q2M9KX4", "status": "paid", "currency": "EUR", "total": 12990, "items": [{"sku": "MUG-01", "quantity": 2, "unit_price": 2495}, {"sku": "TEAPOT-03", "quantity": 1, "unit_price": 6500}, {"sku": "TEA-12", "quantity": 1, "unit_price": 1500}], "created_at": "2026-03-14T09:26:53Z"}
def event(data): return json.dumps({"id": "evt_5C8W2NTR", "type": "order.paid", "created_at": "2026-03-14T09:26:54Z", "data": data}, separators=(",", ":"))
FAT, THIN = event({"version": 7, "order": ORDER}), event({"version": 7, "order": "ord_7Q2M9KX4"})

def connections(share, limit=LIMIT, rate=RATE):
    """Little's Law: open = rate x duration. `share` of the calls run into the limit."""
    return rate * ((1 - share) * NORMAL + share * limit)

if __name__ == "__main__":
    print(f"rate                       {RATE:6.1f} a second")
    print("share that runs into the limit      connections with a limit of 3 s    5 s   10 s   30 s")
    for share in (0, 0.01, 0.05, 0.10, 1.0):
        print(f"{share:8.0%}{'':42}" + "".join(f"{connections(share, limit):7.0f}" for limit in (3, 5, 10, 30)))
    assert round(connections(0)) == 23 and round(connections(1)) == 1157 and round(connections(0.1)) == 137
    peak, big = 2.5 * RATE, 0.25 * RATE                     # the busiest minutes, and the biggest shop in them
    print(f"busiest minutes, {peak:.0f} a second: {connections(0, rate=peak):.0f} connections, with a silent biggest shop {connections(0.1, rate=peak):.0f}")
    print(f"the biggest shop outgrows its 10 connections above {10 / RATE / 0.1:.2f} s per answer, in the busiest minutes above {10 / big:.2f} s")
    assert round(connections(0, rate=peak)) == 58 and round(connections(0.1, rate=peak)) == 341
    print(f"fat event {len(FAT)} B, thin event {len(THIN)} B, the order alone {len(json.dumps(ORDER, separators=(',', ':')))} B")
    print(f"bodies per day, fat: {len(FAT) * PER_DAY / 1e9:.2f} GB, thin: {len(THIN) * PER_DAY / 1e9:.2f} GB")
    print(f"asking instead: 9,000 shops x every 10 s = {9000 / 10:.0f} questions a second, every 60 s = {9000 / 60:.0f}")
