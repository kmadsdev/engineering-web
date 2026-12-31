# The test: 100,000 eggs through your own nest, with wake-ups for nothing thrown in.
import sys, threading, time
from nest import Nest

def afternoon(children, eggs=12500, limit=20):
    nest, eaten, asleep = Nest(), [[] for _ in range(children)], {}
    over = threading.Event()
    def grandpa():
        asleep["Grandpa"] = True
        for egg in range(eggs):
            nest.put(egg)
        for _ in range(children):
            nest.put(None)                             # "that was the last one", once for each child
        del asleep["Grandpa"]
    def child(number):
        asleep[f"child {number}"] = True
        while (egg := nest.take()) is not None:
            eaten[number].append(egg)
        del asleep[f"child {number}"]
    def ghost():
        while not over.wait(0.001):                    # a thousand times a second: "wake up!", and there's nothing
            with nest.door:
                nest.egg_there.notify()
    people = [threading.Thread(target=grandpa, daemon=True)]
    people += [threading.Thread(target=child, args=(n,), daemon=True) for n in range(children)]
    extra = threading.Thread(target=ghost, daemon=True)
    for thread in people + [extra]:
        thread.start()
    end = time.monotonic() + limit
    for thread in people:
        thread.join(max(0, end - time.monotonic()))
    over.set()
    if asleep:
        sys.exit(f"{children} children: time is up. Still not done: {', '.join(sorted(asleep))}. Eggs in the nest: {nest.eggs}")
    assert sorted(egg for some in eaten for egg in some) == list(range(eggs))      # none lost, none twice
    return eggs

if __name__ == "__main__":
    total = 0
    for children in range(1, 9):
        total += afternoon(children)
    print(f"{total:,} eggs, 1 to 8 children: each egg eaten exactly once, and nobody is asleep")
