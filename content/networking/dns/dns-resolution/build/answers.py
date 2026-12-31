# The answers to the exercises. Run: python3 answers.py 1 (to 5)
import sys
from step2 import A, CNAME, read
from step3 import World
from step4 import Cached, quiet

def one():
    raw = bytes.fromhex("07 d2 84 00 00 01 00 01 00 00 00 00 03 61 70 69 06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00"
                        "00 01 00 01 c0 0c 00 01 00 01 00 00 00 3c 00 04 c6 33 64 51")
    got = read(raw)
    print("number", got["number"], "| name", got["name"], "| seconds", got["answer"][0][2], "| address", got["answer"][0][3])
    assert got["number"] == 2002 and got["answer"][0][2:] == (60, "198.51.100.81")

def two():
    world, total = World(), []
    porter = Cached(world, log=quiet)
    for name in ("api", "www", "mirko", "shop", "mirko"):
        world.asked = 0
        porter.lookup(name + ".photos.example")
        total.append(world.asked)
    print("questions:", total, "together", sum(total))
    assert total == [3, 1, 1, 1, 0]

def three():
    for seconds in (300, 60, 20):
        served = seconds / 60                    # one guest per minute: so many come while the note is good
        print(f"good for {seconds:3} s: {served / (1 + served):.1%} from the notebook")

class Patient(Cached):
    """An old note is better than none, if nobody answers. Three days, then it goes too."""
    def lookup(self, name, kind=A):
        key = (name.lower().rstrip("."), kind)
        try:
            return super().lookup(name, kind)
        except LookupError:
            found, at = [], key[0]
            for _ in range(8):                                        # an old note may be a second name
                for k in (kind, CNAME):
                    end, records = self.book.get((at, k), (0, None))
                    if records and self.now() < end + 3 * 86400:
                        break
                else:
                    raise
                found += [r[:2] + (30,) + r[3:] for r in records]     # good for 30 s, then ask again
                if k == kind:
                    return found
                at = records[0][3]
            raise

def four():
    for porter_kind in (Cached, Patient):
        world = World()
        porter = porter_kind(world, log=quiet)
        porter.lookup("shop.photos.example")                          # a second name for www
        world.dead.add("198.51.100.53")
        for hours in (1, 71, 74):
            world.ms = hours * 3600 * 1000
            try:
                print(f"{porter_kind.__name__:8} after {hours:2} h:", porter.lookup("shop.photos.example")[-1][3])
            except LookupError as e:
                print(f"{porter_kind.__name__:8} after {hours:2} h:", e)

def names(name, search, ndots):
    if name.endswith("."):
        return [name]
    longer = [f"{name}.{s}." for s in search]
    return [name + "."] + longer if name.count(".") >= ndots else longer + [name + "."]

def five():
    search = ["shop.svc.cluster.local", "svc.cluster.local", "cluster.local"]
    for name, ndots in (("www.photos.example", 5), ("www.photos.example", 2), ("www.photos.example.", 5), ("rates.shop", 2), ("rates.shop.svc", 2)):
        tried = names(name, search, ndots)
        real = "rates.shop.svc.cluster.local." if name.startswith("rates") else "www.photos.example."
        print(f"ndots:{ndots}  {name:20} {2 * (tried.index(real) + 1)} questions")

if __name__ == "__main__":
    [one, two, three, four, five][int(sys.argv[1]) - 1]()
