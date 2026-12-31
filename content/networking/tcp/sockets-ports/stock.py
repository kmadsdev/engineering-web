# A proxy opens a connection per request to one backend port, and closes it first: 60 s of TIME_WAIT.
# Run: python3 stock.py, or python3 stock.py cures
import collections, sys
from search import Search, HALF

def run(rate=1000, seconds=180, rest=60):
    s, resting, rows = Search(), collections.deque(), []
    for t in range(seconds):
        ok = fail = tries = 0
        while resting and resting[0][0] <= t: s.free(resting.popleft()[1])
        for _ in range(rate):
            port, n = s.connect()
            tries += n
            if port is None: fail += 1
            else: ok += 1; resting.append((t + rest, port))
        rows.append((t, len(resting), ok, fail, tries / rate))
    return rows

if __name__ == "__main__":
    if sys.argv[1:] == ["cures"]:
        for name, ports, rest in (("as it is", 28232, 60), ("range 10000 to 65535", 55536, 60), ("two source addresses", 2 * 28232, 60),
                                  ("three source addresses", 3 * 28232, 60), ("five source addresses", 5 * 28232, 60), ("tcp_tw_reuse = 1", 28232, 1)):
            full = 1000 * rest / ports
            print(f"{name:<24}{ports:>7,} ports / {rest:>2} s = {ports / rest:>8,.1f}/s  {full:>4.0%} full  {'too few' if full > 1 else 'enough, but slow' if full > 0.5 else 'enough'}")
        slow = lambda rate: sum(r[4] > HALF for r in run(rate, 600)[120:]) / 480
        assert slow(334) > 0.2 and slow(200) == 0          # a third of the load still falls over the cliff, a fifth doesn't
        print(f"{'connections kept open':<24}1,000 a second x 0.005 s of work = {1000 * 0.005:.0f} busy at the same time")
    else:
        rows = run()
        for t, busy, ok, fail, tries in rows:
            if t in (0, 13, 14, 15, 27, 28, 29, 59, 60, 61, 88, 89, 119, 120): print(f"t = {t:>3} s  {busy:>6,} ports taken  {ok:>5,} opened  {fail:>5,} refused  {tries:>8,.0f} tries each")
        first = rows[:120]
        print(f"first 120 s: {sum(r[2] for r in first):,} opened, {sum(r[3] for r in first):,} refused")
        assert sum(r[2] for r in first) == 2 * 28232
