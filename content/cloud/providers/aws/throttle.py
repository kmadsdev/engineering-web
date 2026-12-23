"""How the EC2 API slows a caller down: a bucket of tokens that refills (sizes from AWS's documentation).
Run: python3 throttle.py          python3 throttle.py poll"""
import sys

def run(calls_per_s, size, refill, want=None, seconds=None, tick=100):
    """Time in ticks of 1/100 s, tokens in 1/100. Returns the times of accepted calls and the number refused."""
    calls_at = lambda t: -(-calls_per_s * t // tick)       # calls made before tick t, evenly spread
    level, ok, refused, t = size * tick, [], 0, 0
    while (want and len(ok) < want) or (seconds and t < seconds * tick):
        for _ in range(calls_at(t + 1) - calls_at(t)):
            if level >= tick: level -= tick; ok.append(t / tick)
            else: refused += 1
        t += 1
        level = min(size * tick, level + refill)
    return ok, refused

def launches(batch, machines=600, calls_per_s=10):
    ok, refused = run(calls_per_s, 5, 2, want=machines // batch)
    return ok, refused

if __name__ == "__main__" and sys.argv[1:] == ["poll"]:
    print("30 programs, each asks once a second    first refusal    refused in the first minute")
    for name, size, refill in [("all machines, no filter", 50, 10), ("filtered by a tag", 100, 20), ("in pages, or by ID", 100, 100)]:
        ok, refused = run(30, size, refill, seconds=60)
        empty = f"{size / (30 - refill):.1f} s" if refill < 30 else "never"
        print(f"{name:39} {empty:>10}     {refused:>6} of {len(ok) + refused} ({refused / (len(ok) + refused):.0%})")
elif __name__ == "__main__":
    print("600 machines     calls    refused    last call accepted")
    for batch in (1, 10, 100, 600):
        ok, refused = launches(batch)
        assert abs(ok[-1] - max(0, (600 / batch - 5) / 2)) < 0.001     # the closed form
        print(f"{batch:>3} in a call   {600 // batch:>5}    {refused:>7}    {ok[-1]:>8.1f} s")
