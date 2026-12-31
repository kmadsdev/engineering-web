"""The cure: a key that can't change. Whoever wants another port makes another key."""
from dataclasses import FrozenInstanceError, dataclass

from step1 import Drawers, text_hash


@dataclass(frozen=True)                    # writes __eq__, and refuses every change
class Endpoint:
    host: str
    port: int

    def __hash__(self):                    # only so that the drawers stay those of step 1
        return 31 * text_hash(self.host) + self.port

    def __repr__(self):
        return f"{self.host}:{self.port}"


class Movable(Drawers):
    def take_out(self, key):
        drawer = self.drawer(key)
        for place, (card, value) in enumerate(drawer):
            if card == key:
                del drawer[place]
                return value
        raise KeyError(key)

    def move(self, old, new):              # look at both keys first, then touch the map
        if self.get(old) is None:
            raise KeyError(old)
        if old != new and self.get(new) is not None:
            raise ValueError(f"{new} is taken")
        self.put(new, self.take_out(old))


if __name__ == "__main__":
    pools = Movable()
    old = Endpoint("db1", 5432)
    pools.put(old, "first pool")
    pools.put(Endpoint("db2", 5432), "pool of db2")
    try:
        old.port = 5433
    except FrozenInstanceError as error:
        print("FrozenInstanceError:", error)

    pools.move(old, Endpoint("db1", 5433))
    pools.show()
    print("asked with db1:5433:", pools.get(Endpoint("db1", 5433)))
    print("asked with db1:5432:", pools.get(old))
    try:
        pools.move(Endpoint("db1", 5433), Endpoint("db2", 5432))
    except ValueError as error:
        print("ValueError:", error)
