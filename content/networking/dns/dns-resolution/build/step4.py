# Step 4: the notebook. Yes and no are kept, each with its end. Those who ask the same wait together.
# Run: python3 step4.py
import threading
from step2 import A, CNAME, NS
from step3 import Resolver, World, inside

class Cached(Resolver):
    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.book, self.lock, self.busy, self.failed = {}, threading.Lock(), {}, {}

    def now(self):
        return self.world.ms / 1000

    def keep(self, name, kind, records):
        self.book[name, kind] = (self.now() + min(r[2] for r in records), records)

    def note(self, name, kind):
        end, records = self.book.get((name, kind), (0, None))
        return records if self.now() < end else None

    def look(self, name, kind=A, depth=0):
        for k in (kind, CNAME):
            records = self.note(name, k)
            if records is not None and (records or k == kind):
                if k == kind or not records:
                    return records, None
                if depth > 8:
                    raise LookupError("SERVFAIL")
                more, soa = self.look(records[0][3], kind, depth + 1)
                return records + more, soa
        zone, servers = "", None                        # the lowest office whose number is in the book
        labels = name.split(".")
        for i in range(len(labels) - 1, -1, -1):
            part = ".".join(labels[i:])
            known = [a[3] for n in self.note(part, NS) or [] for a in self.note(n[3], A) or []]
            if known:
                zone, servers = part, known
        records, soa = self.walk(name, kind, zone, servers, depth)
        if not records and soa:                         # "no" is an answer too, for as long as the zone says
            self.book[name, kind] = (self.now() + min(soa[2], soa[3][1]), [])
        return records, soa

    def lookup(self, name, kind=A):
        """The door for guests: the second one who asks for the same name waits for the first."""
        key = (name.lower().rstrip("."), kind)
        while True:
            with self.lock:
                if self.note(*key):
                    return self.note(*key)
                if self.now() < self.failed.get(key, 0):
                    raise LookupError("SERVFAIL")        # nobody there: don't try again at once
                event = self.busy.get(key)
                if event is None:
                    mine = self.busy[key] = threading.Event()
                    break
            event.wait(5)
            if getattr(event, "result", None) is not None:
                return event.result
        try:
            mine.result = self.look(*key)[0]
            return mine.result
        except LookupError:
            self.failed[key] = self.now() + 5
            raise
        finally:
            with self.lock:
                del self.busy[key]
            mine.set()

def crowd(porter, name, size=100):
    """Many guests at the same moment. Returns how many of them got nothing."""
    empty = []
    def one():
        try:
            porter.lookup(name)
        except LookupError:
            empty.append(1)
    guests = [threading.Thread(target=one) for _ in range(size)]
    for g in guests:
        g.start()
    for g in guests:
        g.join()
    return len(empty)

def quiet(*words):
    pass

if __name__ == "__main__":
    world = World()
    porter = Cached(world, log=quiet)
    def guest(at, name):
        world.ms, world.asked = at * 1000 + 2, 0
        found = porter.lookup(name)
        ms = world.ms - at * 1000
        print(f"at {at:3} s  {name:22} {found[-1][3] if found else 'no such name':15} {ms:4.0f} ms, questions: {world.asked}")
        return ms, world.asked
    assert guest(0, "www.photos.example") == (242, 3)
    assert guest(25, "www.photos.example") == (2, 0)
    assert guest(26, "api.photos.example") == (202, 1)
    assert guest(27, "mirko.photos.example") == (202, 1)
    assert guest(80, "mirko.photos.example") == (2, 0)
    assert guest(90, "mirko.photos.example") == (202, 1)
    assert guest(299, "www.photos.example") == (2, 0)
    assert guest(301, "www.photos.example") == (202, 1)
    world.ms, world.asked = 1000 * 1000, 0               # the note has expired
    print("100 guests at the same moment, without an answer:", crowd(porter, "www.photos.example"), " questions:", world.asked)
    assert world.asked == 1
    world.ms, world.asked = 2000 * 1000, 0               # expired again, and now Oldtown's telephone is dead
    world.dead.add("198.51.100.53")
    print("Oldtown is dead, 100 guests, without an answer:  ", crowd(porter, "www.photos.example"), "questions:", world.asked)
    assert world.asked == 1
