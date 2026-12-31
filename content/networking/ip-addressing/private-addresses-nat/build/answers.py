# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import random
import sys
from step1 import CAMP, ILIAS, ROSA, Packet
from step2 import Nat
from step3 import DOOR, PRINTER, STRANGER, Router
from step4 import MALIN, PINES


def one():
    ports, hold = 64, 30                                        # the real NAT has 1,008 times as many ports
    nat, passed = Nat(CAMP, range(ports), hold), 0
    for i in range(20 * 300):                                   # 20 questions a second for 5 minutes
        passed += nat.out(Packet(("10.20.0.4", 1024 + i), ROSA, "?"), i / 20) is not None
    print(f"64,512 / 30 s = {64512 / 30:,.0f} questions a second")
    print(f"small NAT: {passed} of 6,000 in 300 s = {passed / 300:.2f} a second, 64 / 30 = {64 / 30:.2f}")


def two():
    for first, gap in (300, 75), (240, 30):
        nat = Nat(CAMP)
        nat.out(Packet(ILIAS, ROSA, "hello"), 0)
        probes = [first + gap * n for n in range(9)]            # the first one is lost before it reaches the NAT
        alive = nat.back(Packet(ROSA, (CAMP, 40001), "?"), probes[1]) is not None
        print(f"first probe after {first} s, next after {gap}: the second comes at {probes[1]} s, line", "alive" if alive else "gone")


def three():
    home = Router("100.64.0.23", {DOOR: PRINTER})               # the router in the hall, with a forward
    street = Nat(CAMP)                                          # the provider's NAT, without one
    at_street = Packet(STRANGER, (CAMP, DOOR), "print this")
    print("through the provider's NAT:", street.back(at_street))
    print("with a forward there too:", home.back(at_street._replace(target=("100.64.0.23", DOOR))).target)


class Fair(Nat):
    def __init__(self, *args, most=5, **more):
        super().__init__(*args, **more)
        self.most = most

    def out(self, packet, now=0):
        self.tidy(now)
        key = (packet.source, packet.target) if self.per_partner else packet.source
        mine = sum(line.inside[0] == packet.source[0] for line in self.lines.values())
        if key not in self.lines and mine >= self.most:
            return None
        return super().out(packet, now)


def four():
    for kind in Nat, Fair:
        nat = kind(CAMP)
        greedy = sum(nat.out(Packet(("10.20.0.4", p), ROSA, "")) is not None for p in range(1024, 1124))
        others = sum(nat.out(Packet((f"10.20.0.{n}", 51000), ROSA, "")) is not None for n in range(5, 25))
        print(f"{kind.__name__:5} tent 4 gets {greedy} of 100 lines, 20 other tents get {others}")


def five():
    rng = random.Random(14)
    pool = list(range(1024, 65536))
    rng.shuffle(pool)
    lake, pines = Nat(CAMP, pool, per_partner=True), Nat(PINES, [40005])
    malin_at = pines.out(Packet(MALIN, ROSA, "")).source
    lake.out(Packet(ILIAS, ROSA, ""))
    for n in range(256):                                        # 256 ports, all toward Malin
        lake.out(Packet((ILIAS[0], 52000 + n), malin_at, ""))
    for guess, port in enumerate(rng.sample(range(1024, 65536), 64512), 1):
        if lake.back(pines.out(Packet(MALIN, (CAMP, port), "knock"))):
            print(f"guess {guess} arrives, after {guess / 100:.1f} s at 100 a second")
            break


if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four, "5": five}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
