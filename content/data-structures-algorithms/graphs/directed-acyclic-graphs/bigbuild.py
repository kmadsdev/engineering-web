"""The reference build: 10,000 targets, 60,000 arrows. Run: python3 bigbuild.py"""
import heapq
import random
import statistics

TARGETS, ARROWS, CORES, SPAN = 10_000, 60_000, 64, 14 * 60

def make(seed=28):
    """Target i needs targets with smaller numbers: half its neighbors, half the shared libraries at the front."""
    rng, needs = random.Random(seed), [set() for _ in range(TARGETS)]
    for i in range(1, TARGETS):
        while len(needs[i]) < min(i, 6):
            near = rng.randrange(max(0, i - 800), i)
            needs[i].add(near if rng.random() < 0.5 else int(i * rng.random() ** 4))
    missing = ARROWS - sum(map(len, needs))
    while missing:                                      # the first six targets had too few to choose from
        i = rng.randrange(100, TARGETS)
        j = rng.randrange(i)
        if j not in needs[i]:
            needs[i].add(j)
            missing -= 1
    seconds = [rng.lognormvariate(0, 0.8) for _ in range(TARGETS)]
    return needs, seconds

def finish_times(needs, seconds):
    """If cores are never missing. The numbers are already a good order."""
    finish = []
    for i, s in enumerate(seconds):
        finish.append(s + max((finish[n] for n in needs[i]), default=0))
    return finish

def followers(needs):
    out = [[] for _ in needs]
    for i, ns in enumerate(needs):
        for n in ns:
            out[n].append(i)
    return out

def simulate(needs, seconds, out, cores):
    """A free core takes the ready target with the longest chain behind it."""
    rest = [0.0] * TARGETS
    for i in reversed(range(TARGETS)):
        rest[i] = seconds[i] + max((rest[o] for o in out[i]), default=0)
    open_ = [len(n) for n in needs]
    ready = [(-rest[i], i) for i in range(TARGETS) if not open_[i]]
    heapq.heapify(ready)
    clock, busy, done = 0.0, [], 0
    while ready or busy:
        while ready and len(busy) < cores:
            i = heapq.heappop(ready)[1]
            heapq.heappush(busy, (clock + seconds[i], i))
        clock, i = heapq.heappop(busy)
        done += 1
        for o in out[i]:
            open_[o] -= 1
            if not open_[o]:
                heapq.heappush(ready, (-rest[o], o))
    assert done == TARGETS
    return clock

def reached(out):
    """How many targets each one rebuilds, itself included: one bit per target, one walk from the back."""
    masks, count = [0] * TARGETS, [0] * TARGETS
    for i in reversed(range(TARGETS)):
        mask = 1 << i
        for o in out[i]:
            mask |= masks[o]
        masks[i], count[i] = mask, bin(mask).count("1")
    return count

def world():
    needs, seconds = make()
    factor = SPAN / max(finish_times(needs, seconds))   # the longest chain is set to 14 minutes
    seconds = [s * factor for s in seconds]
    return needs, seconds, followers(needs)

if __name__ == "__main__":
    needs, seconds, out = world()
    work, finish = sum(seconds), finish_times(needs, seconds)
    assert sum(map(len, needs)) == ARROWS and abs(max(finish) - SPAN) < 1e-6
    chain = [finish.index(max(finish))]
    while needs[chain[-1]]:
        chain.append(max(needs[chain[-1]], key=finish.__getitem__))
    print(f"work {work / 60:.0f} minutes, longest chain {SPAN / 60:.0f} minutes with {len(chain)} targets, work / chain = {work / SPAN:.1f}")
    print(f"one target: {work / TARGETS:.1f} s on average, {max(seconds):.0f} s the longest")
    print("cores  work/cores  simulated  at most   (minutes)")
    for cores in (1, 4, 16, 32, 64, 128, 256, 1024):
        t = simulate(needs, seconds, out, cores)
        assert max(work / cores, SPAN) - 1e-6 <= t <= (work - SPAN) / cores + SPAN + 1e-6
        print(f"{cores:5}  {work / cores / 60:10.1f}  {t / 60:9.1f}  {((work - SPAN) / cores + SPAN) / 60:7.1f}")
    slow = max(chain, key=seconds.__getitem__)
    left = max(finish_times(needs, [0 if i == slow else s for i, s in enumerate(seconds)]))
    print(f"the slowest target of the chain takes {seconds[slow]:.0f} s. Without it the longest chain is {SPAN - left:.0f} s shorter")
    hit = reached(out)
    print(f"rebuilt after one change: median {statistics.median(hit):,.0f}, mean {statistics.mean(hit):,.0f}, most {max(hit):,} targets")
    for i in (0, 100, 1000, 5000, 9000):
        print(f"  target {i:5,}: {hit[i]:6,}")
