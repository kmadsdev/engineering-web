"""Every calc number of the page Message Queues, and the curves of its two graphs. Run: python3 arithmetic.py"""
import heapq
from math import exp, log
L, S = 116, 0.2                                  # receipts a second at the yearly peak, seconds of work
BACKLOG = L * 600                                # ten minutes without workers

def erlang_c(c, a):                              # share of receipts that find all c workers busy
    b = 1.0
    for k in range(1, c + 1): b = a * b / (k + a * b)
    return b / (1 - a / c * (1 - b))

def line_at(workers, minute):                    # receipts waiting, minutes after 20:00. Nobody works until 20:10
    if minute <= 10: return L * 60 * minute
    return max(0, BACKLOG - (workers / S - L) * 60 * (minute - 10))

def rush(prefetch, jobs=640, workers=32):        # workers connect one after the other, and each fills its hands
    left, held = jobs, []
    for _ in range(workers):
        take = min(prefetch, left); left -= take
        if take: held.append((S, take))          # time at which its next job ends, jobs in its hands
    heapq.heapify(held); end = 0
    while held:
        end, n = heapq.heappop(held)
        if left: left -= 1                       # one done, one new
        else: n -= 1
        if n: heapq.heappush(held, (end + S, n))
    return end

if __name__ == "__main__":
    print(f"busy workers {L * S:.1f} at the peak, {11.6 * S:.1f} on average, {46 * S:.1f} on the strongest evening of a week")
    print(f"backlog of 10 min {BACKLOG:,} receipts = {BACKLOG * 2e3 / 1e6:.0f} MB")
    for c in (23, 24, 25, 28, 32):
        a, spare = L * S, c / S - L
        if spare <= 0: print(c, f"workers: the line grows by {-spare:.0f}/s"); continue
        p = erlang_c(c, a)
        print(f"{c} workers {c / S:.0f}/s, busy {a / c:.1%}, must wait {p:.1%}, mean wait {1000 * p * S / (c - a):.0f} ms, "
              f"p99 {1000 * max(0, log(p / 0.01)) * S / (c - a):.0f} ms, drain {BACKLOG / spare:.0f} s = {BACKLOG / spare / 60:.0f} min")
    print(f"workers for a drain in 30 min: {(L + BACKLOG / 1800) * S:.1f}")
    print("rush of 640, seconds by prefetch:", ", ".join(f"{p}: {rush(p):.0f}" for p in (1, 5, 10, 20, 50, 100, 200, 640)))
    for work in (0.2, 0.002, 0.0002): print(f"work {1000 * work:g} ms: idle {0.0006 / (work + 0.0006):.1%}, prefetch to fill the trip {1 + 0.0006 / work:.3g}")
    print(f"one worker with the whole backlog: {BACKLOG * S / 3600:.1f} h. The last of 100 waits {99 * S:.1f} s")
    print(f"1 statement in 100: mean {0.99 * S + 0.01 * 30:.3f} s, busy {L * (0.99 * S + 0.3):.1f}, statements {L * 0.01 * 30:.1f}, receipts {0.99 * L * S:.1f}")
    mean = 0.99 * S + 0.3; done = 32 / mean
    print(f"one line, 32 workers: {done:.0f} a second finished, {32 * 0.3 / mean:.0f} workers hold a statement, the line grows by {L - done:.0f}/s")
    assert abs(0.99 * done * S + 0.01 * done * 30 - 32) < 1e-6      # the two kinds of work fill all 32 workers
    print(f"Level.io, 18,000 a minute more for 83 minutes: {18000 * 83:,}. 1 million at 34,000 - 18,000: {1e6 / 16000:.0f} min")
    print(f"100,000 waiting after {100000 / L:.0f} s, 120,000 in flight, dead rows of {100000 // 4 * 8192 / 1e6:.0f} MB")
    print(f"keepalive {7200 + 9 * 75} s = {(7200 + 675) / 3600:.1f} h, behind 30 s of deadline {30 * L:,} newer ones")
    print(f"login codes: 30 s of wait at {30 * 120:,} waiting, after {30 * 120 / 30:.0f} s. After 10 min {30 * 600 / 120:.0f} s")
    print(f"32 bytes for each of {BACKLOG:,}: {BACKLOG * 32 / 1e6:.1f} MB")
    assert BACKLOG == 69_600 and round(BACKLOG / (24 / S - L)) == 17_400 and line_at(24, 300) < 1 and 26 < BACKLOG / 44 / 60 < 27
    for p in (1, 5, 20, 50, 100, 640): assert abs(rush(p) - max(640 / 32, p) * S) < 1e-6    # the longest pair of hands decides
