"""How many people are within k calls? Exactly, and estimated from cards that never say who.  python3 cards.py"""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step3 import make_town, search

CARDS, PLACES, rng = 64, 32, random.Random(1)            # 64 cards of 32 places for each person
town = make_town(20_000, 16)


def first_card(card):
    number = rng.getrandbits(PLACES - 1) | 1 << PLACES - 1
    zeros = (number & -number).bit_length() - 1          # how many zeros at the end of my random number
    return 1 << card * PLACES + zeros                    # one tick, in one place of this card


def estimate(ticks):
    full = 0
    for card in range(CARDS):
        places = ticks >> card * PLACES
        while places & 1:                                # ticked places from the first one on
            full, places = full + 1, places >> 1
    return 2 ** (full / CARDS) / 0.77351                 # the constant of Flajolet and Martin


cards = [sum(first_card(c) for c in range(CARDS)) for _ in town]
exact, total = [people for people, _ in search(town, 0)[1]], 0
print("calls  people within reach of person 0  estimate from the cards")
for ring, people in enumerate(exact):
    total += people
    print(f"{ring:5} {total:34,} {estimate(cards[0]):24,.0f}")
    following = []
    for person, friends in enumerate(town):              # one pass over all lists, for all starts together
        ticks = cards[person]
        for friend in friends:
            ticks |= cards[friend]
        following.append(ticks)
    cards = following
