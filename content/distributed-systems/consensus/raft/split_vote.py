# How often do 5 Raft servers split the vote when the leader dies?
# Run: python3 split_vote.py     (standard library only, fixed seed, about 10 s)
#      python3 split_vote.py curve   the split rate for ten spreads, for the graph
#
# Model: the leader S1 is dead, 4 servers are alive, 3 votes are needed. All four
# heard the last heartbeat at the same moment (worst case). Each draws a timeout from
# [low, high) ms. At that moment it raises its term, flushes its own vote, and asks the
# others. A message takes a fixed one-way time, a server flushes a vote before it sends
# it. Logs are equal, nothing is lost, no PreVote.
import heapq
import random
import sys

ALIVE, NEED = 4, 3


def election(rng, low, high, one_way, flush):
    """Returns (ms until a leader exists, number of terms used)."""
    term = [7] * ALIVE            # highest term each server has seen
    votes = [set() for _ in range(ALIVE)]
    candidate = [False] * ALIVE
    timer = [0] * ALIVE           # version of the running timer, old ones are ignored
    queue, seq = [], 0

    def put(at, *event):
        nonlocal seq
        seq += 1
        heapq.heappush(queue, (at, seq, event))

    def restart_timer(s, now):
        timer[s] += 1
        put(now + rng.uniform(low, high), "timeout", s, timer[s])

    for s in range(ALIVE):
        restart_timer(s, 0.0)
    while True:
        now, _, event = heapq.heappop(queue)
        if event[0] == "timeout":
            _, s, version = event
            if version != timer[s]:
                continue
            term[s] += 1
            candidate[s], votes[s] = True, {s}      # it votes for itself
            restart_timer(s, now)
            for other in range(ALIVE):
                if other != s:
                    put(now + flush + one_way, "ask", other, s, term[s])
        elif event[0] == "ask":
            _, s, asker, t = event
            if t > term[s]:                         # new term: vote is free again
                term[s], candidate[s] = t, False
                restart_timer(s, now)
                put(now + flush + one_way, "vote", asker, s, t)
            # same term: this server already voted, for itself or for someone else
        else:
            _, s, voter, t = event
            if t == term[s] and candidate[s]:
                votes[s].add(voter)
                if len(votes[s]) >= NEED:
                    return now, t - 7


def table(runs=100_000):
    print("5 voters, leader dead, 4 alive, 3 votes needed,", f"{runs:,} elections per row")
    print("timeout ms  one-way ms  flush ms   split 1st term   median ms    p99 ms   max terms")
    rows = [(150, 300, 0.3, 0.9), (150, 300, 0.3, 12.0), (150, 300, 15.0, 0.9),
            (150, 155, 0.3, 0.9), (150, 151, 0.3, 0.9), (1000, 2000, 0.3, 0.9)]
    for low, high, one_way, flush in rows:
        rng = random.Random(7)
        results = [election(rng, low, high, one_way, flush) for _ in range(runs)]
        times = sorted(r[0] for r in results)
        split = sum(r[1] > 1 for r in results) / runs
        print(f"{low:>4}-{high:<5} {one_way:>11} {flush:>9} {split:>15.2%}"
              f" {times[runs // 2]:>12.1f} {times[int(runs * 0.99)]:>9.1f}"
              f" {max(r[1] for r in results):>11}")



def curve(runs=100_000):
    print("spread,simulated,formula")
    for spread in (5, 7, 10, 15, 20, 30, 50, 75, 100, 150):
        rng = random.Random(7)
        split = sum(election(rng, 150, 150 + spread, 0.3, 0.9)[1] > 1 for _ in range(runs)) / runs
        x = 1.2 / spread
        print(f"{spread},{100 * split:.3f},{100 * (6 * x**2 - 8 * x**3 + 3 * x**4):.3f}")


if __name__ == "__main__":
    curve() if "curve" in sys.argv else table()
