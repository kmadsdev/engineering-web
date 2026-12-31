# Step 1: a routing table as a list. Of all routes that fit, the one with the longest prefix wins.
# Run: python3 step1.py, or with addresses: python3 step1.py 10.20.7.200 10.99.0.1
import sys
from ipaddress import IPv4Address, IPv4Network

ROUTER_A = """
default via 192.0.2.1 dev wan0 proto static
10.0.0.0/8 via 203.0.113.241 dev core0 proto static metric 10
10.20.0.0/20 via 203.0.113.242 dev core0 proto ospf metric 20
10.20.7.192/26 via 203.0.113.243 dev core0 proto static metric 100
192.0.2.0/30 dev wan0 proto kernel scope link src 192.0.2.2
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.244
"""


def parse(text):
    routes = []
    for line in text.strip().splitlines():
        words = line.replace("default", "0.0.0.0/0").split()
        kind = words.pop(0) if words[0] == "blackhole" else "unicast"
        block = IPv4Network(words[0])                              # refuses 10.20.7.200/26: bits behind the prefix
        route = dict(zip(words[1::2], words[2::2]), prefix=words[0], kind=kind)
        routes.append((int(block.network_address), block.prefixlen, route))
    return routes


def fits(address, net, length):
    return (address ^ net) >> (32 - length) == 0                   # the first bits are the same


def longest(routes, address):
    found = [r for r in routes if fits(address, r[0], r[1])]
    return max(found, key=lambda r: r[1])[2] if found else None


def first(routes, address):                                        # wrong on purpose: the first line that fits
    return next((r[2] for r in routes if fits(address, r[0], r[1])), None)


def cheapest(routes, address):                                     # wrong on purpose: Rike's rule
    found = [r[2] for r in routes if r[1] and fits(address, r[0], r[1])]
    return min(found, key=lambda r: int(r.get("metric", 0)), default=longest(routes, address))


def addresses(words):
    try:
        return [IPv4Address(w) for w in words]
    except ValueError as e:
        sys.exit(f"not an address: {e}")


if __name__ == "__main__":
    words, rule = sys.argv[1:], longest
    if words and words[0] in ("first", "cheapest"):
        rule = {"first": first, "cheapest": cheapest}[words.pop(0)]
    for a in addresses(words or ["10.20.7.200", "10.20.7.130", "10.99.0.1", "198.51.100.80"]):
        r = rule(parse(ROUTER_A), int(a))
        print(f"{str(a):14} {r['prefix']:16} next {r.get('via', 'the receiver'):14} dev {r['dev']}")
