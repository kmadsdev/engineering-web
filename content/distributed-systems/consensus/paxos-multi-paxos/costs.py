# What a decision costs: messages, flushes, time. And how many slots must be open at once. Run: python3 costs.py
# One way 0.3 ms, a flush 0.9 ms (p50), another region 90 ms there and back. The caller sits on one of the N servers.
import math, random

RTT, FLUSH, FAR = 0.6, 0.9, 90.0


def table():
    print("  N  may fail   two calls: messages  flushes    leader: messages  flushes")
    for n in (3, 5, 7):
        one_call = 2 * (n - 1)                                   # there and back, to all others
        print(f"{n:3}  {(n - 1) // 2:8}  {2 * one_call:20}  {2 * n:7}  {one_call:16}  {n:7}")


def window(rate, wait):
    return math.ceil(rate * wait / 1000)


def p99(disks, runs=200_000):
    """The leader's own disk starts at once, the four others one way later. Wait for any `disks` of the five."""
    rng, sigma, times = random.Random(32), math.log(12 / FLUSH) / 2.326, []
    for _ in range(runs):
        flush = [FLUSH * math.exp(rng.gauss(0, sigma)) for _ in range(5)]
        times.append(sorted([flush[0]] + [RTT + f for f in flush[1:]])[disks - 1])
    return sorted(times)[int(runs * 0.99)]


if __name__ == "__main__":
    table()
    near, far = RTT + FLUSH, FAR + FLUSH
    print(f"\ntwo calls: {2 * near:.1f} ms, leader: {near:.1f} ms, majority in another region: {far:.1f} ms")
    print("open slots   values/s at 1.5 ms   values/s at 90.9 ms")
    for w in (1, 10, 15, 100, 910):
        print(f"{w:10}   {w / near * 1000:18,.0f}   {w / far * 1000:19,.0f}")
    print(f"for 10,000 values a second: {window(10_000, near)} open slots nearby, {window(10_000, far)} with a far majority")
    print(f"p99 of a decision: {p99(3):.1f} ms with any 3 disks of 5, {p99(2):.1f} ms with any 2")
    assert window(10_000, near) == 15 and window(10_000, far) == 909
