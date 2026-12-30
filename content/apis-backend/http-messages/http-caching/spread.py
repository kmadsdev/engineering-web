"""Who still sees the old price? 20,000 visitors look at one product every 20 s on average, through 40 edges.
The price changes at second 0. Run: python3 spread.py"""
import random
VISITORS, EDGES, GAP, LIFE, WARM, END = 20_000, 40, 20.0, 60.0, 200.0, 130

def run(browser, age_known, purge=None, seed=14):
    """browser: lifetime in the browser. age_known: the edge says how old its copy is. purge: seconds until it reaches the edges."""
    rnd = random.Random(seed)
    looks = []
    for v in range(VISITORS):
        t = -WARM + rnd.expovariate(1 / GAP)
        while t < END:
            looks.append((t, v))
            t += rnd.expovariate(1 / GAP)
    looks.sort()
    edge = [-WARM - (e + 0.5) / EDGES * LIFE for e in range(EDGES)]    # when each edge fetched its copy: evenly spread
    copy = [(-1e9, -1e9)] * VISITORS                                # (made, end) of the copy in each browser
    old, all_ = [0] * END, [0] * END
    last = 0
    for t, v in looks:
        made, end = copy[v]
        if t >= end:
            e = v % EDGES
            if t - edge[e] >= LIFE or (purge is not None and t >= purge > edge[e]):
                edge[e] = t
            made = edge[e]
            copy[v] = (made, (made if age_known else t) + browser)
        if t >= 0:
            all_[int(t)] += 1
            if made < 0:
                old[int(t)] += 1
                last = t
    return [100 * o / a for o, a in zip(old, all_)], sum(old), last

WAYS = {"edge 60, browser 60, Age kept": (60, True), "edge 60, browser 60, Age lost": (60, False),
        "edge 60, browser 0": (0, True), "edge 60, browser 0, purge": (0, True, 0.25)}
if __name__ == "__main__":
    seconds = (0, 15, 30, 45, 59, 75, 90, 105, 119)
    print("%-30s" % "old prices, % of all looks" + "".join("%6d s" % s for s in seconds) + "   old looks     last")
    for name, way in WAYS.items():
        share, total, last = run(*way)
        print("%-30s" % name + "".join("%8.1f" % share[s] for s in seconds) + "%12s %6.1f s" % (format(total, ","), last))
        if name in ("edge 60, browser 60, Age kept", "edge 60, browser 0"):     # by hand: the share falls in a line to 0 at 60 s
            assert last < 60 and abs(total - 1000 * 60 / 2) < 1500
        assert last < (0.25 if "purge" in name else 120)
