# Step 1: a narrow line, a queue in front of it, and a sender with a fixed number of packets on the way.
# Run: python3 step1.py            (the home line)
#      python3 step1.py mill       (the olive mill, in seconds and baskets)
import heapq, sys
from collections import deque

class Line:
    """Everything goes through here in turn. What finds the queue full is thrown away, and nobody says so."""
    def __init__(self, serve, trip, room):
        self.serve, self.trip, self.room = serve, trip, room    # seconds per packet, empty round trip, places
        self.now, self.free, self.served, self.dropped = 0.0, 0.0, 0, 0
        self.events, self.n = [], 0
    def at(self, time, call, *args):
        self.n += 1
        heapq.heappush(self.events, (time, self.n, call, args))
    def run(self, until):
        while self.events and self.events[0][0] <= until:
            self.now, _, call, args = heapq.heappop(self.events)
            call(*args)
        self.now = until
    def waiting(self):                                          # packets in front of a newcomer
        return max(0.0, self.free - self.now) / self.serve
    def arrive(self, sender, number):
        if self.waiting() > self.room:                          # one is being served, `room` are waiting
            self.dropped += 1
        else:
            self.served += 1
            self.free = max(self.free, self.now) + self.serve
            self.at(self.free, sender.bell, number)             # the acknowledgment, with the packet's number

class Sender:
    way = None                                                  # a round trip of its own, for step 5
    def __init__(self, line, window):
        self.line, self.window = line, window
        self.sent, self.under_way, self.done, self.trip = 0, deque(), 0, 0.0
    def fill(self):
        while len(self.under_way) < int(self.window):
            self.send()
    def send(self):
        self.sent += 1
        self.under_way.append((self.sent, self.line.now))
        self.line.at(self.line.now + (self.way or self.line.trip) - self.line.serve, self.line.arrive, self, self.sent)
    def bell(self, number):
        lost = 0
        while self.under_way[0][0] < number:                    # number 9 came and 8 didn't: 8 is lost
            self.under_way.popleft()
            lost += 1
        self.done += 1
        self.trip = self.line.now - self.under_way.popleft()[1]
        self.news(number, lost)
        self.fill()
    def news(self, number, lost):                               # step 2 learns something here
        pass

HOME = dict(serve=1538 * 8 / 50e6, trip=0.040, room=650)        # 50 Mbit/s, 40 ms, 1 MB of queue
MILL = dict(serve=2, trip=10, room=20)

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["mill"]):
        sys.exit("python3 step1.py   or   python3 step1.py mill")
    mill = sys.argv[1:] == ["mill"]
    print("under way   per minute   the bell comes after   lost" if mill else
          "under way       Mbit/s     round trip      lost")
    for window in (2, 5, 10, 25, 30) if mill else (10, 81, 163, 325, 812, 900):
        line = Line(**(MILL if mill else HOME))
        sender = Sender(line, window)
        sender.fill()
        line.run(600 if mill else 2)                            # let the first heap pass, then count
        done, dropped = sender.done, line.dropped
        line.run(4200 if mill else 12)
        done, dropped = sender.done - done, line.dropped - dropped
        if mill:
            print(f"{window:9} {done / 60:12.1f} {sender.trip:20.0f} s {dropped:6}")
        else:
            print(f"{window:9} {done * 1448 * 8 / 10 / 1e6:12.1f} {sender.trip * 1000:11.0f} ms {dropped:9,}")
