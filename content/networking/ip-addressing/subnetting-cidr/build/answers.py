# The answers. Run: python3 answers.py 1, or 2, 3, 4
import ipaddress
import sys
from step1 import contains, number, prefix
from step2 import last, show, size, usable
from step3 import around, merge
from step1 import text
from step4 import plan


def one():
    net = prefix("10.20.7.0/25")
    print(show(net), "ends at", text(last(net)), "and holds", usable(net[1]), "hosts")
    for a in ("10.20.7.126", "10.20.7.130"):
        print(a, "is ours" if contains(net, number(a)) else "goes to the gate")


def two():
    for net, hosts in plan(prefix("10.20.4.0/22"), [500, 200, 100, 50]):
        print(f"{hosts:3} hosts: {show(net):16} usable {usable(net[1])}")


def three():
    nets = [prefix(f"10.20.{i}.0/24") for i in range(8, 16) if i != 13]
    print("exact:", ", ".join(map(show, merge(nets))))
    print("one sign:", show(around(nets)), "also covers 10.20.13.0/24:", contains(around(nets), number("10.20.13.0")))


def four():
    def six(address, length):                        # the same AND, with 128 bits
        return int(ipaddress.IPv6Address(address)) >> (128 - length) << (128 - length)
    site = six("2001:db8:20::", 48)
    for a in ("2001:db8:20:6::200", "2001:db8:21::1"):
        print(a, "is ours" if six(a, 48) == site else "goes to the gate")
    print(f"a /48 holds {2 ** (64 - 48):,} networks of /64, each with {2 ** 64:,} addresses")


if __name__ == "__main__":
    [one, two, three, four][int(sys.argv[1]) - 1]()
