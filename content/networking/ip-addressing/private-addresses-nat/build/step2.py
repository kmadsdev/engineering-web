# Step 2: a line ends after silence, the ports run out, and only partners get in.
# Run: python3 step2.py
from collections import deque
from step1 import CAMP, ILIAS, KIRSTEN, ROSA, Packet, show


class Line:
    def __init__(self, inside, port):
        self.inside, self.port, self.partners, self.last = inside, port, set(), 0


class Nat:
    def __init__(self, outside, ports=range(40001, 40041), idle=350, per_partner=False):
        self.outside, self.idle, self.per_partner = outside, idle, per_partner
        self.free, self.lines, self.by_port = deque(ports), {}, {}

    def tidy(self, now):
        for key, line in list(self.lines.items()):
            if now - line.last >= self.idle:                    # silent for too long: strike the line
                del self.lines[key], self.by_port[line.port]
                self.free.append(line.port)                     # and nobody is told

    def out(self, packet, now=0):
        self.tidy(now)
        key = (packet.source, packet.target) if self.per_partner else packet.source
        if key not in self.lines:
            if not self.free:
                return None                                     # no port left
            line = Line(packet.source, self.free.popleft())
            self.lines[key] = self.by_port[line.port] = line
        line = self.lines[key]
        line.last = now
        line.partners.add(packet.target)
        return packet._replace(source=(self.outside, line.port))

    def back(self, packet, now=0):
        self.tidy(now)
        line = self.by_port.get(packet.target[1])
        if line is None or packet.source not in line.partners:
            return None                                         # no line, or nobody we wrote to
        line.last = now
        return packet._replace(target=line.inside)


if __name__ == "__main__":
    nat = Nat(CAMP, ports=[40017])                              # one single port
    nat.out(Packet(ILIAS, ROSA, "hello"), now=0)
    to_ilias = Packet(ROSA, (CAMP, 40017), "for Ilias")
    show("0.2 s, Rosa", nat.back(to_ilias, now=0.2))
    show("1 s, a stranger", nat.back(Packet(("192.0.2.66", 80), (CAMP, 40017), "let me in"), now=1))
    show("2 s, Kirsten", nat.out(Packet(KIRSTEN, ROSA, "hello"), now=2))
    show("350.1 s, Rosa", nat.back(to_ilias, now=350.1))
    show("700.1 s, Rosa", nat.back(to_ilias, now=700.1))
    nat.out(Packet(KIRSTEN, ROSA, "hello"), now=701)
    show("701.2 s, Rosa", nat.back(to_ilias, now=701.2))

    nat = Nat(CAMP)                                             # 40 ports
    tents = [Packet((f"10.20.0.{n}", 51000), ROSA, "hello") for n in range(1, 81)]
    print("80 tents write,", sum(nat.out(card) is not None for card in tents), "cards leave")
