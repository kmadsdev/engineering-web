"""Four garages, 100,000 random events each, and a witness of its own that checks both promises after every event.
A gate or a terminal is a small program with pauses. Dice decide who makes the next step.   Run: python3 promises.py"""
import random
from collections import deque

FREE = [(1 << 64) - 1] * 7 + [(1 << 52) - 1]               # 500 spots in eight words of 64 bits, 1 = free
LEVEL_OF_WORD = (0, 0, 0, 1, 1, 1, 2, 2)                   # three levels, each with whole words of its own


class Garage:
    def __init__(self, design):
        self.words, self.design, self.held = list(FREE), design, set()      # held: the locks that somebody has
        self.paid, self.seen = {}, set()

    def lock(self, name):
        while name in self.held:
            yield                                          # somebody else's turn
        self.held.add(name)

    def claim(self):
        """Look for the first free spot and take it. Each yield is a moment in which others move on."""
        if self.design == "one lock": yield from self.lock("garage")
        for w in range(8):
            if self.design == "lock per level": yield from self.lock(LEVEL_OF_WORD[w])
            while self.words[w]:
                old = self.words[w]
                spot = w * 64 + (old & -old).bit_length() - 1
                yield
                if self.design == "bits" and self.words[w] != old:
                    continue                               # compare-and-swap: somebody was faster, look again
                self.words[w] &= ~(1 << spot % 64)
                self.unlock(LEVEL_OF_WORD[w])
                return spot
            if self.design == "lock per level": self.unlock(LEVEL_OF_WORD[w])
        self.unlock(None)
        return None

    def unlock(self, level):
        self.held.discard("garage" if self.design == "one lock" else level)

    def release(self, spot):
        name = "garage" if self.design == "one lock" else LEVEL_OF_WORD[spot // 64]
        if "lock" in self.design: yield from self.lock(name)
        old = self.words[spot // 64]
        yield
        if self.design == "bits": old = self.words[spot // 64]              # an atomic or: reads and writes in one go
        self.words[spot // 64] = old | 1 << spot % 64
        self.held.discard(name)

    def pay(self, payment, ticket, cents):
        name = "garage" if self.design == "one lock" else LEVEL_OF_WORD[ticket[1] // 64]
        if "lock" in self.design: yield from self.lock(name)
        known = payment in self.seen
        yield
        if self.design == "bits": known = payment in self.seen              # one step: "write it down, if it isn't there"
        if not known:
            self.seen.add(payment)
            self.paid[ticket] = self.paid.get(ticket, 0) + cents
        self.held.discard(name)


def run(design, events=100_000):
    dice, garage = random.Random(107), Garage(design)
    owner, due, mail = {}, {}, deque()                     # the witness: who has which spot, and what each ticket has paid
    broken, leaving, count = {}, set(), {"parked": 0, "payments": 0, "messages": 0}

    def machine():                                         # it does what comes up: parks, pays, lets out
        while True:
            yield
            if mail:                                       # a message of a terminal, each one sent twice
                payment, ticket = mail.popleft()
                yield from garage.pay(payment, ticket, 800)
                count["messages"] += 1
                due[ticket] -= 1
                if garage.paid[ticket] != 800: broken.setdefault("payment", now)
            elif dice.random() < 0.55:
                spot = yield from garage.claim()
                if spot is not None:
                    count["parked"] += 1
                    ticket = count["parked"], spot
                    if spot in owner: broken.setdefault("spot", now)        # two papers for one spot
                    owner[spot] = ticket
                    count["payments"] += 1
                    due[ticket] = 2                        # two messages on their way
                    mail.extend([(f"p{ticket[0]}", ticket)] * 2)
            else:
                done = [t for t, left in due.items() if left == 0]
                if done:
                    ticket = dice.choice(done)
                    del due[ticket]
                    if owner.get(ticket[1]) == ticket: del owner[ticket[1]]
                    leaving.add(ticket[1])
                    yield from garage.release(ticket[1])
                    leaving.discard(ticket[1])

    machines = [machine() for _ in range(8)]
    for now in range(1, events + 1):
        next(dice.choice(machines))
        free = sum(bin(w).count("1") for w in garage.words)
        if free + len(owner) + len(leaving) != 500: broken.setdefault("spot", now)
    return count, broken


if __name__ == "__main__":
    print(f"{'design':16}{'events':>9}{'cars in':>9}{'messages':>10}   a spot twice    a payment twice")
    for design in ("look, then take", "one lock", "lock per level", "bits"):
        count, broken = run(design)
        first = [f"at event {broken[p]:,}" if p in broken else "never" for p in ("spot", "payment")]
        print(f"{design:16}{100_000:9,}{count['parked']:9,}{count['messages']:10,}   {first[0]:16}{first[1]}")
        assert bool(broken) == (design == "look, then take")
