# Exercise 1: frozen outside, soft inside.
from dataclasses import dataclass

@dataclass(frozen=True)
class Cake:
    name: str
    tins: list

@dataclass(frozen=True)
class SafeCake:
    name: str
    tins: tuple

    def __post_init__(self):            # self.tins = ... is refused here too, so this is the usual way
        object.__setattr__(self, "tins", tuple(self.tins))

tins = ["round", "square"]
cake, safe = Cake("birthday", tins), SafeCake("birthday", tins)
tins.append("star")
print("frozen with a list: ", cake.tins)
print("frozen with a tuple:", safe.tins)
for one in (cake, safe):
    try:
        print("usable as a key:", hash(one) is not None)
    except TypeError as error:
        print("usable as a key: no,", error)
