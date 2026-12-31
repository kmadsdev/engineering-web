# A seventh node joins: which slot is where, second by second. Computed, nothing is really copied.
# Run: python3 seventh.py
import sys
sys.path.insert(0, "build")
sys.dont_write_bytecode = True
from step1 import SIX, slot
from step2 import SEVEN

SLOT_MB, SPEED, GET_US = 200e9 / 16384 / 1e6, 100, 250      # MB per slot, MB/s, one question and its answer
order = SEVEN[7]                                            # node 1's slots first, then node 2's ...
done_at = {s: (i + 1) * SLOT_MB / SPEED for i, s in enumerate(order)}
home = {s: n for n, own in SIX.items() for s in own}
def owner(s, t):
    return 7 if s in done_at and done_at[s] <= t else home[s]
def counts(t):
    where = [owner(s, t) for s in range(16384)]
    return [where.count(n) for n in range(1, 8)]

if __name__ == "__main__":
    a, b = slot("cart:42"), slot("cart:53")
    end = max(done_at.values())
    print(f"one slot: {SLOT_MB:.1f} MB, {SLOT_MB / SPEED:.3f} s.  2,340 slots: {2340 * SLOT_MB / 1000:.1f} GB, {end:.1f} s")
    print(f"cart:42 is in slot {a}, cart:53 in slot {b}, number {order.index(b) + 1} on the way")
    known = 3                                               # the laptop's own list says: slot 7829 is on node 3
    print("     time   slots on node 1 to 7                       what happens")
    for t, what in ((0, "node 7 joins"), (1, "GET"), (390 * SLOT_MB / SPEED, "node 1 has given its share"),
                    (done_at[b], "slot 7829 arrives"), (100, "GET"), (101, "GET"), (end, "the last slot arrives")):
        if what == "GET":
            now = owner(b, t)
            trips = 1 if now == known else 2
            what = f"GET cart:53 -> node {known}" + ("" if trips == 1 else f": MOVED -> node {now}") + f", {trips * GET_US} us"
            known = now
        print(f"{t:7.2f} s   {' '.join(f'{c:4}' for c in counts(t))}   {what}")
    assert owner(a, 0) == owner(a, end) == 6 and counts(end) == [len(s) for s in SEVEN.values()]
