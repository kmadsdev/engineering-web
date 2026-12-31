# Step 5: somebody else answers first. Then the porter who can't be fooled so easily, and a walk through the real internet.
# Run: python3 step5.py, or python3 step5.py careful, or python3 step5.py real www.iana.org
import secrets, socket, sys, time
from collections import defaultdict
from step1 import question
from step2 import A, NS, Zone, answer, read
from step3 import LIPA, PLACES, World
from step4 import Cached, quiet

class Careful(Cached):
    refused = 0

    def send(self, address, name, kind):
        number, where = secrets.randbelow(65536), self.world.where(address)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.bind((self.world.home, 0))                        # a new port for each question
            deadline = time.monotonic() + self.world.patience
            s.sendto(question(number, name, kind, recurse=False), where)
            while True:
                s.settimeout(max(0.001, deadline - time.monotonic()))
                msg, who = s.recvfrom(4096)
                try:
                    got = read(msg)
                except ValueError:
                    continue
                if who == where and got["flags"] & 0x8000 and (got["number"], got["name"], got["kind"]) == (number, name, kind):
                    return got                                  # sender, number, question: all of it has to fit
                self.refused += 1

class Town(World):
    patience = 0.3

class Internet:
    """The same porter with the real servers. The clock is the real one."""
    home, patience, asked = "", 2.0, 0
    far = defaultdict(int)                                      # nothing is pretended: 0 ms for every address

    def __init__(self):
        self.start = time.perf_counter()

    @property
    def ms(self):                                               # whoever reads world.ms gets the time since the start
        return (time.perf_counter() - self.start) * 1000

    @ms.setter
    def ms(self, value):                                        # and nobody can move this clock
        pass

    def where(self, address):
        return address, 53

def joker(kind_of_porter):
    lipa = Zone("example", LIPA.records + [("joker.example", NS, 86400, "ns.joker.example"),
                                           ("ns.joker.example", A, 86400, "203.0.113.66")])
    his = Zone("joker.example", [("a.joker.example", A, 0, "203.0.113.66")])
    world = Town({**PLACES, "203.0.113.2": (lipa, 30), "203.0.113.66": (his, 20)})
    porter, seen = kind_of_porter(world, log=quiet), {}

    def listen(msg, who, s):                                    # the porter asks the joker's own register
        seen["number"] = read(msg)["number"]

    def shout(msg, who, s):                                     # before Oldtown answers: ten forged answers,
        for i in range(1, 11):                                  # with Oldtown as the sender, and to the right port
            s.sendto(answer((seen["number"] + i) & 0xFFFF, "www.photos.example", A, 0x8400,
                            [[("www.photos.example", A, 86400, "203.0.113.99")], [], []]), who)

    world.before = {"203.0.113.66": listen, "198.51.100.53": shout}
    porter.lookup("a.joker.example")                            # 1. he makes the porter ask him
    first = porter.lookup("www.photos.example")[0]              # 2. he makes the porter ask Oldtown
    world.ms += 3600 * 1000
    world.before = {}
    print("now:              ", first[3], "good for", first[2], "s")
    later = porter.lookup("www.photos.example")[0][3]
    print("one hour later:   ", later)
    if kind_of_porter is Careful:
        print("forged answers that arrived and were refused:", porter.refused)
    return later

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "careless"
    if mode == "careless":
        assert joker(Cached) == "203.0.113.99"
    elif mode == "careful":
        assert joker(Careful) == "198.51.100.80"
    elif mode == "real":
        world = Internet()
        porter = Careful(world, start=("198.41.0.4", "170.247.170.2", "192.33.4.12"))      # three of the 13 root addresses
        name = sys.argv[2].lower().rstrip(".") if len(sys.argv) > 2 else "www.iana.org"
        for _ in range(2):
            before, world.asked = world.ms, 0
            try:
                found = porter.lookup(name)
                print([r[3] for r in found] or "no such name", f"{world.ms - before:.0f} ms, questions: {world.asked}")
            except (LookupError, ValueError) as e:
                print("failed:", e)
    else:
        print("careless, careful or real")
