# How often does a novel of 300 cards arrive without a mistake? Run: python3 chain.py, or python3 chain.py csv
# Set: each link damages 1 card in 10,000, each station's memory 1 card in 100,000.
import random
import sys

CARDS, LINK, STATION = 300, 1e-4, 1e-5


def chances(stations):
    links = stations + 1
    nobody = (1 - LINK) ** (CARDS * links) * (1 - STATION) ** (CARDS * stations)
    on_links = (1 - STATION) ** (CARDS * stations)          # a link repeats what it damaged, but can't see a station
    return nobody, on_links


def repeats(stations, link_checks):
    """Cards per novel that the ends have to send again (expected, first copy only)."""
    bad = 1 - (1 - STATION) ** stations * (1 if link_checks else (1 - LINK) ** (stations + 1))
    return CARDS * bad


if "csv" in sys.argv:
    for n in range(0, 101, 2):
        print(n, *(f"{100 * c:.3f}" for c in chances(n)))
    sys.exit()
print("stations   no checks   links check and repeat   the ends check and repeat")
for n in (1, 14, 50, 100):
    nobody, on_links = chances(n)
    print(f"{n:8}{nobody:11.1%}{on_links:25.1%}{'all':>28}")
dice, novels = random.Random(4), 20000                       # the same by throwing dice, 14 stations, checks on links
wrong = sum(any(dice.random() < STATION for _ in range(14 * CARDS)) for _ in range(novels // 10))
print(f"\nby dice, 14 stations, links check and repeat: {1 - wrong / (novels // 10):.1%} of {novels // 10} novels right")
assert abs((1 - wrong / (novels // 10)) - chances(14)[1]) < .02
alone, helped = repeats(14, False), repeats(14, True)
print(f"cards that the ends repeat per novel: {alone:.2f} if links only drop, {helped:.3f} if links repeat")
print(f"so a repeat is needed in one novel of {1 / (1 - chances(14)[0]):.1f} or one of {1 / (1 - chances(14)[1]):.0f}")
