# Step 1: numbers and cards. Twenty numbered segments, a line that loses one, and nobody who repairs it.
# Run: python3 step1.py 7        (loses number 7. "0" loses nothing, "7,9" loses two, "7+45" is 45 ms late)
import heapq
import sys

TOTAL, GAP, ONE_WAY = 20, 20, 100        # segments, ms from one to the next, ms to the other side


class World:
    """A clock, and a list of things that will happen. No real waiting."""
    def __init__(self):
        self.now, self.todo, self.count = 0, [], 0

    def at(self, when, do, *args, last=False):       # last=True: after everything else of that moment
        self.count += 1
        heapq.heappush(self.todo, (when, last, self.count, do, args))

    def carry(self, extra, do, *args):               # the post: every message needs 100 ms
        self.at(self.now + ONE_WAY + extra, do, *args)

    def run(self):
        while self.todo:
            self.now, _, _, do, args = heapq.heappop(self.todo)
            do(*args)

    def say(self, text):
        print(f"day {self.now / 20:4.1f} {self.now:5.0f} ms  {text}")


def ranges(numbers, newest):
    """{8, 9, 11} becomes [[11, 11], [8, 9]]: the range with the newest number first, at most three."""
    out = []
    for n in sorted(numbers):
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return sorted(out, key=lambda r: not r[0] <= newest <= r[1])[:3]


class Receiver:                                      # Linnea
    def __init__(self, world):
        self.world, self.sender = world, None
        self.upto, self.waiting, self.twice, self.built = 0, set(), 0, {}

    def arrive(self, n):
        if n <= self.upto or n in self.waiting:
            self.twice += 1
        else:
            self.waiting.add(n)                      # the hallway
        while self.upto + 1 in self.waiting:         # the hole is closed: carry on building
            self.upto += 1
            self.waiting.remove(self.upto)
            self.built[self.upto] = self.world.now
        self.world.carry(0, self.sender.card, self.upto, ranges(self.waiting, n))


class Sender:                                        # Alfonso
    def __init__(self, world, receiver, trouble):
        self.world, self.receiver, self.trouble = world, receiver, list(trouble)
        self.upto, self.sent = 0, {}                 # sent[7] = [140, 400]: when each copy left
        receiver.sender = self
        self.begin()

    def begin(self):
        for n in range(1, TOTAL + 1):
            self.world.at(n * GAP, self.send, n)

    def send(self, n, why=""):
        self.sent.setdefault(n, []).append(self.world.now)
        hit = next((t for t in self.trouble if t[0] == n), None)
        if hit:
            self.trouble.remove(hit)                 # each trouble hits one copy
        if why:
            self.world.say(f"number {n} again: {why}")
        if hit and hit[1] is None:
            self.world.say(f"number {n} is lost" + (" again" if why else ""))
        else:
            self.world.carry(hit[1] if hit else 0, self.receiver.arrive, n)

    def card(self, upto, also):
        self.upto = max(self.upto, upto)
        if also:
            text = " and ".join(str(a) if a == b else f"{a} to {b}" for a, b in also)
            self.world.say(f"card: everything up to {upto}, also {text}")


def read(text):
    """'7,9+45' becomes [(7, None), (9, 45)]: 7 is lost, 9 comes 45 ms late."""
    out = []
    for part in text.split(","):
        n, plus, late = part.partition("+")
        if not (n.isascii() and n.isdigit() and int(n) <= TOTAL) or plus and not (late.isascii() and late.isdigit()):
            sys.exit(f"I don't understand {part!r}. Try 7, or 7,9, or 7+45. Numbers go from 1 to {TOTAL}, 0 is none.")
        if int(n):
            out.append((int(n), int(late) if plus else None))
    return out


def play(kind, trouble, world=None, **options):
    world = world or World()
    receiver = Receiver(world)
    sender = kind(world, receiver, trouble, **options)
    world.run()
    copies = sum(len(times) for times in sender.sent.values())
    end = f"complete after {receiver.built[TOTAL]:.0f} ms" if receiver.upto == TOTAL else f"stuck at {receiver.upto}"
    print(f"Linnea: {end}. {copies} sent, {receiver.twice} arrived twice")
    return sender, receiver, copies


if __name__ == "__main__":
    play(Sender, read(sys.argv[1] if len(sys.argv) > 1 else "7"))
