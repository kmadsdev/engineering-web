# Step 6: a gap. The events say what to do, not how things are, so none may be left out. Say: late or lost.
import sys

LIMIT = 40                                             # wait this long for a missing number
ARRIVES = {"late": [(0, 1, "+0"), (15, 3, "-50"), (35, 2, "+50")],      # minute, number, change of the points
           "lost": [(0, 1, "+0"), (15, 3, "-50")]}

class Inbox:
    def __init__(self):
        self.next, self.held, self.since, self.points = 1, {}, None, 0

    def receive(self, minute, number, change):
        if number < self.next or number in self.held:
            return print(f"  {minute:>2}: number {number} again, ignored")
        self.held[number] = change
        while self.next in self.held:
            change = self.held.pop(self.next)
            self.points += int(change)
            print(f"  {minute:>2}: number {self.next} done, points {self.points}")
            self.next += 1
        self.since = minute if self.held else None     # something is waiting: a number is missing
        if self.held:
            print(f"  {minute:>2}: number {number} waits, {self.next} is missing")

    def tick(self, minute, ask):
        if self.since is not None and minute - self.since >= LIMIT:
            self.next, self.points = ask()             # the whole truth from the owner of the orders
            self.held = {n: c for n, c in self.held.items() if n >= self.next}
            self.since = None
            print(f"  {minute:>2}: {LIMIT} minutes are over, asked the owner: points {self.points}, next is {self.next}")

if __name__ == "__main__":
    inbox, events = Inbox(), dict((e[0], e) for e in ARRIVES[sys.argv[1]])
    for minute in range(61):
        if minute in events:
            inbox.receive(*events[minute])
        inbox.tick(minute, ask=lambda: (4, 0))
    assert (inbox.next, inbox.points) == (4, 0)
