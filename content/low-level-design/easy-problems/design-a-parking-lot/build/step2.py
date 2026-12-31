# Step 2: several gates at once. First with a gap between look and take, then with a lock around both.
import sys
import threading

from step1 import Garage


class Gap(Garage):
    def __init__(self, gates):
        super().__init__()
        self.printing = threading.Barrier(gates)          # every gate has looked, and its printer is running

    def park(self, size, permit=False):
        spot = self.find(size, permit)
        self.printing.wait(timeout=5)                     # in this time the other gates look at the same board
        self.free.discard(spot)
        self.last += 1
        return spot


class Locked(Garage):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def park(self, size, permit=False):
        with self.lock:                                   # look and take, and nobody else in between
            return super().park(size, permit)

    def leave(self, ticket):
        with self.lock:
            super().leave(ticket)


def last_compact(garage):
    """The board at 19:02: L2-117 is the last free compact spot, and all large ones are free."""
    keep = {n for n, (name, size, permit) in enumerate(garage.spots) if name == "L2-117" or size == 2}
    garage.free &= keep


def at_once(work, count):
    threads = [threading.Thread(target=work, args=(n,)) for n in range(count)]
    for t in threads: t.start()
    for t in threads: t.join()


if __name__ == "__main__":
    if sys.argv[1:] == ["gap"]:
        garage, papers = Gap(2), [None, None]
        last_compact(garage)
        def press(gate): papers[gate] = garage.spots[garage.park(1)][0]
        at_once(press, 2)
        print("without a lock: Thabo", papers[0], " Bilal", papers[1])
    else:
        garage, papers = Locked(), [None, None]
        last_compact(garage)
        def press(gate): papers[gate] = garage.spots[garage.inside[garage.park(1)]][0]
        at_once(press, 2)
        print("with a lock:    one gets", *sorted(papers, reverse=True)[:1], " the other", *sorted(papers)[:1])

        garage, owner, twice = Locked(), {}, []
        def gate(n):                                      # each gate sends 1,000 cars and keeps up to 50 inside
            mine = []
            for car in range(1000):
                ticket = garage.park(1)
                spot = garage.inside[ticket]
                if owner.setdefault(spot, ticket) != ticket: twice.append(spot)
                mine.append((ticket, spot))
                if len(mine) > 50:
                    old, spot = mine.pop(0)
                    del owner[spot]
                    garage.leave(old)
        at_once(gate, 8)
        garage.check()
        print(f"8 gates, 8,000 cars: {len(twice)} spots given twice, {len(garage.inside)} inside, {len(garage.free)} free")
