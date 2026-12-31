# Timers: equal times in order of arrival, and canceling. Run: python3 step4.py
import itertools
from step1 import push, pop
from step3 import build

GONE = object()                                            # stands in an entry that no longer counts

class Timers:
    def __init__(self, clean=True):
        self.heap, self.number, self.gone, self.clean = [], itertools.count(), 0, clean

    def add(self, time, what):
        if time != time:                                   # NaN is neither earlier nor later than anything
            raise ValueError("a time that is not a number")
        entry = [time, next(self.number), what]            # the number decides between equal times
        push(self.heap, entry)
        return entry

    def cancel(self, entry):
        if entry[2] is GONE:                               # it has fired, or was canceled before
            return False
        entry[2], self.gone = GONE, self.gone + 1
        if self.clean and len(self.heap) > 100 and self.gone * 2 > len(self.heap):
            self.heap = [e for e in self.heap if e[2] is not GONE]
            build(self.heap)
            self.gone = 0
        return True

    def due(self, now):
        """The earliest live timer whose time has come, as (time, what), or None."""
        while self.heap and (self.heap[0][2] is GONE or self.heap[0][0] <= now):
            time, _, what = entry = pop(self.heap)
            if what is not GONE:
                entry[2] = GONE                            # a cancel that comes too late changes nothing
                return time, what
            self.gone -= 1
        return None

if __name__ == "__main__":
    class OnlyTime(list):
        def __lt__(self, other):
            return self[0] < other[0]
    plain, timers = [], Timers()
    for name in "ABC":
        push(plain, OnlyTime([45, name]))
        timers.add(45, name)
    print("three with the same time, heap alone: ", *[pop(plain)[1] for _ in "ABC"])
    print("three with the same time, with number:", *[timers.due(45)[1] for _ in "ABC"])

    timers, cards = Timers(), {}
    for time, name in ((20, "yellow"), (50, "orange"), (35, "brown"), (245, "blue"), (75, "violet"), (160, "red"), (45, "gray")):
        cards[name] = timers.add(time, name)
    for now in range(0, 301):
        if now == 12:
            cards["green"] = timers.add(30, "green")
        if now == 26:
            print(f"t = {now:3} ms  red is canceled:", timers.cancel(cards["red"]))
        while (fired := timers.due(now)) is not None:
            print(f"t = {now:3} ms  {fired[1]} fires, entries left: {len(timers.heap)}, of them canceled: {timers.gone}")
    print("canceling yellow now:", timers.cancel(cards["yellow"]))
