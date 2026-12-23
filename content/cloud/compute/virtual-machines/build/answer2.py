import tempfile
from step3 import Machine

class WithDisk(Machine):
    GB, PRICE = 100, 0.08 / (730 * 3600)            # dollars per GB and second
    storage = 0.0
    def wait(self, seconds):
        super().wait(seconds)
        if self.state != "terminated":
            self.storage += self.GB * self.PRICE * seconds

with tempfile.TemporaryDirectory() as house:
    m = WithDisk("checkout", 1, house)
    m.start(); m.wait(3600); m.stop()
    m.wait(729 * 3600)                              # forgotten for the rest of the month
    print(f"machine ${m.bill:.2f}, disk ${m.storage:.2f}")
