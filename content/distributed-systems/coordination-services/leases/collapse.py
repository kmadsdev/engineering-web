# collapse.py: everybody needs a new lease at once. A toy, not Amazon's numbers.
# The server handles 5 questions a millisecond in the order they came. Who waits over 1 s asks again.
import heapq
import sys
from collections import deque

PER_MS, LIMIT, EVERY, LEASE = 5, 1000, 3000, 10_000


def run(holders, cure, seconds=60, cure_at=30_000):
    """Returns how many hold a lease at each full second. cure: none, look, clear or limit."""
    until, asked = [0] * holders, [0] * holders   # end of each lease, time of the open question
    open_, queue = [True] * holders, deque((i, 0) for i in range(holders))
    due, held = [(LIMIT, i, 0) for i in range(holders)], []
    for now in range(seconds * 1000 + 1):
        if now % 1000 == 0:
            held.append(sum(u > now for u in until))
        while due and due[0][0] <= now:
            _, i, sent = heapq.heappop(due)
            if sent == asked[i]:                  # no answer in time, or time to renew: ask
                if cure == "limit" and now >= cure_at and len(queue) >= PER_MS * LIMIT // 2:
                    asked[i], open_[i] = -now, False              # told to come back later
                    heapq.heappush(due, (now + 200 + i % 1800, i, -now))
                    continue
                asked[i], open_[i] = now, True
                queue.append((i, now))
                heapq.heappush(due, (now + LIMIT, i, now))
        if cure in ("clear", "limit") and now == cure_at:
            queue.clear()
        work = PER_MS
        while work and queue:
            i, sent = queue.popleft()
            if cure == "look" and now - sent >= LIMIT:
                continue                          # nobody waits for this one anymore: no work
            work -= 1
            if open_[i] and sent == asked[i]:     # the answer arrives in time
                until[i], open_[i], asked[i] = sent + LEASE, False, -now - 1
                heapq.heappush(due, (sent + EVERY, i, -now - 1))
    return held


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
    rows = {c: run(n, c) for c in ("none", "look", "clear", "limit")}
    print("second   no cure   looks at the age   cleared at 30 s   cleared and limited")
    for s in (0, 1, 2, 5, 9, 12, 20, 30, 31, 32, 35, 40, 60):
        print(f"{s:6} {rows['none'][s]:9,} {rows['look'][s]:18,} {rows['clear'][s]:17,} {rows['limit'][s]:21,}")
    if n == 10_000:
        assert rows["look"][60] == rows["limit"][60] == n and rows["none"][60] == 0
