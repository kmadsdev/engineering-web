# Step 1: a board with 500 tags, park and leave, and a check of the first promise after every move.
import random

SIZES = ("motorcycle", "compact", "large")                # a vehicle fits into its own size and every later one
LEVELS = ((20, 110, 40), (20, 120, 30), (20, 110, 30))    # spots of each size on levels 1, 2 and 3


def all_spots():
    """(name, size, needs a permit), the nearest to the elevator first."""
    spots = []
    for level, counts in enumerate(LEVELS, 1):
        number = 0
        for size, count in enumerate(counts):
            for k in range(count):
                number += 1
                spots.append((f"L{level}-{number}", size, level == 1 and k < (0, 7, 2)[size]))
    return spots


class Garage:
    def __init__(self):
        self.spots = all_spots()
        self.free = set(range(len(self.spots)))           # the tags on the board
        self.inside = {}                                  # ticket -> spot
        self.last = 0                                     # number of the newest ticket

    def find(self, size, permit=False):
        """The best free spot: with a permit the reserved ones first, then the smallest that fits, then the nearest."""
        spots = self.spots
        fits = [(not spots[n][2], spots[n][1], n) for n in self.free if spots[n][1] >= size and (permit or not spots[n][2])]
        return min(fits)[2] if fits else None

    def park(self, size, permit=False):
        spot = self.find(size, permit)
        if spot is None:
            return None                                   # full for this vehicle
        self.free.remove(spot)
        self.last += 1
        self.inside[self.last] = spot
        return self.last

    def leave(self, ticket):
        self.free.add(self.inside.pop(ticket))

    def check(self):
        taken = list(self.inside.values())
        assert len(taken) == len(set(taken)), "a spot belongs to two tickets"
        assert not self.free & set(taken) and len(self.free) + len(taken) == 500, "a tag is lost"


if __name__ == "__main__":
    dice, garage, full = random.Random(1), Garage(), 0
    for move in range(10_000):
        if garage.inside and dice.random() < 0.47:
            garage.leave(dice.choice(list(garage.inside)))
        elif garage.park(dice.randrange(3), dice.random() < 0.05) is None:
            full += 1
        garage.check()
    print(f"10,000 moves, checked after each: {len(garage.inside)} inside, {len(garage.free)} free, {full} sent away")
