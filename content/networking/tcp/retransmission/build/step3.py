# Step 3: a timer that learns. It measures round trips, and waits for the usual time plus four deviations.
# Run: python3 step3.py                 (six round trips, one row each)
#      python3 step3.py 7               (the twenty segments, number 7 is lost)
import sys
from step1 import play, read
from step2 import TimerSender


class Estimate:
    """RFC 6298: srtt is the usual round trip, var how far it usually strays."""
    def __init__(self, floor=1000):
        self.srtt, self.var, self.floor, self.rto = None, None, floor, 1000

    def sample(self, r):
        if self.srtt is None:
            self.srtt, self.var = r, r / 2
        else:                                        # var first: it needs the old srtt
            self.var = 3 / 4 * self.var + 1 / 4 * abs(self.srtt - r)
            self.srtt = 7 / 8 * self.srtt + 1 / 8 * r
        self.rto = max(self.floor, self.srtt + 4 * self.var)


class LearningSender(TimerSender):
    def __init__(self, *args, **options):
        self.estimate = Estimate()
        super().__init__(*args, **options)

    def patience(self):
        return self.estimate.rto * 2 ** self.tries

    def news(self, upto):                            # Karn: no lesson from anything that was sent twice
        fresh = range(self.upto + 1, upto + 1)
        if all(len(self.sent[n]) == 1 for n in fresh):
            self.estimate.sample(self.world.now - self.sent[upto][0])
            self.tries = 0                           # until then, the longer wait stays


def table(samples):
    e = Estimate(floor=0)
    print("round trip   usual   strays   usual + 4 x strays   with a floor of 1000")
    for r in samples:
        e.sample(r)
        print(f"{r:7} ms {e.srtt:7.1f} {e.var:8.1f} {e.rto:20.1f} {max(1000, e.rto):22.1f}")
    return e


if __name__ == "__main__":
    if len(sys.argv) > 1:
        play(LearningSender, read(sys.argv[1]))
    else:
        e = table([200, 210, 190, 200, 260, 200])
        assert (round(e.srtt, 1), round(e.var, 1)) == (206.5, 38.9)
