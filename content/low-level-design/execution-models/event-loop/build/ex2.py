# Exercise 2: Paek. A thread does the long work and wakes the loop when it's done. Run: python3 ex2.py
import hashlib
import queue
import socket
import threading
from step3 import READ, SocketLoop


class WorkLoop(SocketLoop):
    def __init__(self):
        super().__init__()
        self.results, self.running = queue.SimpleQueue(), 0
        self.ear, self.bell = socket.socketpair()              # a thread can't touch the queue, but it can ring
        self.ear.setblocking(False)
        self.bell.setblocking(False)

    def work(self, task, then):
        """Runs task() in a thread, and then(result, error) in the loop."""
        if not self.running:
            self.watch(self.ear, READ, self.collect_results)
        self.running += 1

        def paek():
            try:
                result = task(), None
            except Exception as error:
                result = None, error
            self.results.put((then, result))
            try:
                self.bell.send(b"!")
            except BlockingIOError:
                pass                                           # it has been ringing for long, that's enough
        threading.Thread(target=paek, daemon=True).start()

    def collect_results(self, ear):
        ear.recv(4096)
        while not self.results.empty():
            then, result = self.results.get()
            self.running -= 1
            self.soon(then, *result)
        if not self.running:
            self.unwatch(ear)                                  # or the loop would never end


def ticks_during(use_thread):
    loop, ticks, done = WorkLoop(), [], []

    def tick():
        ticks.append(1)
        if not done:
            loop.later(0.005, tick)

    def long_work():
        return hashlib.pbkdf2_hmac("sha256", b"secret", b"salt", 1_000_000).hex()[:8]

    def finish(result, error):
        done.append((result, repr(error)))

    loop.soon(tick)
    if use_thread:
        loop.work(long_work, finish)
        loop.work(lambda: 1 / 0, lambda result, error: print("the second task failed:", repr(error)))
    else:
        loop.soon(lambda: finish(long_work(), None))
    loop.run()
    return len(ticks), done[0][0]


if __name__ == "__main__":
    alone, same = ticks_during(False)
    beside, result = ticks_during(True)
    assert result == same
    print("in the loop:    more than 5 ticks during the work?", alone > 5)
    print("in the thread:  more than 5 ticks during the work?", beside > 5)
