# Exercise 4: no power switch. L keeps asking the monitor "am I still the leader?". Each yes is good for 8 s, and L counts
# them from the moment when it asked. After its first suspicion the monitor gives no more yes.
from step3 import EpochNight

class LeaseNight(EpochNight):
    lease, margin = 8, 2                             # seconds. The margin is for clocks that don't run alike
    asked = granted = -2                             # L's last question with an answer, and the monitor's last yes
    def others(self, t):
        if self.cut and self.L.on and t - self.asked >= self.lease:
            self.L.on = False; self.say(t, f"L has had no yes for {t - self.asked} s and stops by itself")
        super().others(t)
    def fence(self, t):                              # the monitor uses only what it knows itself: its own last yes
        over = self.granted + self.lease + self.margin
        assert t >= over
        self.say(t, f"the last yes went out at {self.granted}, so L has stopped by second {over} at the latest")

if __name__ == "__main__":
    night = LeaseNight().run(); print()
    assert len(night.check()) == 2 + 5
