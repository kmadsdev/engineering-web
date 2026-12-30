# Prints the two slow motions of the page. Run: python3 slowmotion.py        (350 requests of one shop at once)
#                                           or: python3 slowmotion.py race  (two gateways and the last token)
import math, sys
RATE, SIZE = 100, 200

def burst():
    tokens, last, waiting = SIZE, 0, 350
    print("t in ms   what happens                      pass  refused  tokens  next token in")
    def row(t, what, ask=0):
        nonlocal tokens, last, waiting
        tokens, last = min(SIZE, tokens + (t - last) * RATE / 1000), t
        ok = min(ask, int(tokens))
        tokens -= ok
        waiting -= ok
        wait = 0 if tokens >= 1 else (1 - tokens) / RATE * 1000
        print(f"{t:7,}   {what:32}{ok:6}{ask - ok:9}{tokens:8.0f}{wait:12.0f} ms")
        return wait
    row(0, "request 1", 1)
    row(0, "requests 2 to 200", 199)
    wait = row(0, "requests 201 to 350", 150)
    retry_after = math.ceil(wait / 1000)                   # the header knows only whole seconds
    row(10, "nobody asks")
    row(500, "nobody asks")
    row(retry_after * 1000, f"Retry-After: {retry_after} is over", waiting)
    row(1500, "the last 50 come back", waiting)
    row(3500, "nobody asks")
    assert (waiting, tokens) == (0, SIZE)

def race(way=0.125):                                       # ms from a gateway to the store
    events = []
    for gateway, start in ("A", 0.0), ("B", 0.1):
        events += [(start, f"gateway {gateway} sends GET", None), (start + way, "", (gateway, "GET")),
                   (start + 2 * way, f"{gateway} sees 1, says yes and sends SET 0", None), (start + 3 * way, "", (gateway, "SET"))]
    tokens, seen, passed = 1, {}, 0
    print("t in ms   what happens                               tokens in the store")
    for t, what, at_store in sorted(events, key=lambda e: e[0]):
        if at_store:
            gateway, command = at_store
            if command == "GET": seen[gateway] = tokens
            else: tokens, passed = seen[gateway] - 1, passed + 1
            what = f"the store does {gateway}'s {command}"
        print(f"{t:7.3f}   {what:43}{tokens:12}")
    print(f"{passed} requests passed with 1 token")
    assert passed == 2

race() if sys.argv[1:] == ["race"] else burst()
