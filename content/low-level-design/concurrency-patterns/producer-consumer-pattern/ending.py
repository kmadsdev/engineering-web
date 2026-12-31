# How do several children learn that it's over? Four ways, tried with 1 to 8 children. Run: python3 ending.py
import os, sys
from threading import Lock, Thread
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import ClosingPlate, breakfast

FACE = "face"

def with_faces(children, faces, pass_on=False, pancakes=20):
    """The cook puts `faces` raisin faces behind the last pancake. Returns (all eaten, still at the table)."""
    plate, eaten, home, lock = ClosingPlate(5, "wait"), [], [], Lock()

    def child(n):
        for item in plate:
            if item == FACE:
                if pass_on:
                    plate.put(FACE)             # back on the plate for the next child
                with lock:
                    home.append(n)
                return
            with lock:
                eaten.append(item)
    crowd = [Thread(target=child, args=(n,)) for n in range(children)]
    for c in crowd:
        c.start()
    for item in list(range(pancakes)) + [FACE] * faces:
        plate.put(item)
    leaving = children if pass_on else min(children, faces)
    while len(home) < leaving:                  # wait for the state, not for a time
        pass
    stuck = children - len(home)                # the plate is empty and nobody will ever fill it
    plate.close()                               # so that this program can end
    for c in crowd:
        c.join()
    return sorted(eaten) == list(range(pancakes)), stuck

def leftovers():
    """Closed while 0 to 5 pancakes lie there, and only then a child comes: each one has to come out."""
    for left in range(6):
        plate = ClosingPlate(5, "wait")
        for n in range(left):
            plate.put(n)
        plate.close()
        assert list(plate) == list(range(left)), f"lost one of {left}"

def two_cooks():
    """Two cooks, two children. Each cook puts two faces when he himself is done. Magnus is done first."""
    plate, eaten = ClosingPlate(9, "wait"), []
    for item in ["M1", "M2", FACE, FACE]:
        plate.put(item)
    for child in range(2):
        for item in plate:
            if item == FACE:
                break
            eaten.append(item)
    for item in ["P1", "P2", "P3", FACE, FACE]:  # the second cook is slower
        plate.put(item)
    return eaten, [x for x in plate.row if x != FACE]

if __name__ == "__main__":
    rounds = 0
    for children in range(1, 9):
        for _ in range(125):
            rounds += 1
            assert breakfast(children, 40) == (True, children)
    print(f"closed by the cook           {rounds} rounds: every pancake eaten once, every child went home")
    leftovers()
    print("closed with 0 to 5 left over each of them is still given out")
    rounds = 0
    for children in range(1, 9):
        for _ in range(125):
            rounds += 1
            assert with_faces(children, children) == (True, 0)
    print(f"one face for each child      {rounds} rounds: every pancake eaten once, every child went home")
    for children in range(1, 9):
        assert with_faces(children, 1, pass_on=True) == (True, 0)
        assert with_faces(children, 1) == (True, children - 1)
    print("one face, put back each time 1 to 8 children: every child went home, one face stays behind")
    print("one face, kept               8 children: 1 went home, 7 sit there for good")
    eaten, left = two_cooks()
    assert (eaten, left) == (["M1", "M2"], ["P1", "P2", "P3"])
    print(f"two cooks with their faces   eaten: {' '.join(eaten)}, left on the plate: {' '.join(left)}")
