# Break it. Run with one of the words: onebell, if, ringone. Each round ends as soon as the mistake is seen.
import sys, threading, time
from step2 import OneBell
from step4 import BlockingQueue, Closed

def watch(what, seconds=15):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if what(): return True
        time.sleep(0.001)
    return False

def start(count, work):
    for _ in range(count): threading.Thread(target=work, daemon=True).start()

def onebell():
    queue = OneBell(1)
    def cook():
        while True: queue.put("plate")
    def guest():
        while True: queue.take()
    start(4, cook); start(4, guest)
    def all_asleep():
        with queue.bell: return len(queue.bell._waiters) == 8      # Python's own list of the sleepers
    return "all eight are asleep" if watch(all_asleep) else "nothing happened"

def without_a_second_look():
    class If(BlockingQueue):
        def _sleep_while(self, nothing_to_do, bell, seconds):
            if nothing_to_do(): bell.wait(seconds)
    queue, seen = If(1), []
    def guest():
        try: queue.take()
        except Closed: seen.append(1)                              # the ring was empty, and nobody had closed it
    for _ in range(1000):
        start(1, guest)
        watch(lambda: queue.plate._waiters)
        queue.put("plate")                                         # wakes the guest ...
        try: queue.take()                                          # ... and somebody who never slept is faster
        except Closed: continue                                    # not this time
        watch(lambda: seen)
        return "a guest woke up, didn't look, and found an empty ring"
    return "nothing happened"

def ringone():
    class RingOne(BlockingQueue):
        def close(self):
            with self.lock: self.closed = True; self.place.notify(); self.plate.notify()
    queue, home = RingOne(1), []
    def guest():
        try: queue.take()
        except Closed: home.append(1)
    start(4, guest)
    watch(lambda: len(queue.plate._waiters) == 4)
    queue.close()
    watch(lambda: home)
    return f"{len(home)} guest went home, {len(queue.plate._waiters)} sleep for ever"

print({"onebell": onebell, "if": without_a_second_look, "ringone": ringone}[sys.argv[1]]())
