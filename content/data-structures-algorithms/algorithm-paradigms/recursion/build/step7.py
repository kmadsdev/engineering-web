# Every call is the last act of the one before, and a loop outside makes the calls: a trampoline. python3 step7.py
from step1 import ZOO
from step3 import chain

def walk(todo, total):                  # todo: (next place, the rest), like slips pinned to each other
    if todo is None:
        return total
    place, rest = todo
    if isinstance(place, int):
        return lambda: walk(rest, total + place)
    for part in place.values():
        rest = (part, rest)
    return lambda: walk(rest, total)    # not the call itself, only a note: "call this next"

def trampoline(step):
    jumps = 0
    while callable(step):
        step, jumps = step(), jumps + 1
    return step, jumps

if __name__ == "__main__":
    print("the zoo          (animals, steps):", trampoline(walk((ZOO, None), 0)))
    print("100,000 levels   (animals, steps):", trampoline(walk((chain(100_000), None), 0)))
