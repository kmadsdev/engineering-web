# How often a request meets a connection that the server is just closing.
# Run: python3 race.py
# Model: requests come at random (Poisson), the server closes after T seconds without one. A request fails
# if it leaves between half a round trip before the close and half a round trip after it.
import math

def share(rate, timeout, round_trip):           # of all requests on this connection
    return rate * math.exp(-rate * timeout) * round_trip

for where, timeout, round_trip in (("proxy to server", 5, 0.0005), ("browser to proxy", 75, 0.2)):
    print(f"{where}: closes after {timeout} s, round trip {round_trip * 1000:g} ms")
    for gap in (timeout / 10, timeout, timeout * 10):
        s = share(1 / gap, timeout, round_trip)
        print(f"  a request every {gap:5g} s: 1 in {round(1 / s):,}")
assert abs(share(1 / 5, 5, 0.0005) - 0.0005 / (5 * math.e)) < 1e-15   # the worst case: once per timeout
