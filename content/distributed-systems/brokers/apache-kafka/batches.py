# How many clicks really share a batch? One collector of eight at the yearly peak, its clicks spread over 64 partitions on 6 brokers.
# When one batch for a broker is full or old enough, the sender takes the first batch of every partition of that broker along.
import random, sys

RATE, PARTS, BROKERS, FULL = 116000 / 8, 64, 6, 16      # 16 clicks of 1 KB fill 16,384 bytes


def run(linger, keyed, rate=RATE, seconds=20, seed=1):
    rng, now, end = random.Random(seed), 0.0, seconds * 1000
    open_, sticky, room = [dict() for _ in range(BROKERS)], rng.randrange(PARTS), FULL
    batches = requests = clicks = 0
    waits = 0.0

    def leave(b, t):
        nonlocal batches, requests, clicks, waits
        requests += 1
        for times in open_[b].values():
            batches += 1
            clicks += len(times)
            waits += sum(t - x for x in times)
        open_[b] = {}

    while now < end:
        now += rng.expovariate(rate / 1000)
        for b in range(BROKERS):                        # whose oldest click has waited long enough?
            oldest = min((ts[0] for ts in open_[b].values()), default=None)
            if oldest is not None and oldest + linger <= now:
                leave(b, oldest + linger)
        if keyed:
            p = rng.randrange(PARTS)
        else:                                           # no key: stay with one partition until a batch is full
            if room == 0:
                sticky, room = rng.randrange(PARTS), FULL
            p, room = sticky, room - 1
        mine = open_[p % BROKERS].setdefault(p, [])
        mine.append(now)
        if len(mine) == FULL:
            leave(p % BROKERS, now)
    return clicks / batches, batches / requests, requests / seconds / BROKERS * 8, waits / clicks


if __name__ == "__main__" and sys.argv[1:] == ["night"]:
    for linger in (5, 20, 50):
        c, b, r, w = run(linger, True, RATE / 10, 60)
        print(f"a tenth of the clicks, {linger:2} ms: {c:.1f} clicks per batch, {c * b:.1f} per request")
        assert abs(c * b - (1 + RATE / 10 / BROKERS * linger / 1000)) < 0.3
elif __name__ == "__main__":
    print("keys  linger   clicks per batch   batches per request   requests/s at one broker   mean wait")
    for keyed in (True, False):
        for linger in (5, 20, 50, 100):
            c, b, r, w = run(linger, keyed)
            print(f"{'yes' if keyed else 'no ':4}{linger:5} ms {c:14.1f} {b:19.1f} {r:22.0f} {w:17.1f} ms")
    c, b, r, w = run(5, True)
    node = RATE / BROKERS                               # by hand: a broker's first click opens the wait, then 5 ms pass
    assert abs(r - 8 * 1000 / (5 + 1000 / node)) / r < 0.02
    assert abs(c * b - node * (5 + 1000 / node) / 1000) / (c * b) < 0.02
