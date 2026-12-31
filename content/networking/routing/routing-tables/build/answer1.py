# Exercise 1: which line wins? Run: python3 answer1.py
from step1 import ROUTER_A, addresses, longest, parse


def door(table, address):
    route = longest(parse(table), int(addresses([address])[0]))
    return f"{address:14} {route['prefix']:16} {route['dev']}" if route else f"{address:14} no route"


for a in ("10.20.7.191", "10.20.7.192", "10.20.16.0", "192.0.2.3"):
    print(door(ROUTER_A, a))
