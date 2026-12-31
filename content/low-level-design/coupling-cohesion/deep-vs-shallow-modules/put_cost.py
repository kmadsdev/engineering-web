# What the user's comfort costs: 20,000 wishes for 20,000 rooms, into both stores. python3 put_cost.py
import json
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1
from step3 import WishBook

ROOMS = [str(room) for room in range(20_000)]


def shallow(path, each):
    file, desk = step1.open_desk(path)
    for room in ROOMS:
        desk.put(room, "birthday cake by six")
        if each:
            file.flush()
    file.close()


class OpenBook(WishBook):                           # the control: everything the same, only the file stays open
    def __init__(self, path):
        super().__init__(path)
        self._file = open(path, "ab", buffering=0)

    def _write(self, room, wish):
        self._file.write(json.dumps([room, wish]).encode() + b"\n")
        self._apply(room, wish)


def deep(path, kind=WishBook):
    book = kind(path)
    for room in ROOMS:
        book.put(room, "birthday cake by six")


ways = {"seven classes, one flush at the end": lambda path: shallow(path, False),
        "seven classes, flush after each put": lambda path: shallow(path, True), "WishBook": deep,
        "WishBook, the file stays open": lambda path: deep(path, OpenBook)}
best = dict.fromkeys(ways, float("inf"))
with tempfile.TemporaryDirectory() as folder:
    for turn in range(5):
        for number, (name, way) in enumerate(ways.items()):
            path = os.path.join(folder, f"{turn}-{number}")
            start = time.perf_counter()
            way(path)
            best[name] = min(best[name], time.perf_counter() - start)
for name, seconds in best.items():
    print(f"{name:<37}{seconds / len(ROOMS) * 1e6:6.1f} us a wish")
