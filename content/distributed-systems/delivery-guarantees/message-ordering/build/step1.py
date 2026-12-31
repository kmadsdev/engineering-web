# Step 1: one pile of slips, and as many workers as you like. Say how many: 1 or 2.
import sys, threading, time
from collections import deque

TICK = 0.01                                            # a minute of the workshop lasts a hundredth of a second
WORK = {"created": 15, "paid": 30, "canceled": 15}     # minutes per job, like primer, color, varnish
EVENTS = [(7001, "created"), (7002, "created"), (7001, "paid"),
          (7001, "canceled"), (7002, "paid"), (7003, "created")]

class Shop:
    def __init__(self):
        self.status, self.lock = {}, threading.Lock()

    def handle(self, worker, order, event):
        time.sleep(WORK[event] * TICK)                 # the work: ask the bank, print a label ...
        with self.lock:
            self.status[order] = event                 # the last one who writes wins
            print(f"  {worker:<6} {order} {event}")

def work(name, pile, shop):
    while pile:
        try:
            order, event = pile.popleft()              # take the top slip
        except IndexError:
            return                                     # somebody else took the last one
        shop.handle(name, order, event)

def run(jobs):                                         # jobs: a function and its arguments per worker
    threads = [threading.Thread(target=f, args=a) for f, *a in jobs]
    for t in threads:
        t.start()
        time.sleep(5 * TICK)                           # the next one comes in five minutes later
    for t in threads:
        t.join()

if __name__ == "__main__":
    names = ["Cyril", "Priya"][:int(sys.argv[1])]
    shop, pile = Shop(), deque(EVENTS)
    run([(work, name, pile, shop) for name in names])
    print("order 7001 ends as:", shop.status[7001])
