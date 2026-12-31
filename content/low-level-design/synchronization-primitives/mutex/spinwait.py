"""Stare at the hook, go to sleep, or stare first and then sleep: what each costs. Run: python3 spinwait.py"""
TRIP = 5000                                        # ns, set: what it takes to sleep and to be woken

def cost(wait, stare):
    """ns lost if the lock becomes free after `wait`, and we stare at most `stare` before we go to sleep"""
    return wait if wait <= stare else stare + TRIP

if __name__ == "__main__":
    print("free after    only stare   only sleep   stare 5,000 ns, then sleep   times the better one")
    for wait in (100, 1000, 5000, 5100, 20_000, 1_000_000):
        both, best = cost(wait, TRIP), min(wait, TRIP)
        print(f"{wait:9,} {wait:13,} {TRIP:12,} {both:29,} {both / best:22.2f}")
    assert max(cost(w, TRIP) / min(w, TRIP) for w in range(1, 100_000)) == 2
