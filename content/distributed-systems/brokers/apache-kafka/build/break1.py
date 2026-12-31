# Break it: Tuva wants last October. The table holds the newest birds, everything older lies in the cellar.
#   one: a single Jarle.  three: three people at the counter.  helper: somebody else goes down, Jarle stays.
import sys, tempfile, threading, time
from step1 import sheet
from step3 import OK, Line
from step5 import Patient, Reader

TABLE, TRIP = 160, 0.5                                                    # birds on the table, seconds for one way to the cellar


class Busy(Patient):
    def __init__(self, home, way):
        self.way, self.desks, self.seats = way, [threading.Lock() for _ in range(3 if way == "three" else 1)], {}
        self.trips, self.going = 0, [threading.Semaphore(0) for _ in range(3)]
        super().__init__(home)

    def desk(self):                                                       # each line stays with one person at the counter
        me = threading.get_ident()
        return self.desks[self.seats.setdefault(me, len(self.seats)) % len(self.desks)]

    def cellar(self):
        for visitor in self.going:                                        # everybody comes just now
            visitor.release()
        time.sleep(TRIP)
        self.trips += 1

    def put(self, n, wait, raw):
        with self.desk():
            return super().put(n, wait, raw)

    def fetch(self, n, number, wait, who):
        old = number < self.folders[n].next - TABLE
        if old and self.way == "helper":
            self.cellar()
        with self.desk():
            if old and self.way != "helper":
                self.cellar()
            with self.news[n]:                                            # reading and writing share one file handle
                return OK, self.folders[n].next, self.folders[n].read(number, most=1500)


def play(way):
    with tempfile.TemporaryDirectory() as home:
        jarle = Busy(home, way)
        tuva, wendell, kerstin = (Reader(jarle.port, n) for n in ("Tuva", "Mr. Wendell", "Kerstin"))
        post = Line(jarle.port)
        for n in range(40):
            jarle.folders[17].put(sheet([f"gull {n * 16 + i}" for i in range(16)]))
        wendell.bookmark = kerstin.bookmark = 600
        tuva.fetch(), wendell.fetch(), post.ask(b"P", 17, raw=sheet(["gull"])), kerstin.fetch()      # now each has a place
        for visitor in jarle.going:
            visitor.acquire()
        visits = {"Mr. Wendell": wendell.fetch, "Ragnhild": lambda: post.ask(b"P", 17, raw=sheet(["gull"])), "Kerstin": kerstin.fetch}
        waited = dict.fromkeys(visits, 0)

        def visit(name, begun):
            begun.acquire()
            before = jarle.trips
            visits[name]()
            waited[name] += jarle.trips > before

        for _ in range(3):
            people = [threading.Thread(target=visit, args=a) for a in zip(visits, jarle.going)]
            for p in people:
                p.start()
            tuva.fetch()
            for p in people:
                p.join()
        return waited


for way in sys.argv[1:] or ["one", "three", "helper"]:
    if way not in ("one", "three", "helper"):
        sys.exit("one, three or helper")
    print(f"{way:6}  3 ways to the cellar. Had to wait:", ", ".join(f"{name} {n} times" for name, n in play(way).items()))
