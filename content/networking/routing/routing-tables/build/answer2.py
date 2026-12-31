# Exercise 2: a VPN takes over without touching the default route. Run: python3 answer2.py
from step1 import ROUTER_A, addresses, longest, parse


def door(table, address):
    route = longest(parse(table), int(addresses([address])[0]))
    return f"{address:14} {route['prefix']:16} {route['dev']}" if route else f"{address:14} no route"


halves = "0.0.0.0/1 dev tun0\n128.0.0.0/1 dev tun0\n"
exception = "198.51.100.44/32 via 192.0.2.1 dev wan0\n"
for name, extra in (("two halves", halves), ("and one exception", halves + exception)):
    print(name)
    for a in ("198.51.100.80", "10.20.7.200", "198.51.100.44"):
        print(" ", door(ROUTER_A + extra, a))
