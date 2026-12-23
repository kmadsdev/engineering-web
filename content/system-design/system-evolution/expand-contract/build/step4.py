# Step 4: take each step back, and break the order.   python3 step4.py back | break
import sys
from step3 import Shop, STEPS, SERVERS

def play(*actions):
    shop = Shop()
    for action in actions:
        if action is four: shop.gate = shop.differ()            # the count that should be 0 before step 4
        action(shop)
    return shop

one, two, three, four, five, six = [step for _, step in STEPS]
to = lambda version, until=SERVERS: lambda shop: shop.deploy(version, until)
only_empty = lambda shop: shop.backfill("first_name IS NULL")

def back():
    ways = [("from B to A, after step 2", (one, two, to("A"))), ("from C to B, after step 4", (one, two, three, four, to("B"))),
            ("from D to C, after step 5", (one, two, three, four, five, to("C"))),
            ("from D to B, two at once", (one, two, three, four, five, to("B"))),
            ("from D to C, after step 6", (one, two, three, four, five, six, to("C")))]
    for name, way in ways:
        shop = play(*way)
        print(f"{name:28}{shop.failed:5} failed{shop.wrong:6} wrong")

def broken():
    ways = [("nothing broken", (one, two, three, four, five, six)),
            ("no filling at all", (one, two, four)),
            ("filled while A still writes", (one, to("B", 12), three, two, four)),
            ("filled only empty rows", (one, two, only_empty, four)),
            ("C left out: from B to D", (one, two, three, five)),
            ("filled once more after D", (one, two, three, four, five, three)),
            ("dropped before D", (one, two, three, four, six, five))]
    for name, way in ways:
        shop = play(*way)
        print(f"{name:28}{shop.failed:5} failed{shop.wrong:6} wrong   rows that differ before step 4: {getattr(shop, 'gate', '-')}")

assert round(100 * sum(k * (24 - k) for k in range(24)) / (24 * 23) / 24) == 17     # first change at a B, second at an A

if __name__ == "__main__":
    {"back": back, "break": broken}[sys.argv[1]]()
