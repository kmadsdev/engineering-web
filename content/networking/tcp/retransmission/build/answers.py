# The answers to the exercises. Run: python3 answers.py 1     (or 2, 3, 4)
import sys
import step1
from step1 import Receiver, play, read
from step3 import Estimate, LearningSender, table
from step4 import CountingSender
from step5 import SackSender
from step6 import RackSender


class NaiveSender(LearningSender):                   # learns from repeated segments as well
    def news(self, upto):
        self.estimate.sample(self.world.now - self.sent[upto][-1])
        self.tries = 0


def one():
    e = table([20, 20])
    print(f"RFC 6298: {max(1000, e.rto):.0f} ms. Linux: {e.srtt + max(200, 4 * e.var):.0f} ms")


def two():
    """Every second card is lost on its way back."""
    whole, count = Receiver.arrive, [0]

    def arrive(self, n):
        carry = self.world.carry
        count[0] += 1
        if count[0] % 2 == 0:
            self.world.carry = lambda *a: None
        whole(self, n)
        self.world.carry = carry
    Receiver.arrive = arrive
    for kind in (CountingSender, SackSender):
        count[0] = 0
        print(kind.__name__)
        play(kind, read("7"))
    Receiver.arrive = whole


def three():
    step1.ONE_WAY = 700                              # a round trip of 1,400 ms, the first alarm after 1,000
    for kind in (NaiveSender, LearningSender):
        print(kind.__name__, end=", ")
        step1_say, step1.World.say = step1.World.say, lambda self, text: None
        sender = play(kind, [], one=True)[0]
        step1.World.say = step1_say
        print(f"   believes in {sender.estimate.srtt:.0f} ms, and waits {sender.estimate.rto:.0f}")


def four():
    step1.GAP = 1                                    # twenty segments in twenty milliseconds
    for kind in (SackSender, RackSender):
        print(kind.__name__)
        play(kind, [(7, 2), (16, 5)])                # both arrive, 2 and 5 ms late


if __name__ == "__main__":
    which = {"1": one, "2": two, "3": three, "4": four}.get("".join(sys.argv[1:]))
    which() if which else sys.exit("Which answer? 1, 2, 3 or 4")
