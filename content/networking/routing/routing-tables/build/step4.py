# Step 4: the book and the wall. All offers stand in the book (RIB), the best one per prefix hangs on the wall (FIB).
# Run: python3 step4.py, or python3 step4.py 5 for a wall with five places
import sys

from step1 import addresses, longest, parse

DISTANCE = {"kernel": 0, "static": 1, "ospf": 110, "bgp": 200}     # whom we believe first (bgp: from inside the company)
BOOK = """
default via 192.0.2.1 dev wan0 proto static
10.0.0.0/8 via 203.0.113.241 dev core0 proto static metric 10
10.20.0.0/20 via 203.0.113.241 dev core0 proto bgp metric 5
10.20.0.0/20 via 203.0.113.242 dev core0 proto ospf metric 20
10.20.0.0/20 via 203.0.113.245 dev core0 proto ospf metric 30
192.0.2.0/30 dev wan0 proto kernel scope link src 192.0.2.2
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.244
10.20.7.192/26 via 203.0.113.243 dev core0 proto static metric 100
"""
CARDS = {"203.0.113.241": "00:00:5e:00:53:41", "203.0.113.242": "00:00:5e:00:53:42", "203.0.113.243": "00:00:5e:00:53:43"}


def choose(book):
    best = {}
    for net, length, route in book:                                # only offers for the SAME prefix compete
        key = (DISTANCE[route["proto"]], int(route.get("metric", 0)))
        if (net, length) not in best or key < best[net, length][0]:
            best[net, length] = (key, route)
    return [(net, length, route) for (net, length), (_, route) in best.items()]


def frame(wall, address):
    route = longest(wall, int(address))
    if route is None:
        return "no route: thrown away"
    neighbor = route.get("via", str(address))                      # no "via": the receiver itself is on this cable
    cable = longest(wall, int(addresses([neighbor])[0]))           # the second lookup: where is the neighbor?
    return f"{route['prefix']:17} neighbor {neighbor:14} on {cable['dev']}, card {CARDS.get(neighbor, 'unknown, ask with ARP')}"


if __name__ == "__main__":
    size = sys.argv[1] if sys.argv[1:] else "512"
    if not size.isdecimal():
        sys.exit("the size of the wall is a number")
    book = parse(BOOK)
    routes = choose(book)
    wall, out = routes[:int(size)], routes[int(size):]
    print(f"{len(book)} offers in the book, {len(routes)} prefixes, {len(wall)} on the wall. Left out:", *[r[2]["prefix"] for r in out] or ["none"])
    for a in addresses(["10.20.7.200", "10.20.15.9", "203.0.113.250"]):
        print(f"{str(a):14}", frame(wall, a))
