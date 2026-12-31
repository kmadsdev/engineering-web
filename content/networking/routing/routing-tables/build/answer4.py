# Exercise 4: the reverse path check. Run: python3 answer4.py
from step1 import addresses, longest, parse

SERVER = """
default via 198.51.100.1 dev eth0
198.51.100.0/24 dev eth0
10.30.0.0/24 dev eth1
"""


def let_in(table, sender, arrived_on, mode):
    best = longest(parse(table), sender)               # the way back to the sender
    return best is not None and (mode == "loose" or best["dev"] == arrived_on)


laptop = int(addresses(["10.20.6.194"])[0])
for name, table in (("before", SERVER), ("with 10.0.0.0/8 dev eth1", SERVER + "10.0.0.0/8 via 10.30.0.1 dev eth1")):
    for mode in ("strict", "loose"):
        verdict = "let in" if let_in(table, laptop, "eth1", mode) else "thrown away"
        print(f"{name:25} {mode:7} {verdict}, way back: {longest(parse(table), laptop)['dev']}")
