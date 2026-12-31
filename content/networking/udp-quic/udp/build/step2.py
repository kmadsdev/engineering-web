# Numbers on the notes, and a sky that loses one. Run: python3 step2.py
import heapq
import itertools
import re

from step1 import mailbox


class Sky:
    """Carries real datagrams on a pretended clock: a flight takes 100 ms, some take longer, some never end."""

    def __init__(self, lost=(), slow=()):
        self.now, self.plan, self.order = 0, [], itertools.count()
        self.lost, self.slow, self.homes = list(lost), dict(slow), {}

    def at(self, time, action, *args):
        heapq.heappush(self.plan, (time, next(self.order), action, args))

    def home(self, box, reader):
        self.homes[box.getsockname()] = (box, reader)

    def fly(self, sender, text, to):
        name = " ".join(text.split()[:2])                   # such as "NOTE 7"
        if name in self.lost:
            self.lost.remove(name)                          # a hawk takes it, and nobody is told
        else:
            self.at(self.now + 100 + self.slow.pop(name, 0), self.land, sender, text, to)

    def land(self, sender, text, to):
        box, reader = self.homes[to]
        sender.sendto(text.encode(), to)                    # the real datagram
        reader(*box.recvfrom(2048))

    def run(self):
        while self.plan:
            self.now, _, action, args = heapq.heappop(self.plan)
            action(*args)


def clock(ms):
    """5 ms of the computer are 1 minute at the pass, and the race starts at 10:00."""
    return f"{10 + ms // 300}:{ms // 5 % 60:02}"


def number(data, word):
    """The number behind a word, or None for everything that isn't exactly a word and a number."""
    m = re.fullmatch(word.encode() + rb" ([1-9][0-9]{0,3})( [ -~]*)?", data)
    return int(m[1]) if m else None


if __name__ == "__main__":
    sky, fergus, nerys = Sky(lost=["NOTE 7"], slow={"NOTE 1": 30}), mailbox(), mailbox()
    seen = set()

    def board(data, sender):
        n = number(data, "NOTE")
        newest = max(seen, default=0)
        seen.add(n)
        if n != newest + 1:
            gap = [m for m in range(1, n) if m not in seen]
            print(f"{sky.now:4} ms  {clock(sky.now)}  note {n} lands,", f"missing: {gap}" if n > newest else f"but {newest} is newer")

    sky.home(nerys, board)
    for n in range(1, 21):
        sky.at(20 * (n - 1), sky.fly, fergus, f"NOTE {n}", nerys.getsockname())
    sky.run()
    print(len(seen), "of 20 notes landed, and Fergus knows nothing about it")
