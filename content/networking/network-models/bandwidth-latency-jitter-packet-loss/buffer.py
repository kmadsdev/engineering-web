# One upload with CUBIC over a line of 10 Mbit/s and 200 ms, packet by packet. What it does to a call beside it.
# Run: python3 buffer.py      A model of the window (RFC 9438) and of CoDel (RFC 8289), not of a kernel:
# no HyStart, which ends the first doubling earlier, and no ECN, which marks packets in place of dropping them.
import heapq
from math import sqrt

PACKET, BASE = 0.0012, 0.200                # s for 1500 bytes on the line, s for the round trip when it's empty


class CoDel:
    """Drops when packets have waited more than 5 ms for longer than 100 ms, then more and more often."""
    def __init__(self):
        self.above = self.next = None
        self.count = 0

    def drop(self, now, waited):
        if waited < 0.005:
            self.above = self.next = None
            return False
        if self.above is None:
            self.above = now + 0.100
        if self.next is None:
            if now < self.above:
                return False
            self.count = max(1, self.count - 2)
        elif now < self.next:
            return False
        else:
            self.count += 1
        self.next = now + 0.100 / sqrt(self.count)
        return True


def upload(room, codel=None, seconds=120):
    """[(time, wait in ms)] of the packets that got in, and the times at which packets were lost"""
    window, peak, since, slow, reno = 10.0, 0.0, 0.0, True, 10.0
    free, flying, cut, waits, lost = 0.0, 0, -1.0, [], []
    events = [(0.0, 0, "go", 0.0)]
    number = 1
    while events:
        now, _, what, sent = heapq.heappop(events)
        if now > seconds:
            break
        if what == "ack":
            flying -= 1
            if slow:
                window += 1
            else:
                k = (peak * 0.3 / 0.4) ** (1 / 3)
                reno += 0.529 / window
                goal = 0.4 * (now - since + BASE - k) ** 3 + peak
                window = max(window + max(0.0, goal - window) / window, reno)
        elif what == "loss":
            flying -= 1
            lost.append(sent)
            if sent > cut:                  # one cut per round trip, however many are missing
                peak = window
                window, since, cut, slow = max(2.0, window * 0.7), now, now, False
                reno = window
        while flying < int(window):
            wait = max(0.0, free - now)
            full = wait > room * PACKET
            gone = full or (codel is not None and codel.drop(now + wait, wait))
            if not gone:
                free = now + wait + PACKET
                waits.append((now, wait * 1000))
            back = max(free, now) + BASE + (4 * PACKET if gone else 0)      # a hole is noticed a little later
            heapq.heappush(events, (back, number, "loss" if gone else "ack", now))
            number, flying = number + 1, flying + 1
    return waits, lost


def runs():
    return {"1 MB": upload(667), "100 KB": upload(67), "1 MB with CoDel": upload(667, CoDel())}


if __name__ == "__main__":
    print("                  seconds 20 to 120                            lost in")
    print("buffer            wait: mean  highest   line used   lost   seconds 0 to 20")
    for name, (waits, lost) in runs().items():
        late = [w for t, w in waits if t >= 20]
        print(f"{name:16} {sum(late) / len(late):8.0f} ms {max(late):5.0f} ms {len(late) * PACKET / 100:10.1%} {sum(t >= 20 for t in lost):6} {sum(t < 20 for t in lost):17}")
