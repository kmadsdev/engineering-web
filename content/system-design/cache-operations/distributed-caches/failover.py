"""When do 12 nodes agree that one of them is dead? The rules of cluster_legacy.c (Redis 8.12.2), step by step.
Run: python3 failover.py [node timeout in ms] [cut]. A simulation of the rules with ticks of 100 ms, not a measurement.
With "cut", node 3 stays alive behind a broken network, and the question is who stops first."""
import random, sys

N, PRIMARIES, DEAD, COPY = 12, 6, 2, 8               # nodes 0-5 are primaries, 6-11 their copies

def run(timeout, seed, cut=False):
    rnd = random.Random(seed)
    pong = [[rnd.uniform(-timeout / 2, 0) for _ in range(N)] for _ in range(N)]
    ping = [[None] * N for _ in range(N)]            # an unanswered ping, and when it left
    suspect, reports = [None] * N, [set() for _ in range(N)]
    phase = [rnd.uniform(0, 100) for _ in range(N)]
    death, tick, log = 30_000, 0, {}
    vote_at = None

    def message(a, b, now):                          # a's packet to b: gossip about 3 others, and always about suspects
        for k in rnd.sample(range(N), 3):
            if k not in (a, b) and ping[b][k] is None and not reports[b] and suspect[b] is None:
                pong[b][k] = max(pong[b][k], pong[a][k] // 1000 * 1000)
        if a < PRIMARIES and suspect[a] is not None:
            reports[b].add(a)

    while True:
        for i in sorted(range(N), key=phase.__getitem__):
            now = tick * 100 + phase[i]
            gone = now >= death                      # nobody hears node 3 any more, and it hears nobody
            if i == DEAD and gone and not cut:
                continue
            due = [j for j in range(N) if j != i and ping[i][j] is None and now - pong[i][j] > timeout / 2]
            if tick % 10 == i % 10:                  # once a second: of five random nodes the one not heard of for longest
                some = [j for j in rnd.choices(range(N), k=5) if j != i and ping[i][j] is None]
                if some:
                    due.append(min(some, key=lambda j: pong[i][j]))
            for j in set(due):
                if gone and DEAD in (i, j):
                    ping[i][j] = now
                else:
                    message(i, j, now)
                    message(j, i, now)
                    pong[i][j] = now
            if i == DEAD and gone:                   # a primary stops when it suspects so many that no majority is left
                silent = sum(ping[i][j] is not None and now - ping[i][j] > timeout for j in range(PRIMARIES))
                if PRIMARIES - silent < PRIMARIES // 2 + 1:
                    log.setdefault("node 3 stops", now - death)
                continue
            if ping[i][DEAD] is not None and suspect[i] is None and now - ping[i][DEAD] > timeout:
                suspect[i] = now
                log.setdefault("first suspicion", now - death)
            if "FAIL" not in log and suspect[i] is not None and len(reports[i] | ({i} if i < PRIMARIES else set())) >= PRIMARIES // 2 + 1:
                log["FAIL"] = now - death
                vote_at = now + 500 + rnd.uniform(0, 500)
            if i == COPY and vote_at and now >= vote_at:
                log.setdefault("new primary", now + 1 - death)  # one round trip for the votes
        if "new primary" in log and (not cut or "node 3 stops" in log):
            return log
        tick += 1

if __name__ == "__main__":
    timeout = int(sys.argv[1]) if len(sys.argv) > 1 else 15_000
    if "cut" in sys.argv:
        runs = [run(timeout, seed, cut=True) for seed in range(300)]
        print(f"node timeout {timeout / 1000:g} s, node 3 cut off 300 times")
        for name in ("node 3 stops", "new primary"):
            s = sorted(log[name] / 1000 for log in runs)
            print(f"  {name:13} after {s[0]:.1f} s at best, {s[150]:.1f} in the middle, {s[-1]:.1f} at worst")
        both = [gap for log in runs if (gap := log["node 3 stops"] - log["new primary"]) > 0]
        print(f"  two primaries at once in {len(both)} runs, for {max(both, default=0) / 1000:.1f} s at most")
        sys.exit()
    runs = sorted((run(timeout, seed) for seed in range(300)), key=lambda log: log["new primary"])
    s = [log["new primary"] / 1000 for log in runs]
    print(f"node timeout {timeout / 1000:g} s, 300 deaths: a new primary after {s[0]:.1f} s at best, {s[150]:.1f} in the middle, {s[-1]:.1f} at worst")
    assert timeout + 500 < s[0] * 1000 and s[-1] * 1000 < 1.5 * timeout + 4000
    for name, ms in runs[150].items():
        print(f"  the run in the middle: {name:16} {ms / 1000:6.2f} s")
    print("seconds  " + " ".join(f"{s[min(15 * k, 299)]:.1f}" for k in range(21)))
