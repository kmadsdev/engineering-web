# Step 5: break it with a deploy. Eight orders, four of them under way. Run: python3 step5.py cut, or: python3 step5.py drain
import socket, sys, threading, time
from step1 import Gateway, Service, Store, ask, start

IDS8 = [f"ord_{n}" for n in range(8)]
class SlowOnce(Store):                                     # holds the first four orders until the switch is under way
    def __init__(self): super().__init__(); self.arrived, self.go, self.lock = threading.Semaphore(0), threading.Event(), threading.Lock()
    def write(self, slip):
        self.arrived.release(); self.go.wait(10)
        with self.lock: self.book.append((IDS8[len(self.book)], slip)); return self.book[-1][0]
class Instance(Service):
    def setup(self): super().setup(); self.server.lines.append(self.connection)

def deploy(drain):
    store = SlowOnce(); old, old_port = start(Instance, store=store, day="fine", lines=[])
    gateway, port = start(Gateway, back=old_port)
    answers = []; order = lambda n: answers.append((n, ask(port, slip=f"slip-{n}")[0]))
    first = [threading.Thread(target=order, args=(n,)) for n in range(4)]
    for t in first: t.start()
    for _ in first: store.arrived.acquire()                # four orders are in the hands of the old instance
    if drain:
        gateway.back = start(Instance, store=store, day="fine", lines=[])[1]     # 1. the new one listens, and gets what's new
        store.go.set()
        for t in first: t.join()                           # 2. the old one finishes what it has
        old.shutdown(); old.server_close()                 # 3. only then it goes
    else:
        old.shutdown(); old.server_close()                 # the old one goes, with four orders in its hands
        for line in old.lines: line.shutdown(socket.SHUT_RDWR)
        for t in first: t.join()
        store.go.set()                                     # the database doesn't know about any of this
    for n in range(4, 8): order(n)                         # four more, before the new instance is up in the case "cut"
    end = time.monotonic() + 5
    while len(store.book) < (8 if drain else 4) and time.monotonic() < end: time.sleep(0.01)
    return [s for n, s in sorted(answers)], len(store.book)

if __name__ == "__main__":
    answers, orders = deploy(sys.argv[1:] == ["drain"])
    print("under way", answers[:4], " new", answers[4:], f" errors {sum(s != 201 for s in answers)}, orders in the book {orders}")
    assert (answers, orders) == (([201] * 8, 8) if sys.argv[1:] == ["drain"] else ([502] * 8, 4))
