# The same 60 seconds of one shop through four limiters, all set to 100 requests/s. Run: python3 limiters.py
from collections import deque

def traffic():
    """Times in ms. 40/s all the time, 350 at once, 15 s of a script gone wild, and 200 around the edge of a second."""
    t = [i * 25 for i in range(2400)] + [10_000] * 350
    t += [25_000 + i * 2.5 for i in range(6000)] + [50_990] * 100 + [51_010] * 100
    return sorted(t)

def token_bucket(times, rate=0.1, size=200):              # rate per ms
    tokens, last = size, 0
    for t in times:
        tokens, last = min(size, tokens + (t - last) * rate), t
        if tokens >= 1 - 1e-9:
            tokens -= 1
            yield t, 0
def leaky_queue(times, rate=0.1, room=200):               # passes everything at an even pace, or refuses
    free_at = 0
    for t in times:
        start = max(t, free_at)
        if (start - t) * rate < room:
            free_at = start + 1 / rate
            yield start, start - t
def fixed_window(times, limit=100, window=1000):
    now, count = -1, 0
    for t in times:
        if t // window != now:
            now, count = t // window, 0
        if count < limit:
            count += 1
            yield t, 0
def sliding_counter(times, limit=100, window=1000):       # last window counts for the part that still overlaps
    now, count, before = -1, 0, 0
    for t in times:
        w = t // window
        if w != now:
            before = count if w == now + 1 else 0
            now, count = w, 0
        if before * (1 - t % window / window) + count + 1 <= limit + 1e-9:
            count += 1
            yield t, 0

def worst(moments, span):
    """The most requests in any stretch of `span` ms."""
    q, most = deque(), 0
    for t in sorted(moments):
        q.append(t)
        while t - q[0] >= span: q.popleft()
        most = max(most, len(q))
    return most

LIMITERS = {"token bucket, 100/s and 200": token_bucket, "leaky bucket, 100/s, queue of 200": leaky_queue,
            "fixed window, 100 per second": fixed_window, "sliding counter, 100 per second": sliding_counter}

if __name__ == "__main__":
    times = traffic()
    unkind = [999] * 100 + list(range(1000, 2000))           # 100 just before the edge, then one per ms
    print(f"{len(times):,} requests in 60 s{'passed':>21}{'refused':>9}{'of the 350':>12}{'worst 1 s':>11}{'worst 50 ms':>13}{'longest wait':>14}")
    for name, limiter in LIMITERS.items():
        out = list(limiter(times))
        burst = sum(1 for t, wait in out if t - wait == 10_000)
        moments = [t for t, _ in out]
        print(f"{name:37}{len(out):6}{len(times) - len(out):9}{burst:12}{worst(moments, 1000):11}{worst(moments, 50):13}{max(w for _, w in out) / 1000:12.2f} s")
    most = worst([t for t, _ in sliding_counter(unkind)], 1000)
    print(f"sliding counter, 100 requests 1 ms before the edge and then one per ms: {most} pass within 1 s")
    assert most == 199
