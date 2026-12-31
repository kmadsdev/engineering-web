# Step 4: Esteban, a small BBR (version 1). He measures how fast bells come and how late, and sends at that pace.
# Run: python3 step4.py        (120 s on the home line)
import sys
from collections import deque
from step1 import Line, HOME
from step2 import Reno, show

class Bbr(Reno):
    GAINS, MARGIN = (1.25, 0.75, 1, 1, 1, 1, 1, 1), 0.99
    def __init__(self, line, window=10):
        self.rates, self.best, self.least, self.least_at = deque(), 0.0, float("inf"), 0.0
        self.state, self.gain, self.flat, self.goal, self.round_end = "startup", 2.885, 0, 0.0, 0
        self.rounds, self.phase, self.phase_at, self.pause_end, self.running = 0, 0, 0.0, 0.0, False
        self.notes = deque()                                     # what was known when each packet left
        super().__init__(line, window)
    def fill(self):                                              # no heap: one packet after the other
        if not self.running:
            self.running = True
            self.tick()
    def tick(self):
        if len(self.under_way) < int(self.window):
            self.notes.append((self.sent + 1, self.done, self.line.now))
            self.send()
        pace = self.MARGIN * self.gain * (self.best or 10 / self.line.trip)
        self.line.at(self.line.now + 1 / pace, self.tick)
    def news(self, number, lost):                                # a lost packet changes nothing (version 1)
        now, self.heard = self.line.now, self.line.now
        while self.notes[0][0] < number:
            self.notes.popleft()
        _, done_then, then = self.notes.popleft()
        new_round = number > self.round_end
        if new_round:
            self.round_end, self.rounds = self.sent, self.rounds + 1
        rate = (self.done - done_then) / (now - then)            # bells in this round trip / its length
        while self.rates and (self.rates[-1][1] <= rate):
            self.rates.pop()
        self.rates.append((self.rounds, rate))
        while self.rates[0][0] < self.rounds - 10:               # the best of ten rounds
            self.rates.popleft()
        self.best = self.rates[0][1]
        expired = now - self.least_at > 250 * self.line.trip     # 10 s on the home line, 42 minutes at the mill
        if self.trip <= self.least or expired:                   # the shortest round trip of that time
            self.least, self.least_at = self.trip, now
        self.steer(now, new_round, expired)
        fit = self.best * self.least                             # what the line holds without a queue
        self.window = 4 if self.state == "look" else max(4, 2.885 * fit if self.state == "startup" else 2 * fit)
        self.log.append((now, len(self.under_way), self.trip))
    def steer(self, now, new_round, expired):
        fit = self.best * self.least
        if self.state == "startup" and new_round:                # three rounds without 25 % more: the line is full
            self.flat = 0 if self.best > self.goal * 1.25 else self.flat + 1
            self.goal = max(self.goal, self.best) if self.flat == 0 else self.goal
            if self.flat >= 3:
                self.state, self.gain = "drain", 1 / 2.885
        elif self.state == "drain" and len(self.under_way) <= fit:
            self.state, self.phase, self.phase_at = "cruise", 2, now
        elif self.state == "look" and now >= self.pause_end:
            self.state, self.phase, self.phase_at, self.least_at = "cruise", 2, now, now
        elif self.state == "cruise":
            if expired:                                          # stand almost still for 0.2 s (5 trips) and look
                self.state, self.gain, self.pause_end = "look", 1, now + 5 * self.line.trip + self.least
                return
            if now - self.phase_at > self.least:
                self.phase, self.phase_at = (self.phase + 1) % 8, now
            self.gain = self.GAINS[self.phase]

if __name__ == "__main__":
    line = Line(**HOME)
    esteban = Bbr(line)
    line.run(120)
    print("    time   under way   round trip")
    for t, under_way, trip in show(esteban, (0.1, 0.2, 0.4, 0.6, 1, 5, 10.3, 60, 74.2, 75), 1000):
        print(f"{t:6} s {under_way:11.0f} {trip:9.0f} ms")
    trips = [trip for _, _, trip in esteban.log]
    print(f"measured: {esteban.best * 1448 * 8 / 1e6:.1f} Mbit/s and {esteban.least * 1000:.0f} ms, "
          f"so {esteban.best * esteban.least:.0f} packets fit")
    print(f"{line.dropped:,} lost, {esteban.done * 1448 * 8 / 120 / 1e6:.1f} Mbit/s, "
          f"round trip {1000 * sum(trips) / len(trips):.0f} ms on average")
