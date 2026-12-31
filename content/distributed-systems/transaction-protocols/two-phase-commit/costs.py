# Messages, flushes, availability, and how often one row can be changed. Run: python3 costs.py
import math, random
from timeline import good, WAY, FLUSH

def commit(n):                                     # n shards that all write: question, vote, word, done
    return 4 * n, n + 1 + n                        # promises, C's line, the words

def abort(n, presumed):                            # one shard votes no, the others yes
    if presumed:                                   # C needn't write a no down, and nobody confirms it
        return n + n + (n - 1), n - 1
    return n + n + 2 * (n - 1), (n - 1) + 1 + 1 + (n - 1)      # promises, the no, C's no, the word at the others

SIGMA = math.log(12 / 0.9) / 2.3263                # a flush: half take up to 0.9 ms, 99 of 100 up to 12 ms
MEAN = 0.9 * math.exp(SIGMA ** 2 / 2)
SLOWER = 2 * MEAN * 0.5 * (1 + math.erf(SIGMA / 2))            # mean of the slower one of two flushes

def held(trip):                                    # mean time for which T1 keeps Ana's row
    return SLOWER + trip + MEAN + MEAN             # both promises, vote and word on their way, C's line, the word

if __name__ == "__main__":
    print("shards   commit: messages flushes   abort: messages flushes   presumed: messages flushes   all up at 99.9 % each")
    for n in (2, 3, 5, 10):
        c, a, p = commit(n), abort(n, False), abort(n, True)
        up = 0.999 ** (n + 1)                      # the shards and C
        print(f"{n:6}   {c[0]:16} {c[1]:7}   {a[0]:15} {a[1]:7}   {p[0]:18} {p[1]:7}   {up:9.2%}, {(1 - up) * 8760:5.1f} h a year without")
    assert commit(2) == (8, 5)

    rng = random.Random(1)
    flush = lambda: rng.lognormvariate(math.log(0.9), SIGMA)
    sim = sum(max(flush(), flush()) + 0.6 + flush() + flush() for _ in range(400_000)) / 400_000
    assert abs(sim / held(0.6) - 1) < 0.02         # the formula against 400,000 drawn transfers
    print(f"\nmean flush {MEAN:.2f} ms, the slower one of two {SLOWER:.2f} ms")
    print(f"{'one row, changes a second':44} row held   at most")
    for name, ms in (("one commit on one shard", MEAN), ("two phases, all in one room", held(0)), ("two phases, 0.6 ms round trip", held(0.6)),
                     ("two phases, 90 ms round trip (Frankfurt)", held(90))):
        print(f"{name:44} {ms:6.2f} ms {1000 / ms:7.0f}/s")
    doubt = SLOWER - MEAN + 0.6 + MEAN
    print(f"in doubt {doubt:.2f} ms on average: with 40 payments a second on one row it's in doubt {40 * doubt / 1000:.0%} of the time")

    write = 2 * WAY + FLUSH                        # one line in two of three copies, the flushes at the same time
    print(f"\none line alone {FLUSH} ms, in 2 of 3 copies {write:.1f} ms")
    for name, flush in (("three machines", FLUSH), ("three groups of 3 copies", write)):
        *_, line, told, done, end = good(flush=flush)
        print(f"{name:25} committed after {line:.1f} ms, row held {done - WAY:.1f} ms, end after {end:.1f} ms")
