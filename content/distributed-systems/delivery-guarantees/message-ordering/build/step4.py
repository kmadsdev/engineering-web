# Step 4: one pile, four workers, and a lane per order inside the program. Nobody works on an order that's in work.
import threading, time
from collections import deque
from step1 import TICK, WORK

LOG = [(order, event) for event in ("created", "paid", "canceled") for order in range(7001, 7009)]

class Lanes:
    def __init__(self):
        self.lanes, self.ready = {}, deque()           # order -> its open events, and orders that may be taken
        self.done, self.committed = set(), 0           # finished offsets above the bookmark, and the bookmark
        self.closed, self.cond, self.status = False, threading.Condition(), {}

    def add(self, offset, order, event):
        with self.cond:
            if order not in self.lanes:
                self.lanes[order] = deque()
                self.ready.append(order)
                self.cond.notify()
            self.lanes[order].append((offset, event))

    def work(self):
        while True:
            with self.cond:
                self.cond.wait_for(lambda: self.ready or (self.closed and not self.lanes))
                if not self.ready:
                    return
                order = self.ready.popleft()           # taken: it isn't in ready until this event is done
                offset, event = self.lanes[order][0]
            time.sleep(WORK[event] * TICK)
            with self.cond:
                self.status[order] = event
                self.lanes[order].popleft()
                if self.lanes[order]:
                    self.ready.append(order)
                else:
                    del self.lanes[order]
                self.done.add(offset)
                while self.committed in self.done:     # the bookmark stops at the first unfinished event
                    self.done.remove(self.committed)
                    self.committed += 1
                self.cond.notify_all()

def process(log, workers):
    pool = Lanes()
    threads = [threading.Thread(target=pool.work) for _ in range(workers)]
    start = time.monotonic()
    for t in threads:
        t.start()
    for offset, (order, event) in enumerate(log):
        pool.add(offset, order, event)
    with pool.cond:
        pool.closed = True
        pool.cond.notify_all()
    for t in threads:
        t.join()
    return pool, (time.monotonic() - start) / TICK

if __name__ == "__main__":
    alone = sum(WORK[event] for _, event in LOG)
    pool, minutes = process(LOG, 4)
    print(f"{len(LOG)} events of 8 orders, {alone} minutes for one worker alone")
    print("four workers took less than a third of that:", minutes < alone / 3)
    print("orders that end as canceled:", sum(s == "canceled" for s in pool.status.values()), "of 8")
    print("bookmark:", pool.committed)
    assert set(pool.status.values()) == {"canceled"} and pool.committed == len(LOG)
