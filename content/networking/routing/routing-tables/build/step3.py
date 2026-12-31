# Step 3: two routers. Each one decides for itself, and the packet carries a counter.
# Run: python3 step3.py, or python3 step3.py blackhole, or python3 step3.py trace
import sys

from step1 import ROUTER_A, addresses, parse
from step2 import build, lookup

ROUTER_B = """
default via 203.0.113.244 dev core0 proto static
10.20.6.192/26 dev lan0 proto kernel scope link src 10.20.6.193
10.20.7.128/26 dev lan1 proto kernel scope link src 10.20.7.129
10.20.7.192/26 via 203.0.113.243 dev core0 proto static
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.242
"""
NAMES = {"203.0.113.244": "A", "203.0.113.242": "B"}
ONE_WAY = 100                                                      # ms between Frankfurt and Sao Paulo


def send(tables, address, ttl):
    """What happened, at which router, and how often the packet has crossed the line between A and B."""
    here, crossings = "A", 0
    while True:
        ttl -= 1                                                   # every router takes one off
        if ttl <= 0:
            return "time exceeded", here, crossings
        route = lookup(tables[here], address)
        if route is None or route["kind"] == "blackhole":
            return "thrown away", here, crossings
        if route.get("via") not in NAMES:
            return "passed on by " + route["dev"], here, crossings
        here, crossings = NAMES[route["via"]], crossings + 1


def world(cure=""):
    return {"A": build(parse(ROUTER_A)), "B": build(parse(ROUTER_B + cure))}


if __name__ == "__main__":
    mode = sys.argv[1] if sys.argv[1:] else ""
    if mode not in ("", "blackhole", "trace"):
        sys.exit("nothing, blackhole or trace")
    tables = world("blackhole 10.20.0.0/20" if mode == "blackhole" else "")
    if mode == "trace":                                            # traceroute: counter 1, 2, 3 ... and who answers?
        for ttl in range(1, 7):
            what, here, crossings = send(tables, int(addresses(["10.20.15.9"])[0]), ttl)
            back = 1 if here == "B" else 0                         # the answer has to cross the line too
            print(f"{ttl:2}  router {here}  {(crossings + back) * ONE_WAY:4} ms")
    else:
        for a in addresses(["10.20.7.130", "10.20.15.9", "198.51.100.80"]):
            what, here, crossings = send(tables, int(a), 64)
            print(f"{str(a):14} {what:20} at router {here}, crossed the line {crossings:2} times = {crossings * ONE_WAY} ms")
