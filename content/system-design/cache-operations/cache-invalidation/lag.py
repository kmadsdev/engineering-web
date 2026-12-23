"""How often does a reader put the old price back? Run: python3 lag.py"""
import math, random

DELETE, TO_ROW, TO_STORE, FAR = 58.0, 1.0, 2.0, 119.0    # ms: the delete arrives, a reader reaches the row, its copy is stored, the same by way of Sao Paulo
LAGS = [60, 70, 80, 100, 150, 200, 300, 500, 1000, 3000, 10000]

def once(rng, reads, lag, marker):
    """One price change. Returns (old copy left behind, readers sent to the far database)."""
    t, copy, first, sent = DELETE, False, None, 0
    while True:
        t += rng.expovariate(reads / 1000)
        if first is not None and t >= first: return copy, sent        # from here on everybody finds a copy
        old = t + TO_ROW < lag
        if marker and old: sent, ready = sent + 1, t + FAR            # sees 8 on the marker and 7 in the row
        else: copy, ready = old, t + TO_STORE                         # the last one to store wins
        first = ready if first is None else min(first, ready)

def share(reads, lag, marker=False, times=4000):
    rng = random.Random(f"{reads} {lag}")
    got = [once(rng, reads, lag, marker) for _ in range(times)]
    return sum(g[0] for g in got) / times, sum(g[1] for g in got) / times

def closed(reads, lag): return 1 - math.exp(-reads * max(0, lag - TO_ROW - DELETE) / 1000)

if __name__ == "__main__":
    print("lag (ms)  " + "".join(f"{f'{r} reads/s':>20}" for r in (1, 10, 620)) + "     with marker: wrong, asked far at 10 and 620 reads/s")
    for lag in LAGS:
        row = "".join(f"{share(r, lag)[0]:11.1%} ({closed(r, lag):6.1%})" for r in (1, 10, 620))
        (bad, few), (worse, many) = share(10, lag, marker=True), share(620, lag, marker=True)
        print(f"{lag:>8}  {row}   {max(bad, worse):18.0%} {few:14.1f} {many:6.1f}")
    assert abs(few - (1 + 10 * 0.119)) < 0.1 and abs(many - (1 + 620 * 0.119)) < 1
    assert abs(closed(10, 200) - (1 - math.exp(-1.41))) < 1e-12
    print("in brackets the closed form 1 - e^(-reads x (lag - 59 ms))")
    print("asked far with a long lag: the first reader, and all who come in its 119 ms: 1 + 10 x 0.119 = 2.2, 1 + 620 x 0.119 = 74.8")
