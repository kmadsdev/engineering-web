"""A cache in front of SQLite, in five steps. Run: python3 shop.py 1   (then 2, 3, 4, 5)"""
import random, sqlite3, sys, threading

# Step 1: look, ask, store
db = sqlite3.connect(":memory:", check_same_thread=False)   # the price list in the back office
db.execute("CREATE TABLE shoe (id INTEGER PRIMARY KEY, price INTEGER)")
db.execute("INSERT INTO shoe VALUES (88121, 59)")
notepad = {}                            # the notepad on the till
walks = 0                               # how often somebody went to the back office

def ask(shoe):
    global walks
    walks += 1
    return db.execute("SELECT price FROM shoe WHERE id = ?", (shoe,)).fetchone()[0]

def write_list(shoe, new):
    db.execute("UPDATE shoe SET price = ? WHERE id = ?", (new, shoe))
    db.commit()

def price(shoe):
    if shoe not in notepad:             # look
        notepad[shoe] = ask(shoe)       # ask, then store
    return notepad[shoe]

def step1():
    print("customer 1 pays", price(88121), "  walks:", walks)
    print("customer 2 pays", price(88121), "  walks:", walks)
    write_list(88121, 49)
    print("the list says 49, customer 3 pays", price(88121), "  walks:", walks)
    del notepad[88121]                  # cross out the note
    print("note crossed out, customer 4 pays", price(88121), "  walks:", walks)

# Step 2: every note has an end
now = 0.0                               # our own clock in seconds, so that a minute takes no time

class Cache:
    def __init__(self, seconds): self.seconds, self.notes = seconds, {}
    def get(self, key):
        value, end = self.notes.get(key, (None, 0))
        return value if now < end else None
    def slip(self, key): return None    # step 4 fills this in
    def set(self, key, value, slip=None):
        self.notes[key] = (value, now + self.seconds)
        return "stored"
    def delete(self, key): self.notes.pop(key, None)

def read(cache, shoe, on_the_way=None):
    value = cache.get(shoe)             # look
    if value is None:
        slip = cache.slip(shoe)
        value = ask(shoe)               # ask
        if on_the_way: on_the_way()     # step 3 lets somebody in here
        result = cache.set(shoe, value, slip)                   # store
        if on_the_way: print(f"  Ana comes back with {value}: {result}")
    return value

def step2():
    global now
    cache = Cache(seconds=60)
    read(cache, 88121)
    write_list(88121, 49)               # and nobody crosses out the note
    for now in (1, 59, 60):
        print(f"second {now:2}: the list says 49, the customer pays {read(cache, 88121)}")

# Step 3: force the race with two threads
def race(cache):
    global now
    has_read, has_deleted = threading.Event(), threading.Event()
    def pause():
        has_read.set()                  # Ana has 59 in her head
        has_deleted.wait()              # and is slow on the way back
    def clara():
        has_read.wait()
        write_list(88121, 49)           # first the list
        cache.delete(88121)             # then the note
        print("  Clara writes 49 into the list and finds no note to cross out")
        has_deleted.set()
    threads = [threading.Thread(target=read, args=(cache, 88121, pause)), threading.Thread(target=clara)]
    for t in threads: t.start()
    for t in threads: t.join()
    for now in (1, 59, 60):
        print(f"  second {now:2}: the customer pays {read(cache, 88121)}")

def step3(): race(Cache(seconds=60))

# Step 4: a numbered slip for whoever goes to ask
class SlipCache(Cache):
    def __init__(self, seconds):
        super().__init__(seconds)
        self.slips, self.last = {}, 7000
    def slip(self, key):
        if key in self.slips: return None                       # somebody else is on the way
        self.last += 1
        self.slips[key] = self.last
        return self.last
    def set(self, key, value, slip=None):
        if slip is None or self.slips.get(key) != slip: return "refused"
        del self.slips[key]
        return super().set(key, value)
    def delete(self, key):
        super().delete(key)
        self.slips.pop(key, None)       # the slip goes with the note

def step4(): race(SlipCache(seconds=60))

# Step 5: measure hits and walks, 1,000 customers a second, 2,000 shoes
def step5():
    global now, walks
    db.executemany("INSERT OR REPLACE INTO shoe VALUES (?, 59)", ((n,) for n in range(1, 2001)))
    weight = [1 / n ** 0.8 for n in range(1, 2001)]             # shoe 1 is asked for most
    rate = [1000 * w / sum(weight) for w in weight]             # customers per second for each shoe
    print("notes live   hits      walks/s   formula")
    for seconds in (1, 10, 60, 600):
        random.seed(1)
        cache, reads = Cache(seconds), 1000 * max(120, 4 * seconds)
        cache.notes = {n: (59, random.uniform(0, seconds)) for n in range(1, 2001)}   # notes of every age
        for n, shoe in enumerate(random.choices(range(1, 2001), weight, k=reads)):
            now = n / 1000
            if n == reads // 2: walks = 0                       # the first half only warms the cache up
            read(cache, shoe)
        misses = walks / (reads / 2)
        formula = sum(r / (1 + r * seconds) for r in rate)      # one walk, then hits until the note ends
        print(f"{seconds:6} s   {100 * (1 - misses):6.2f} %  {1000 * misses:7.1f}  {formula:7.1f}")

if __name__ == "__main__":
    steps = {"1": step1, "2": step2, "3": step3, "4": step4, "5": step5}
    steps[sys.argv[1]]()                # the number behind "shop.py" in the terminal
