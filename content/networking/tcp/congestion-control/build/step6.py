# Step 6, break it: October 1986. Nobody slows down, and whoever hears nothing for 60 ms sends the packet again.
# Run: python3 step6.py impatient      python3 step6.py carmen
import sys
from step1 import Line, Sender, HOME
from step2 import Reno

class Impatient(Sender):
    PATIENCE = 0.060
    def __init__(self, line, window=20):
        super().__init__(line, window)
        self.useful = set()
        self.fill()
    def fill(self):
        while len(self.under_way) < self.window:
            self.sent += 1
            self.under_way.append(self.sent)
            self.copy(self.sent)
    def copy(self, number):
        if number not in self.useful:
            line = self.line
            line.at(line.now + line.trip - line.serve, line.arrive, self, number)
            line.at(line.now + self.PATIENCE, self.copy, number)
    def bell(self, number):
        if number not in self.useful:                            # a copy that's served twice helps nobody
            self.useful.add(number)
            self.under_way.remove(number)
            self.fill()

if __name__ == "__main__":
    if sys.argv[1:] not in (["impatient"], ["carmen"]):
        sys.exit("python3 step6.py impatient   or   python3 step6.py carmen")
    print("senders   line is busy   useful work   packets waiting   lost")
    for n in (1, 5, 10, 20, 40, 80):
        line = Line(**HOME)
        senders = [Impatient(line) if sys.argv[1] == "impatient" else Reno(line) for _ in range(n)]
        line.run(10)
        useful = sum(len(s.useful) if sys.argv[1] == "impatient" else s.done for s in senders)
        busy = min(1, (line.served - line.waiting()) * line.serve / 10)
        print(f"{n:7} {busy:15.0%} {useful * line.serve / 10:10.0%} {line.waiting():14.0f} {line.dropped:10,}")
