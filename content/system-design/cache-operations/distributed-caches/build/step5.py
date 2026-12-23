"""Step 5, break it: one long command, and everybody waits."""
import sys, threading, time
from step2 import Client, Server, Timed

class Talkative(Timed):
    def run(self, words):
        if words[0].upper() == b"KEYS":             # looks at every key there is, like the real one
            found = sum(key.startswith(words[1]) for key in self.notes)
            return b":%d\r\n" % (found)
        return super().run(words)

if __name__ == "__main__":
    store = Talkative()
    store.notes = {b"sku:%d" % n: b"59" for n in range(1_000_000)}
    server = Server(store)
    sys.setswitchinterval(0.0005)
    waits, stop = [], threading.Event()

    def ben():
        line = Client(server.port)
        while not stop.is_set():
            start = time.perf_counter()
            line.ask("GET", "sku:88121")
            waits.append((time.perf_counter() - start) * 1000)
            time.sleep(0.001)

    others = [threading.Thread(target=ben) for _ in range(5)]
    for t in others:
        t.start()
    time.sleep(0.5)
    calm = sorted(waits)
    waits.clear()
    start = time.perf_counter()
    count = Client(server.port).ask("KEYS", "sku:")
    took = (time.perf_counter() - start) * 1000
    time.sleep(0.05)
    stop.set()
    for t in others:
        t.join()
    print(f"before:        half of all GETs under {calm[len(calm) // 2]:.2f} ms")
    print(f"KEYS sku:      {count:,} keys in {took:.0f} ms")
    print(f"meanwhile:     the five slowest GETs {', '.join(f'{w:.0f}' for w in sorted(waits)[-5:])} ms")
