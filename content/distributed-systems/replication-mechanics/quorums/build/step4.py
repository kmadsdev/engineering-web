# Step 4: try to break the rule. 20,000 writes with random delays and random closed servers for each W and R.
import random
from step2 import Copy, STORE

def story(rnd, w, r):
    """One write, then one read that starts right after it. True: old note, False: new one, None: no answer."""
    way = lambda: rnd.expovariate(1 / 0.3)                       # mean 0.3 ms, now and then far more
    copies = [Copy(name) for name in "ABC"]
    stored = {}
    for c in copies:
        if rnd.random() < 0.9:                                   # one copy in ten is closed for the write
            stored[c.name] = c.put(way(), 8, "18:00")
    yes = sorted(s + way() for s in stored.values())
    if len(yes) < w:
        return None                                              # too few yes: Ferran promises nothing
    done = yes[w - 1]
    awake = [c for c in copies if rnd.random() < 0.9]            # and one in ten is closed for the read
    if len(awake) < r:
        return None
    return max(c.see(done + way()) for c in rnd.sample(awake, r)) != (8, "18:00")

if __name__ == "__main__":
    print(" W  R  W+R>3   no answer   old note although the write was done")
    for w, r in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3)]:
        rnd = random.Random(1)
        results = [story(rnd, w, r) for _ in range(20_000)]
        old = results.count(True) / (len(results) - results.count(None))
        print(f"{w:2} {r:2}  {'yes' if w + r > 3 else 'no':5} {results.count(None) / len(results):10.1%} {old:12.1%}")
        assert (old == 0) == (w + r > 3)
