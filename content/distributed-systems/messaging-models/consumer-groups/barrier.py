# How long do the healthy ones stand still when one member dies? Groups of 4, 40 and 400, three protocols.
# Set: a heartbeat every 3 s (new protocol: 5 s). One member in 100 sits in a slow job of 30 s and can't come before
# it's done. 2,000 deaths per size, checked by a formula. Run: python3 barrier.py
import random
BEAT, NEW_BEAT, SLOW, SHARE = 3.0, 5.0, 30.0, 0.01

def come(rng, beat):
    """Seconds from the end of the session until a member has heard of it and has its hands free."""
    left = rng.uniform(0, SLOW) if rng.random() < SHARE else 0.0      # what's left of a slow job
    return max(rng.uniform(0, beat), left)

def F(t, beat):                                                       # P(come <= t)
    return min(t / beat, 1) * (1 - SHARE + SHARE * min(t / SLOW, 1))

def last_of(n, beat):                                                 # mean of the latest of n: integral of 1 - F^n
    h = 0.005
    return sum((1 - F((i + .5) * h, beat) ** n) * h for i in range(int(SLOW / h)))

def group(size, runs=2_000, seed=79):
    rng, n = random.Random(seed), size - 1
    eager = late = new = 0.0
    for _ in range(runs):
        t = [come(rng, BEAT) for _ in range(n)]
        eager += max(t) - sum(t) / n                                  # each stops when it comes, all go on together
        late += max(t)
        new += sum(come(rng, NEW_BEAT) for _ in range(n)) / n
    return eager / runs, late / runs, new / runs

SIZES = (4, 40, 400)
if __name__ == "__main__":
    print("members   healthy partitions stand still     dead member's partitions wait (after the 45 s)")
    print("          eager   cooperative   new          eager, cooperative   new")
    for size in SIZES:
        eager, late, new = group(size)
        want = last_of(size - 1, BEAT)
        assert abs(late - want) < 0.05 * want + 0.05, (late, want)
        assert abs(eager - (want - last_of(1, BEAT))) < 0.05 * want + 0.05
        print(f"{size:>7}  {eager:5.1f} s       0.0 s     0.0 s            {late:5.1f} s       {new:5.1f} s")
    rng, n, cases = random.Random(40), 39, {False: [], True: []}
    for _ in range(20_000):
        left = [rng.uniform(0, SLOW) if rng.random() < SHARE else 0.0 for _ in range(n)]
        t = [max(rng.uniform(0, BEAT), x) for x in left]
        cases[max(left) > 0].append(max(t) - sum(t) / n)
    calm, slow = (sum(cases[k]) / len(cases[k]) for k in (False, True))
    print(f"40 members, by case: nobody slow {calm:.1f} s, somebody slow {slow:.1f} s")
    assert abs((0.99 ** 39 * calm + (1 - 0.99 ** 39) * slow) - group(40)[0]) < 0.4
    for size in SIZES:
        print(f"at least one of the other {size - 1} is in a slow job: {1 - (1 - SHARE) ** (size - 1):.0%}")
