# The arithmetic of the timers: Linux 6.18 (net/ipv4/tcp_timer.c, tcp_output.c,
# include/net/tcp.h, kernel/time/timer.c) and RFC 6298.
# Run: python3 timers.py          (or only one part: probe, waits, other)
import sys

RTO_MIN, RTO_MAX = 0.2, 120.0                        # seconds


def model(retries):
    """tcp_model_timeout(): waits of 0.2, 0.4 ... and never more than 120 s, added up."""
    return sum(min(RTO_MIN * 2 ** k, RTO_MAX) for k in range(retries + 1))


def ring(now, wait):
    """calc_wheel_index(): when a timer really rings, in ticks. The longer the wait, the coarser the step."""
    step = 1
    while wait >= 63 * step:
        step *= 8
    return ((now + wait) // step + 1) * step


def gives_up(rto, retries, hz, start):
    """The connection ends at the first ring that comes at least model() after the first repeat."""
    t, wait, first, repeats = start, round(rto * hz), None, 0
    while True:
        t = ring(t, wait)
        if first is not None and (t - first) / hz >= model(retries):
            return (t - start) / hz, repeats
        repeats, first, wait = repeats + 1, t if first is None else first, min(wait * 2, round(RTO_MAX * hz))


def ends(rto, retries, hz):
    """The earliest and the latest end: it depends on where the steps of the wheel lie."""
    all_ends = [gives_up(rto, retries, hz, start) for start in range(10 ** 6, 10 ** 6 + 4096, 3)]
    times, repeats = zip(*all_ends)
    few, many = min(repeats), max(repeats)
    return f"{min(times):.1f} to {max(times):.1f} s, {few if few == many else f'{few} or {many}'}"


def probe():
    print("path         RFC 6298    Linux timer    Linux probe,        Linux probe,")
    print("round trip     timer                    one segment out     several out")
    for rtt in (0.05, 20, 200):                          # ms, four deviations below 200 ms
        timer = rtt + 200
        print(f"{rtt:7} ms {max(1000, rtt):8} ms {timer:9} ms {min(2 * rtt + 200, timer):12} ms {min(2 * rtt + 2, timer):16} ms")


def waits():
    print("wait    1      2      3      4      5      6      7      8      9     10     11 ... 16")
    print("s   " + " ".join(f"{min(RTO_MIN * 2 ** k, RTO_MAX):6.1f}" for k in range(11)) + "  120.0")
    print("\nticks a second   tcp_retries2   lower bound   ends, repeats: first wait 204 ms     first wait 400 ms")
    for hz in (250, 1000):
        for r in (5, 8, 15):
            print(f"{hz:14} {r:14} {model(r):11.1f} s {ends(0.204, r, hz):>36} {ends(0.4, r, hz):>25}")
    assert ring(10 ** 6, 30000) - 10 ** 6 in range(30000, 30513)       # 120 s at 250 ticks: at most 2.048 s late
    assert round(model(15), 1) == 924.6 and round(model(8), 1) == 102.2


def other():
    print(f"keepalive, defaults: 7200 + 9 x 75 = {7200 + 9 * 75} s = {(7200 + 9 * 75) / 3600:.2f} h")
    for name, rate in (("1 Gbit/s", 1e9), ("10 Gbit/s", 1e10), ("100 Gbit/s", 1e11)):
        print(f"numbers start again at {name}: 2^32 / {rate / 8:,.0f} = {2 ** 32 / (rate / 8):.2f} s")
    fragments = 17 * 32 * 1024
    print(f"SACK Panic: 17 x 32,768 / 8 = {fragments // 8:,}, in 16 bits {fragments // 8 % 65536:,}")
    print(f"200 ms at 10 Gbit/s = {0.2 * 1e10 / 8 / 1e6:.0f} MB, and 200 ms / 50 us = {0.2 / 50e-6:,.0f} round trips")


PARTS = {"probe": probe, "waits": waits, "other": other}
if not set(sys.argv[1:]) <= set(PARTS):
    sys.exit("Which part? probe, waits or other")
for name in sys.argv[1:] or PARTS:
    PARTS[name]()
