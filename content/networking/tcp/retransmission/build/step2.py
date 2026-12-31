# Step 2: a timer. If no news comes for a fixed time, the oldest missing segment goes out again.
# Run: python3 step2.py 7 1000          (which one is lost, how long to wait in ms)
#      python3 step2.py 0 100 one       (one segment at a time: the next leaves when the card is back)
import sys
from step1 import Sender, TOTAL, play, read


class TimerSender(Sender):
    def __init__(self, world, receiver, trouble, wait=1000, one=False):
        self.wait, self.one, self.tries, self.alarm, self.goal = wait, one, 0, None, 0
        super().__init__(world, receiver, trouble)

    def begin(self):
        self.world.at(20, self.send, 1) if self.one else super().begin()

    def arm(self):                                   # one alarm clock for the whole connection
        self.alarm = None
        if self.upto < len(self.sent):               # something is still on its way
            self.alarm = self.world.now + self.patience()
            self.world.at(self.alarm, self.ring, self.alarm, last=True)

    def patience(self):
        return self.wait * 2 ** self.tries           # twice as long after each failure

    def ring(self, mine):
        if mine == self.alarm:                       # an older alarm that was moved doesn't count
            self.timeout()

    def timeout(self):
        waited = self.patience()
        self.tries += 1
        self.goal = len(self.sent)                   # after an alarm, everything that's out is in doubt
        self.send(self.upto + 1, f"no news for {waited:.0f} ms")
        self.arm()

    def send(self, n, why=""):
        super().send(n, why)
        if self.alarm is None:
            self.arm()

    def card(self, upto, also):
        if upto > self.upto:                         # news: start the clock again
            self.news(upto)
            self.upto = upto
            if upto < self.goal:                     # the next hole doesn't wait for another alarm
                self.send(upto + 1, "the card stops at the next hole")
            if self.one and upto < TOTAL:
                self.send(upto + 1)
            self.arm()

    def news(self, upto):                            # step 3 learns something here, too
        self.tries = 0


if __name__ == "__main__":
    a = sys.argv[1:] + ["7", "1000"][len(sys.argv) - 1:]
    if not (a[1].isascii() and a[1].isdigit() and int(a[1])):
        sys.exit("The second number is the wait in ms, above 0.")
    play(TimerSender, read(a[0]), wait=int(a[1]), one="one" in a[2:])
