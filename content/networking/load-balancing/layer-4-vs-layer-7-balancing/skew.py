# 2,000 long connections, 100,000 requests a second, 40 backends that take 5,000 each. Ten of the clients are big.
# Run: python3 skew.py          the load of every backend: python3 skew.py all
import random, sys
BACKENDS, CONNS, TOTAL, LIMIT, BIG, BIG_RATE = 40, 2_000, 100_000, 5_000, 10, 3_000
SEED = 57                   # one order of arrival in which exactly one backend, number 17, gets two of the big clients
SMALL_RATE = (TOTAL - BIG * BIG_RATE) / (CONNS - BIG)

def loads(seed=SEED):
    order = [BIG_RATE] * BIG + [SMALL_RATE] * (CONNS - BIG)
    random.Random(seed).shuffle(order)                                  # who connects when is chance
    turn, few, count = [0.0] * BACKENDS, [0.0] * BACKENDS, [0] * BACKENDS
    for i, rate in enumerate(order):
        turn[i % BACKENDS] += rate                                      # layer 4: the next connection to the next backend
        j = min(range(BACKENDS), key=lambda b: count[b])                # layer 4: to the one with the fewest connections
        few[j] += rate; count[j] += 1
    assert abs(sum(turn) - TOTAL) < 1e-6 and max(count) == min(count) == 50
    return turn, few, [TOTAL / BACKENDS] * BACKENDS                     # layer 7: each request in turn

if __name__ == "__main__":
    turn, few, each = loads()
    if sys.argv[1:] == ["all"]:
        print("backend  requests/s"); [print(f"{i + 1:>7}  {x:>10,.0f}") for i, x in enumerate(turn)]
        sys.exit()
    print("what is dealt out             connections   busiest   its load   quietest   its load   over the limit")
    for name, x in (("connections, in turn", turn), ("connections, to the fewest", few), ("requests, in turn", each)):
        c = f"{CONNS // BACKENDS} each" if x is not each else "any"
        print(f"{name:<29}{c:>12}{max(x):>8,.0f}/s{max(x) / LIMIT:>10.0%}{min(x):>9,.0f}/s{min(x) / LIMIT:>10.0%}{sum(y > LIMIT for y in x):>13}")
    print(f"busiest: backend {turn.index(max(turn)) + 1}. Backends with a big client: {sum(x > 3000 for x in turn)}")
    alone = 1.0
    for k in range(BIG): alone *= (BACKENDS - k) / BACKENDS              # the next big client meets no other one
    tries = sum(max(loads(s)[0]) > LIMIT for s in range(1000))
    print(f"in {tries} of 1,000 orders of arrival at least one backend is over the limit, by chance alone {1 - alone:.0%}")
    print(f"by hand: small client {SMALL_RATE:.1f}/s, 50 small ones {50 * SMALL_RATE:,.0f}/s, one big and 49 small {BIG_RATE + 49 * SMALL_RATE:,.0f}/s, "
          f"two big and 48 small {2 * BIG_RATE + 48 * SMALL_RATE:,.0f}/s")
