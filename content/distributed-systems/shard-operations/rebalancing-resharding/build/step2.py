# Step 2: every shard keeps a numbered log of its changes, and the mover uses it. Run: python3 step2.py
from step1 import slot

class Shard:
    def __init__(self, name):
        self.name, self.slots, self.log = name, {}, []
    def write(self, key, change):
        rows = self.slots.setdefault(slot(key), {})
        rows[key] = rows.get(key, 0) + change
        self.log.append((slot(key), key, rows[key]))        # the slip: the new value, not "minus 100"
    def apply(self, key, value):
        self.slots.setdefault(slot(key), {})[key] = value

def move(s, old, new, clock, say=print, copy=39.06, batch=0.5):
    """Copies slot s while others write. clock(until) lets time pass, and their writes happen. Returns the pause."""
    place = len(old.log)                                    # first the box for the slips ...
    snapshot = dict(old.slots.get(s, {}))                   # ... then the copy
    say(f"{clock(0):8.2f} s  log at {place}, the copy begins")
    clock(clock(0) + copy)                                  # 1.95 GB at 50 MB/s
    new.slots[s] = snapshot
    say(f"{clock(0):8.2f} s  copy done, the log is at {len(old.log)}")
    def catch_up():
        nonlocal place
        news = [c for c in old.log[place:] if c[0] == s]; place = len(old.log)
        for _, key, value in news: new.apply(key, value)
        return len(news)
    while True:                                             # rounds, until little is left
        n = catch_up(); clock(clock(0) + n / 2000 + batch)  # 2,000 changes a second, sent twice a second
        say(f"{clock(0):8.2f} s  {n} changes carried over")
        if n <= 10: break
    old.closed = s; start = clock(0)                        # "nobody writes for one minute"
    clock(start + 0.10)                                     # what has begun may finish
    n = catch_up(); clock(start + 0.15)
    say(f"{clock(0):8.2f} s  nobody writes, the last {n} changes carried over")
    return start

def writer(old, events):
    """events: (second, key, change), in order. A write during the pause waits."""
    now, waiting = [0.0], []
    def clock(until):
        while events and events[0][0] <= until:
            t, key, change = events.pop(0)
            if getattr(old, "closed", None) == slot(key): waiting.append((t, key, change))
            else: old.write(key, change)
        now[0] = max(now[0], until)
        return now[0]
    return clock, waiting

if __name__ == "__main__":
    three, nineteen = Shard("shard 3"), Shard("shard 19")
    three.write("account:7", 50000); three.write("account:1018", 50000)    # two accounts of slot 563
    events = [(21.40, "account:7", -10000)]                 # T1: Ana pays Bruno 100.00 in the middle of the copy
    events += [(0.08 + 0.2 * i, "account:1018", -1) for i in range(300)]   # and others pay, five times a second
    clock, waiting = writer(three, sorted(events))
    start = move(563, three, nineteen, clock)
    end = clock(start + 0.20)                               # the map gets its new line
    for t, key, change in waiting: nineteen.write(key, change)
    print(f"{end:8.2f} s  the map says shard 19. Writes that waited: {len(waiting)}, for {end - waiting[0][0]:.2f} s")
    print(f"account:7 on shard 19: {nineteen.slots[563]['account:7'] / 100:.2f}")
    assert nineteen.slots[563] == {"account:7": 40000, "account:1018": 50000 - sum(0.08 + 0.2 * i <= end for i in range(300))}
