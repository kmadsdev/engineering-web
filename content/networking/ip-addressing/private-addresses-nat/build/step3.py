# Step 3: a port forward, and the same door used from inside.
# Run: python3 step3.py, or python3 step3.py half
import sys
from step1 import CAMP, ILIAS, Packet, show
from step2 import Nat

PRINTER, DOOR = ("10.20.0.20", 443), 8443
STRANGER = ("192.0.2.66", 50123)


class Router(Nat):
    def __init__(self, outside, forwards, **more):
        super().__init__(outside, **more)
        self.forwards = forwards                                # {outside port: (address, port) inside}
        self.doors = {inside: port for port, inside in forwards.items()}

    def out(self, packet, now=0):
        if packet.target[0] == self.outside:                    # it leaves and comes straight back
            return self.back(self.translate(packet, now), now)
        return self.translate(packet, now)

    def translate(self, packet, now):
        if packet.source in self.doors:                         # the printer answers through its door
            return packet._replace(source=(self.outside, self.doors[packet.source]))
        return super().out(packet, now)

    def back(self, packet, now=0):
        if packet and packet.target[1] in self.forwards:        # this line is never struck, for anybody
            return packet._replace(target=self.forwards[packet.target[1]])
        return packet and super().back(packet, now)


if __name__ == "__main__":
    nat = Router(CAMP, {DOOR: PRINTER})
    who = ILIAS if "half" in sys.argv else STRANGER
    ask = Packet(who, (CAMP, DOOR), "print this")
    if "half" in sys.argv:                                      # only the target is translated
        got = nat.back(ask)
        show("at the printer", got)
        show("back at Ilias", Packet(got.target, got.source, "done"))
        print("Ilias asked", f"{CAMP}:{DOOR}", "and hears from somebody else: refused")
    else:
        got = nat.back(ask)
        show("from outside", got)
        show("  answer", nat.out(Packet(got.target, got.source, "done")))
        got = nat.out(ask._replace(source=ILIAS))
        show("from inside", got)
        show("  answer", nat.out(Packet(got.target, got.source, "done")))
