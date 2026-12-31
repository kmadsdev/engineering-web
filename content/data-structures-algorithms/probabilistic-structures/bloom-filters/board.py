# The board of the record shop: three rules, ten records, 100 holes. Run: python3 board.py [large]
import itertools
import math
import sys

CRATE = ["Winter Moon", "Broken Parade", "Green Highway", "Salt Window", "Silver Morning",
         "Golden Radio", "Distant Bridge", "Summer Train", "Yellow Weather", "Sunday Orchard"]


def hole(title, factor, holes=100):
    number = 0
    for letter in title.upper():
        if "A" <= letter <= "Z":
            number = (number + ord(letter) - 64) * factor % holes
    return number


def three(title, holes=100):
    return [hole(title, factor, holes) for factor in (3, 13, 17)]


def crate():
    pins = {}
    for title in CRATE:
        print(f"{title:15}", *(f"{h:02}" for h in three(title)))
        for h in three(title):
            pins.setdefault(h, []).append(title)
    print(f"30 pins wanted, {len(pins)} of 100 holes have one\n")
    for title in ("Blue Harbor", "Night Ferry"):
        for h in three(title):
            print(f"{title:12} hole {h:02}: {' and '.join(pins.get(h, ['empty']))}")
    assert all(h in pins for title in CRATE for h in three(title))
    left = set(pins) - set(three("Blue Harbor"))
    print("\nwithout the pins of Blue Harbor, denied:",
          ", ".join(t for t in CRATE if not set(three(t)) <= left))


def large():
    first = "Amber Bitter Cold Dusty Early Fading Gentle Hidden Iron Jolly Kind Lonely Misty Narrow Open " \
            "Pale Quick Rusty Simple Tender Upper Vivid Warm Young Zigzag Autumn Brave Crooked Dancing Electric".split()
    second = "Acorn Beacon Candle Desert Engine Feather Glacier Hammock Ink Jacket Kettle Ladder Mirror Needle Ocean " \
             "Pocket Quarry Ribbon Shadow Tunnel Umbrella Valley Whistle Xylophone Yard Zebra Anchor Basket Carnival Dune".split()
    third = "", " Blues", " Waltz", " Song", " Nights", " Again"
    titles = [f"{a} {b}{c}" for c, a, b in itertools.product(third, first, second)]
    print("titles   holes with a pin   wrong maybe   by the formula")
    pins, done = set(), 0
    for goal in (1000, 2000, 3000, 4000):
        for title in titles[done:goal]:
            pins.update(three(title, 10000))
        done = goal
        strangers = titles[4000:]
        wrong = sum(set(three(t, 10000)) <= pins for t in strangers)
        print(f"{goal:6,} {len(pins):12,} of 10,000 {100 * wrong / len(strangers):9.1f} %"
              f" {100 * (1 - math.exp(-3 * goal / 10000)) ** 3:13.1f} %")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["large"]):
        sys.exit("usage: python3 board.py [large]")
    large() if sys.argv[1:] else crate()
