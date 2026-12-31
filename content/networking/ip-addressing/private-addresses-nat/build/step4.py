# Step 4: two computers behind two NATs. Rosa introduces them.
# Run: python3 step4.py, or python3 step4.py strict
import sys
from step1 import CAMP, ILIAS, ROSA, Packet, show
from step2 import Nat

MALIN = ("10.20.0.4", 51000)                                     # also tent 4, in another campsite
PINES = "192.0.2.77"


def introduce(lake, pines):
    """Both write to Rosa. She sees where the cards come from, and tells the other one."""
    return (lake.out(Packet(ILIAS, ROSA, "it's Ilias")).source,
            pines.out(Packet(MALIN, ROSA, "it's Malin")).source)


def punch(lake, pines, rounds=2):
    ilias_at, malin_at = introduce(lake, pines)
    print("Rosa sees Ilias at", "%s:%s" % ilias_at, "and Malin at", "%s:%s" % malin_at)
    arrived = 0
    for n in range(1, rounds + 1):
        for name, near, far, inside, to in (("Ilias", lake, pines, ILIAS, malin_at), ("Malin", pines, lake, MALIN, ilias_at)):
            sent = near.out(Packet(inside, to, f"{name}, card {n}"))
            got = far.back(sent)
            show(f"{name}, card {n}", got)
            arrived += got is not None
    return arrived


if __name__ == "__main__":
    strict = "strict" in sys.argv                               # a new port for every partner
    lake = Nat(CAMP, range(40017, 40041), per_partner=strict)
    pines = Nat(PINES, range(40005, 40041), per_partner=strict)
    print(punch(lake, pines), "of 4 cards arrive")
