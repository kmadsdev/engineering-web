# The answers to the exercises, computed. Run: python3 answers.py 1 (to 4)
import sys
from step1 import Mail, novel, same
from step2 import Transport
from step4 import Egon, Envelopes


def one():
    for stations in (14, 28):
        right = (1 - 1e-5) ** (300 * stations)
        print(f"{stations} stations: {right:.1%} of the novels are right, one in {1 / (1 - right):.0f} is wrong")


def two():
    class Waits(Mail):
        """A station that lets a card pass only if it carries the next number."""
        next, waiting = 1, {}

        def carry(self, cards):
            out = []
            for card in super().carry(cards):
                number = int(card[2:5])
                if number < self.next:
                    out.append(card)                # a repeat of one that has passed
                else:
                    self.waiting[number] = card
                while self.next in self.waiting:
                    out.append(self.waiting.pop(self.next))
                    self.next += 1
            print(f"  the station has let {len(out)} cards pass and still holds {len(self.waiting)}")
            return out
    text = novel()
    result = Transport(Waits(), say=lambda line: print(line[:70])).send(text, rounds=3)
    print("the same novel:", result is not None and same(text, result))


def three():
    rate, hop = 1e9 / 8, 0.2 / 2 / 15 * 2           # bytes a second, there and back over one of 15 links
    print(f"one link there and back: {hop * 1000:.1f} ms, copies in each router: {rate * hop / 1e6:.2f} MB")
    print(f"at 100 Gbit/s: {100 * rate * hop / 1e6:.0f} MB")


def four():
    class Learner(Egon):
        """He lets pass what he saw in the first weeks."""
        seen = set()

        def looks_right(self, card):
            return card[:2] in self.seen
    text = novel()
    for name, first_weeks in (("always E1", [b"E1"]), ("E1 to E9 by chance", [b"E%d" % n for n in range(1, 10)])):
        egon = Learner()
        egon.seen = set(first_weeks)
        kind = type("New", (Envelopes,), {"outside": b"E3"})
        result = kind(egon, say=lambda line: None).send(text)
        print(f"first weeks: {name:19} then E3 gets through: {result is not None and same(text, result)}")


{"1": one, "2": two, "3": three, "4": four}.get("".join(sys.argv[1:]), lambda: print("choose 1, 2, 3 or 4"))()
