"""A hash map in five steps. One step: python3 hashmap.py step3    All steps and both failures: python3 hashmap.py"""
import random, sys, time
EMPTY, TOMBSTONE = None, "taken"                   # a slot holds EMPTY, TOMBSTONE or a pair [key, value]
GUESTS = [(2483, "Ana"), (9487, "Ben"), (7483, "Cleo"), (1483, "Dan"), (5480, "Eva"), (6486, "Finn")]

def show(text, rack):                              # prints the rail, a point is a free slot
    row = [s[1] if isinstance(s, list) else s or "." for s in rack.slots]
    print(f"{text:<12}| {' '.join(f'{name:<5}' for name in row).rstrip()}")

def fill(rack, guests):
    for number, name in guests:
        rack.put(number, name)
        show(f"put {number}", rack)
    return rack

class Rack1:                                       # step 1: fixed slots, no answer to a collision
    def __init__(self, slots=8):
        self.slots, self.looks = [EMPTY] * slots, 0
    def home(self, key):
        return hash(key) % len(self.slots)
    def put(self, key, value):
        self.slots[self.home(key)] = [key, value]
    def get(self, key):
        slot = self.slots[self.home(key)]
        return slot[1] if slot and slot[0] == key else None

def step1():
    rack = fill(Rack1(), GUESTS[:3])
    print("get 2483 ->", rack.get(2483), "  get 7483 ->", rack.get(7483))

class Rack2(Rack1):                                # step 2: taken? The next free slot, and look there too
    def find(self, key):
        """Returns (slot of the key or None, slot where it could go)."""
        at = self.home(key)
        for _ in range(len(self.slots)):
            self.looks += 1
            slot = self.slots[at]
            if slot is EMPTY:
                return None, at
            if slot[0] == key:
                return at, at
            at = (at + 1) % len(self.slots)        # after the last slot comes the first
        return None, None                          # everything is taken: step 4 prevents that
    def put(self, key, value):
        self.slots[self.find(key)[1]] = [key, value]
    def get(self, key):
        at = self.find(key)[0]
        return None if at is None else self.slots[at][1]

def step2():
    rack = fill(Rack2(), GUESTS[:4])
    for number, _ in GUESTS[:4]:
        rack.looks = 0
        print(f"get {number} -> {rack.get(number)}, slots looked at: {rack.looks}")

class Rack3(Rack2):                                # step 3: delete, and leave a tombstone behind
    leaves = TOMBSTONE
    def delete(self, key):
        at = self.find(key)[0]
        if at is not None:
            self.slots[at] = self.leaves
    def find(self, key):
        at, free = self.home(key), None            # new: free = the first tombstone on the way
        for _ in range(len(self.slots)):
            self.looks += 1
            slot = self.slots[at]
            if slot is EMPTY:
                return None, at if free is None else free
            if slot is TOMBSTONE:                  # new: remember it as a free place, and go on
                free = at if free is None else free
            elif slot[0] == key:
                return at, at
            at = (at + 1) % len(self.slots)
        return None, free

def step3(kind=Rack3):
    rack = fill(kind(), GUESTS[:4])
    rack.delete(7483)
    show("delete 7483", rack)
    rack.looks = 0
    print(f"get 1483 -> {rack.get(1483)}, slots looked at: {rack.looks}")

class HashMap(Rack3):                              # step 4: grow before the slots run out
    limit = 2 / 3
    def __init__(self, slots=8):
        super().__init__(slots)
        self.used = 0                              # entries and tombstones: both make a search longer
    def put(self, key, value):
        at, free = self.find(key)
        if at is None and self.slots[free] is EMPTY:
            if self.used + 1 > self.limit * len(self.slots):
                self.grow()
                free = self.find(key)[1]
            self.used += 1
        self.slots[free] = [key, value]
    def grow(self):
        old = [slot for slot in self.slots if slot is not EMPTY and slot is not TOMBSTONE]
        self.slots, self.used = [EMPTY] * (len(self.slots) * 2), len(old)
        for key, value in old:
            self.slots[self.find(key)[1]] = [key, value]

def step4():
    rack = fill(HashMap(), GUESTS)
    print("slots:", len(rack.slots), "  everybody found:", all(rack.get(k) == v for k, v in GUESTS))

def step5(n=100_000):
    rng = random.Random(15)
    numbers = rng.sample(range(10**12), 2 * n)
    here, away = numbers[:n], numbers[n:]
    print("load   there: counted  formula   not there: counted  formula")
    for load in (0.25, 0.5, 0.667, 0.75, 0.875, 0.95):
        load = min(load, n / 2**16)                # a small n can't fill the table further
        rack = Rack2(2**16)
        inside = here[:int(load * 2**16)]
        for k in inside: rack.put(k, k)
        counted = []
        for asked in (rng.sample(inside, len(inside)), away):
            rack.looks = 0
            for k in asked[:30_000]: rack.get(k)
            counted.append(rack.looks / min(len(asked), 30_000))
        f = 1 / (1 - load)
        print(f"{load:.3f}  {counted[0]:14.2f} {(1 + f) / 2:8.2f}  {counted[1]:18.2f} {(1 + f * f) / 2:8.2f}")
    ours, real = HashMap(), {}
    for name, put, get in (("HashMap", ours.put, ours.get), ("dict", real.__setitem__, real.get)):
        t0 = time.perf_counter()
        for k in here: put(k, k)
        t1 = time.perf_counter()
        for k in here: get(k)
        t2 = time.perf_counter()
        print(f"{name:<8} {n} entries: put {(t1 - t0) / n * 1e9:5.0f} ns, get {(t2 - t1) / n * 1e9:5.0f} ns each")

class NoTombstone(Rack3):                          # break it 1: a delete that leaves nothing behind
    leaves = EMPTY

def break1():
    step3(NoTombstone)

class SameHash(int):                               # break it 2: every key starts at the same slot
    def __hash__(self): return 3

def break2():
    for kind in (int, SameHash):
        for n in (500, 1000, 2000):
            rack = HashMap(4096)                   # large enough, so that nothing but the hash is to blame
            for k in range(n): rack.put(kind(k * 7919), k)
            print(f"{kind.__name__:<8} {n:>5} keys: {rack.looks:>9,} slots looked at")

if __name__ == "__main__":                         # keep this at the end of the file, it runs the parts by name
    for name in sys.argv[1:] or [n for n in list(globals()) if n.startswith(("step", "break"))]:
        print("---", name)
        globals()[name]()
