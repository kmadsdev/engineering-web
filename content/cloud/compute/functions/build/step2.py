import os, signal, time
import step1

class Service(step1.Service):
    KEEP = 1.0                                                  # seconds that an idle sandbox is kept
    def give_back(self, box):                                   # freeze it, and note the time
        os.kill(box.process.pid, signal.SIGSTOP)
        box.since = time.perf_counter()
        super().give_back(box)
    def take(self):
        with self.lock:                                         # the seat goes back to the garage
            old = [b for b in self.idle if time.perf_counter() - b.since > self.KEEP]
            self.idle = [b for b in self.idle if b not in old]
        for box in old:
            box.process.kill()
        box, how = super().take()
        if how == "warm":
            os.kill(box.process.pid, signal.SIGCONT)            # thaw
        return box, how

if __name__ == "__main__":
    service = Service()
    for order, pause in ((7731, 0), (7732, 0.5), (7733, 1.5)):
        time.sleep(pause)
        r = service.call({"order": order})
        print(f"after {pause} s  {r['how']}  {r['ms']:4} ms  own timer ticked {r['ticks']} times")
    service.stop()
