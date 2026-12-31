# Step 4: a producer. Ragnhild sends a sheet when it's full or when it has waited long enough.
import tempfile, threading, time
from step1 import sheet
from step3 import Line, Station


class Ragnhild:                           # a producer: her sheet leaves when it's full, or `patience` after its first bird
    def __init__(self, port, full=16, patience=1.0):
        self.line, self.full, self.patience = Line(port), full, patience
        self.birds, self.since, self.sent = [], None, []
        self.lock, self.open = threading.Condition(), True
        self.thread = threading.Thread(target=self.watch, daemon=True)
        self.thread.start()

    def see(self, bird):
        with self.lock:
            self.birds.append(bird)
            self.since = self.since or time.monotonic()
            if len(self.birds) >= self.full:
                self.send("full")

    def send(self, why):
        first, _ = self.line.ask(b"P", 17, wait=5000, raw=sheet(self.birds))
        self.sent.append((first, len(self.birds), why))
        self.birds, self.since = [], None
        self.lock.notify_all()

    def watch(self):
        with self.lock:
            while self.open:
                if self.birds and time.monotonic() - self.since >= self.patience:
                    self.send("waited")
                self.lock.wait(0.02)

    def close(self):
        with self.lock:
            while self.birds:
                self.lock.wait()
            self.open = False
        self.thread.join()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Station(home)
        ragnhild = Ragnhild(jarle.port)
        for i in range(40):
            ragnhild.see(f"gull {i}")
        ragnhild.close()
        print(f"{jarle.calls} calls for 40 birds")
        for first, count, why in ragnhild.sent:
            print(f"  stamped {first:2}, {count:2} birds, {why}")
