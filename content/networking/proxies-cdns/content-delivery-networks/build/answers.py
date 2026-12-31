# The answers to the exercises that need a program. Run: python3 answers.py 2 (or 3, 4)
import sys
import threading
import step1
from step1 import Copy, ask
from step4 import Edge, Origin
from step5 import world


def two():
    """The origin is off. An expired copy is better than an error."""
    class Patient(Edge):
        second_time, spare = False, None

        def fill(self, path, cookie):
            old = self.drawer.get(path)                # before the letter goes out
            copy = super().fill(path, cookie)
            if copy.status >= 500 and old and self.for_all(old):
                return old
            return copy

    vienna = Origin()
    shop = Patient("GRU1", vienna.port)
    ask(shop.port, "/photo-42.jpg")
    shop.inside = 9                                    # nobody listens there
    step1.NOW[0] = 500
    for path in ("/photo-42.jpg", "/photo-43.jpg"):
        copy = ask(shop.port, path)
        print(path, copy.status, copy.headers["Cache-Status"], "age", step1.NOW[0] - copy.born)


def three():
    """A letter that left before the purge comes back after it."""
    class Careful(Edge):
        second_time, purges, check, mine = False, 0, True, threading.local()

        def purge(self):
            with self.lock:
                self.purges += 1
                self.drawer.clear()

        def fill(self, path, cookie):
            self.mine.before = self.purges             # each visitor has a thread of their own
            return super().fill(path, cookie)

        def keep(self, path, copy):
            with self.lock:
                if self.mine.before == self.purges or not self.check:
                    super().keep(path, copy)           # else: good for this visitor, not for the next

    for check in (False, True):
        gone, back = threading.Event(), threading.Event()

        class Slow(Origin):
            def answer(self, path, cookie):
                copy = super().answer(path, cookie)
                gone.set()
                back.wait(15)
                return copy

        vienna = Slow()
        shop = Careful("GRU1", vienna.port)
        shop.check = check
        visitor = threading.Thread(target=ask, args=(shop.port, "/price"))
        visitor.start()
        gone.wait(15)                                  # version 1 is on its way
        vienna.version = 2
        shop.purge()
        back.set()
        visitor.join()
        print(f"with the check: {check!s:5}  the next visitor sees:", ask(shop.port, "/price").body.decode().strip())


def four():
    """A stranger adds ?x=1, ?x=2 ... to get past the drawer. Only known parameters stay in the key."""
    from urllib.parse import parse_qsl, urlencode
    KNOWN = {"width": {"400", "800", "1600"}}

    def key(address):
        path, _, query = address.partition("?")
        pairs = [(k, v) for k, v in parse_qsl(query) if v in KNOWN.get(k, ())]
        return path + ("?" + urlencode(sorted(dict(pairs).items())) if pairs else "")

    asked = [f"/photo-42.jpg?x={i}" for i in range(1000)] + [f"/photo-42.jpg?width={i}" for i in range(1000)] + ["/photo-42.jpg?width=800&x=7"]
    print(len(set(asked)), "addresses,", len({key(a) for a in asked}), "keys:", *sorted({key(a) for a in asked}))
    assert key("/photo-42.jpg?width=800&width=400") == "/photo-42.jpg?width=400"


if __name__ == "__main__":
    choice = {"2": two, "3": three, "4": four}
    if len(sys.argv) != 2 or sys.argv[1] not in choice:
        sys.exit("say 2, 3 or 4")
    choice[sys.argv[1]]()
