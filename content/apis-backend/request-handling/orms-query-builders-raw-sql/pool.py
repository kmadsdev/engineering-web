"""A pool of 20 connections, and a payment partner who is called while a transaction is open. Run: python3 pool.py"""
import heapq, random
POOL, WORK, PATIENCE = 20, 0.005, 5.0            # connections, seconds of statements per order, seconds a request waits

def capacity(partner):                           # Little's law: connections / seconds that each order keeps one
    return POOL / (WORK + partner)

def simulate(rate, partner, seconds=600):        # orders come at random times, first come, first served
    rng, free, now = random.Random(17), [0.0] * POOL, 0.0
    waits, refused = [], 0
    while now < seconds:
        now += rng.expovariate(rate)
        start = max(now, free[0])
        if start - now > PATIENCE:
            refused += 1
            continue
        heapq.heapreplace(free, start + WORK + partner)
        waits.append(start - now)
    waits.sort()
    return waits[len(waits) // 2] * 1000, waits[int(len(waits) * 0.99)] * 1000, 100 * refused / (len(waits) + refused)

if __name__ == "__main__":
    assert round(capacity(0.160)) == 121 and round(capacity(0)) == 4000
    print("the partner  room for   at 46 orders/s               at 116 orders/s")
    print("answers in   orders/s   wait p50, p99 ms  refused    wait p50, p99 ms  refused")
    for partner in (0, 0.160, 0.200, 0.400, 0.500, 2.0):
        cells = []
        for rate in (46, 116):
            p50, p99, refused = simulate(rate, partner)
            cells.append(f"{p50:7,.0f} {p99:7,.0f}  {refused:5.1f} %")
        print(f"{partner * 1000:7,.0f} ms {capacity(partner):9,.0f}   {cells[0]}      {cells[1]}")
