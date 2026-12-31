# Exercise 2: ten bus bays behind the garage. A new row is enough for the bus, and too much for the cars.
from step1 import Garage


class WithBuses(Garage):
    def __init__(self, limit):
        super().__init__()
        self.limit = limit                                # the largest spot that a vehicle of each size may take
        self.spots += [(f"B-{n}", 3, False) for n in range(1, 11)]
        self.free = set(range(len(self.spots)))

    def find(self, size, permit=False):
        spots = self.spots
        fits = [(not spots[n][2], spots[n][1], n) for n in self.free
                if size <= spots[n][1] <= self.limit[size] and (permit or not spots[n][2])]
        return min(fits)[2] if fits else None


for rule, limit in (("every larger spot", (3, 3, 3, 3)), ("no car on a bus bay", (2, 2, 2, 3))):
    garage, cars = WithBuses(limit), 0
    while garage.park(1): cars += 1
    print(f"{rule:20}: {cars} cars get in, then a bus {'gets a bay' if garage.park(3) else 'is sent away'}")
