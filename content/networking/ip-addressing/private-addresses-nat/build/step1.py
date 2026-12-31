# Step 1: the book. Two laptops use the same port and leave with different ones.
# Run: python3 step1.py
from collections import namedtuple

Packet = namedtuple("Packet", "source target text")             # source and target are (address, port)
ILIAS, KIRSTEN = ("10.20.0.4", 51000), ("10.20.0.9", 51000)
ROSA = ("198.51.100.80", 80)
CAMP = "203.0.113.7"


class Nat:
    def __init__(self, outside, first=40017):
        self.outside, self.next = outside, first
        self.port_of, self.inside_of = {}, {}

    def out(self, packet):
        if packet.source not in self.port_of:                   # a new line in the book
            self.port_of[packet.source] = self.next
            self.inside_of[self.next] = packet.source
            self.next += 1
        return packet._replace(source=(self.outside, self.port_of[packet.source]))

    def back(self, packet):
        inside = self.inside_of.get(packet.target[1])
        return packet._replace(target=inside) if inside else None


def show(label, packet):
    if packet is None:
        return print(f"{label:20} thrown away")
    ends = [f"{address}:{port}" for address, port in packet[:2]]
    print(f"{label:20} {ends[0]:>19} -> {ends[1]:19} {packet.text}")


if __name__ == "__main__":
    nat = Nat(CAMP)
    for who, name in (ILIAS, "Ilias"), (KIRSTEN, "Kirsten"):
        card = Packet(who, ROSA, f"hello from {who[0]}")
        show(name + " sends", card)
        sent = nat.out(card)
        show("  behind the NAT", sent)
        answer = Packet(sent.target, sent.source, "hello " + name)
        show("  Rosa answers", answer)
        show("  behind the NAT", nat.back(answer))
    show("to a free port", nat.back(Packet(ROSA, (CAMP, 40019), "anybody there?")))
