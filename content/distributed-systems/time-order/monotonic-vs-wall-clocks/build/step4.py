# Step 4: the glass lies on its side. The machine sleeps for 2,000 ms, and so does its counter.
from step2 import Machine as Awake, wait

class Machine(Awake):
    slept = 0
    def sleep(self, ms):
        self.truth += ms                  # the world goes on, the counter doesn't
        self.slept += ms
        self.base += ms                   # on waking up, the time of day is put right
    def boot(self): return self.count + self.slept

if __name__ == "__main__":
    for name in ("wall", "mono", "boot"):
        m = Machine()
        true, _ = wait(m, getattr(m, name), 4500, {3000: lambda: m.sleep(2000)})
        print(f"asleep for 2,000 ms   waiting on {name}   in truth {true:6,.0f} ms")
