# At noon a topic gets 24 instead of 12 partitions, while its readers are behind. Run: python3 noon.py
import math, random

def murmur2(data):                                     # the hash of Kafka's Java client
    m, mask = 0x5BD1E995, 0xFFFFFFFF
    h, full = 0x9747B28C ^ len(data), len(data) // 4 * 4
    for i in range(0, full, 4):
        k = int.from_bytes(data[i:i + 4], "little") * m & mask
        h = h * m & mask ^ (k ^ k >> 24) * m & mask
    if data[full:]:
        h = (h ^ int.from_bytes(data[full:], "little")) * m & mask
    h = (h ^ h >> 13) * m & mask
    return h ^ h >> 15

partition = lambda order, n: (murmur2(str(order).encode()) & 0x7FFFFFFF) % n
PAID, CANCEL, MEAN = 1_000_000 / 86_400, 0.03, 600     # paid orders per second, share canceled, mean seconds until then

def expected(lag, moved=0.5):
    return PAID * CANCEL * moved * MEAN * (1 - math.exp(-lag / MEAN) * (1 + lag / MEAN))

def noon(lag, rng):
    wrong, order, t = 0, rng.randrange(10**6, 9 * 10**6), -4.0 * 3600
    while t < 0:                                       # orders paid before noon (t = 0)
        t, order = t + rng.expovariate(PAID), order + 1
        if rng.random() < CANCEL:
            canceled = t + rng.expovariate(1 / MEAN)
            moved = partition(order, 12) != partition(order, 24)
            read_paid, read_canceled = t + lag, canceled + (0 if moved else lag)
            wrong += canceled > 0 and read_canceled < read_paid
    return wrong

if __name__ == "__main__":
    assert murmur2(b"21") == -973932308 & 0xFFFFFFFF and murmur2(b"foobar") == -790332482 & 0xFFFFFFFF
    for order in (7001, 7005):
        print(f"order {order}: partition {partition(order, 12)} of 12, {partition(order, 16)} of 16, {partition(order, 24)} of 24")
    clock = lambda t: "{:02}:{:02}:{:02}".format(*(int(43200 + t) // d % 60 for d in (3600, 60, 1)))
    paid, canceled, lag = -80, 190, 600                # order 7005, seconds from noon, and ten minutes behind
    assert canceled < paid + lag
    for t, text in sorted([(paid, "paid      written to partition 10"), (canceled, "canceled  written to partition 22, read at once"),
                           (0, "the topic gets 24 partitions"), (paid + lag, "paid      read from partition 10")]):
        print(f"  {clock(t)}  {text}")
    rng = random.Random(12)
    print("readers behind by   wrong orders, computed   simulated, mean of 40 noons")
    for lag in (1, 60, 600, 1800):
        runs = [noon(lag, rng) for _ in range(40)]
        print(f"{lag:>13} s {expected(lag):>19.1f} {sum(runs) / 40:>21.1f}   ({min(runs)} to {max(runs)})")
