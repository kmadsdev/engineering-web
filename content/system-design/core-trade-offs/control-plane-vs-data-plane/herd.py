"""400 proxies have lost their tables and come back at once. Run: python3 herd.py
Three control nodes send 750 MB/s together, shared evenly by all open calls.
A proxy wants 20 MB, hangs up after 5 s, throws away what it has, and tries again."""
import random

N, SIZE, SPEED, LIMIT, DT = 400, 20.0, 750.0, 5.0, 0.01


def run(first, again, places=N, seconds=600, limit=LIMIT):
    """first(rng) = wait before the first call, again(rng, n) = wait after the n-th failure."""
    rng = random.Random(17)
    call_at = [first(rng) for _ in range(N)]
    line, open_, fails, done, sent, curve = [], {}, [0] * N, 0, 0.0, []
    for step in range(int(seconds / DT)):
        t = step * DT
        for i in range(N):
            if call_at[i] is not None and call_at[i] <= t:
                line.append(i); call_at[i] = None
        while line and len(open_) < places:
            open_[line.pop(0)] = [0.0, t]
        share = min(SPEED / len(open_), SPEED / 3) * DT if open_ else 0      # one call sits on one node
        for i in list(open_):
            open_[i][0] += share; sent += share
            if open_[i][0] >= SIZE - 1e-9:
                del open_[i]; done += 1
            elif t + DT - open_[i][1] >= limit - 1e-9:
                del open_[i]; fails[i] += 1
                call_at[i] = t + again(rng, fails[i])
        curve.append((t + DT, done))
        if done == N:
            break
    return dict(curve=curve, done=done, end=curve[-1][0], fails=sum(fails), sent=sent)


WAYS = {
    "all at once, again at once": (lambda r: 0.0, lambda r, n: 0.0, N),
    "random wait only after a failure": (lambda r: 0.0, lambda r, n: r.uniform(0, min(30, 0.5 * 2 ** n)), N),
    "random wait before the first call": (lambda r: r.uniform(0, 30), lambda r, n: r.uniform(0, min(30, 0.5 * 2 ** n)), N),
    "30 at a time, the rest in line": (lambda r: 0.0, lambda r, n: 0.0, 30),
}
RESULTS = {name: run(*way) for name, way in WAYS.items()}

if __name__ == "__main__":
    print(f"by hand: {N} x {SIZE:.0f} MB = {N*SIZE:.0f} MB, at {SPEED:.0f} MB/s {N*SIZE/SPEED:.1f} s."
          f" After {LIMIT:.0f} s each has {SPEED*LIMIT/N:.1f} of {SIZE:.0f} MB")
    print(f"\n{'':<36}{'served':>7}{'after':>8}{'hang-ups':>10}{'sent':>9}")
    for name, r in RESULTS.items():
        after = f"{r['end']:.0f} s" if r["done"] == N else "never"
        print(f"{name:<36}{r['done']:>7}{after:>8}{r['fails']:>10}{r['sent']/1000:>6.0f} GB")
    a = RESULTS["all at once, again at once"]
    assert a["done"] == 0 and a["end"] > 599
    assert abs(RESULTS["30 at a time, the rest in line"]["end"] - N * SIZE / SPEED) < 0.3
    print("\n'never' was watched for 600 s")
