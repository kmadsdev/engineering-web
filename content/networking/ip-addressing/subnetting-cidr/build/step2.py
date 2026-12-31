# Step 2: everything that follows from the number behind the slash.
# Run: python3 step2.py 10.20.6.192/26
import sys
from step1 import FULL, mask, number, prefix, text


def show(net):
    return f"{text(net[0])}/{net[1]}"


def size(length):
    return 1 << (32 - length)


def last(net):
    return net[0] + size(net[1]) - 1


def usable(length):
    """Without network and broadcast address. /31 and /32 have neither."""
    return size(length) - 2 if length < 31 else size(length)


def halves(net):
    base, length = net
    if length == 32:
        raise ValueError("one address can't be cut")
    return (base, length + 1), (base + size(length + 1), length + 1)


if __name__ == "__main__":
    net = prefix(sys.argv[1])
    print("prefix        ", show(net))
    print("range         ", text(net[0]), "to", text(last(net)))
    print("subnet mask   ", text(mask(net[1])), f"= 0x{mask(net[1]):08x}")
    print("wildcard mask ", text(mask(net[1]) ^ FULL))
    print("addresses     ", f"{size(net[1]):,}, usable {usable(net[1]):,}")
    if net[1] < 32:
        print("cut once      ", " and ".join(map(show, halves(net))))
