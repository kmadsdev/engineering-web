# Two gateways use their own clocks for one shared bucket. One clock is ahead. Run: python3 clock.py
def run(skew_ms, rule, seconds=10, rate=100, size=200):
    """1,000 requests/s, in turn over two gateways. Whole numbers: 1 token = 10,000 parts, time in tenths of a ms."""
    tokens, last, passed = size * 10_000, 0, 0
    for i in range(seconds * 1000):
        true = i * 10
        now = true + (round(skew_ms * 10) if i % 2 and rule != "store" else 0)
        if rule == "tolerant" and last > now + 500: last = now    # 50 ms, with the clocks of two callers
        if rule in ("newest", "tolerant"): now = max(now, last)          # the note never gets an older time
        tokens = min(size * 10_000, tokens + max(0, now - last) * rate)
        last = now                                         # the published script: write my time, also an older one
        if tokens >= 10_000:
            tokens -= 10_000
            passed += 1
    return passed

def set_back(rule, back=5000, rate=100, size=200):
    """One honest shop, 50 requests every half second. After 1 s the clock of the store is 5 s behind."""
    tokens, last, refused = size * 1000, 0, 0                  # 1 token = 1,000 parts, time in ms
    for tick in range(17):
        now = tick * 500 - (back if tick >= 2 else 0)
        if rule == "tolerant" and last > now + 50: last = now  # too far ahead to be true: start from now
        if rule != "mine": now = max(now, last)
        tokens, last = min(size * 1000, tokens + max(0, now - last) * rate), now
        passed = min(50, tokens // 1000)
        tokens -= passed * 1000
        refused += 50 - passed
    return refused

if __name__ == "__main__":
    print("one clock ahead by      write my time      keep the newest      ask the store")
    for skew in 0, 1, 2, 5, 20, 5000:
        a, b, c = (run(skew, rule) for rule in ("mine", "newest", "store"))
        print(f"{skew:13} ms{a:14} pass{b:16} pass{c:14} pass")
    assert run(5000, "store") == 200 + 999
    # by hand, 5 ms: in every 2 ms the note's time goes 6 ms forward (1 + 5) and then back, which counts as 0
    assert run(5, "mine", 30) - run(5, "mine", 10) == 100 * 6 / 2 * 20
    assert run(50, "tolerant") < 1210 and run(60, "tolerant") == 10_000      # with two clocks the tolerance opens the hole again
    print()
    print("the only clock goes 5 s back, 850 honest requests:")
    a, b, c = (set_back(rule) for rule in ("mine", "newest", "tolerant"))
    print(f"write my time: {a} refused   keep the newest: {b} refused   the newest, if at most 50 ms ahead: {c} refused")
    assert a == c == 0 < b
