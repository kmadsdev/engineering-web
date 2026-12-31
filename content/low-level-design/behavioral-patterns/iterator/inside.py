# What a paused walk remembers: a list iterator, a dict iterator, a generator.
# Run: python3 inside.py     (takes the newest Python that it finds)
import sys

import newest


def walk_names(names, letter):
    found = 0
    for name in names:
        if name.startswith(letter):
            found += 1
            yield name
    print("   (end of the list,", found, "found)")


if __name__ == "__main__":
    newest.restart()
    print("Python", sys.version.split()[0])
    bus = ["Ada", "Mirja", "Liv", "Milo"]
    walk = iter(bus)
    next(walk), next(walk)
    function, arguments, place = walk.__reduce__()
    print("list iterator:", function.__name__, arguments, place)
    print("   left to come:", walk.__length_hint__(), "  bytes:", sys.getsizeof(walk))
    walk.__setstate__(0)
    print("   place set to 0, next:", next(walk))
    million = iter(list(range(1_000_000)))
    print("   bytes for a list of a million:", sys.getsizeof(million))

    register = {"Ada": 1, "Mirja": 2, "Liv": 3}
    walk = iter(register)
    next(walk)
    print("dict iterator: left to come:", walk.__length_hint__(), "  bytes:", sys.getsizeof(walk))

    gen = walk_names(bus, "M")
    def show(moment):
        frame = gen.gi_frame
        if frame is None:
            print(f"   {moment}: no frame left")
            return
        line = frame.f_lineno - walk_names.__code__.co_firstlineno
        rest = {k: v for k, v in frame.f_locals.items() if k != "names"}
        print(f"   {moment}: line {line}, instruction {frame.f_lasti}, {rest}")
    print("generator: ", sys.getsizeof(gen), "bytes")
    show("not started")
    next(gen)
    show("paused at Mirja")
    next(gen)
    show("paused at Milo")
    print("   next:", next(gen, "StopIteration"))
    show("finished")
