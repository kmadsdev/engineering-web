# Exercise 1: the sign at the entrance, counted from the board and never kept beside it.
from step1 import SIZES, Garage


def sign(garage, size, permit=False):
    return sum(garage.spots[n][1] >= size and (permit or not garage.spots[n][2]) for n in garage.free)


garage = Garage()
for size, name in enumerate(SIZES):
    print(f"{name:11}{sign(garage, size):4}   with a permit{sign(garage, size, True):4}")
garage.park(1)
print("one car later:", [sign(garage, size) for size in range(3)])
